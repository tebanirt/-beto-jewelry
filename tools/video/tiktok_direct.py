#!/usr/bin/env python3
"""Accès direct à TikTok (app « BetoAgent », sandbox) pour le studio vidéo.

Envoie les vidéos en brouillon dans la boîte TikTok de @betojewelry : Rayane
ouvre la notification, ajoute un son tendance et publie. Lit aussi les
chiffres des vidéos. Brief §10, « TikTok : sandbox, pas de demande
d'approbation ».

Sécurité
- Le secret de l'app TikTok reste dans Vercel ; ce script ne le voit jamais.
- Le jeton d'accès (24 h) est demandé au site (/api/tiktok/token) avec un code
  à usage unique : `nonce` crée le code dans un fichier local (0600) et
  n'affiche que son empreinte, qu'on écrit dans Supabase :
      insert into agent_nonces (nonce_hash, purpose) values ('<empreinte>', 'tiktok');
  Le code sert une seule fois, dans les 10 minutes. Le jeton reste en
  mémoire, jamais affiché ni écrit.
- Pas de publication directe (pas de `video.publish`) : seulement des brouillons.

Usage
  tiktok_direct.py nonce                     crée un code et affiche la requête SQL à lancer
  tiktok_direct.py upload FICHIER.mp4 [...]  envoie chaque vidéo en brouillon (consomme le code)
  tiktok_direct.py videos [N]                dernières vidéos publiées et leurs chiffres (consomme le code)
  tiktok_direct.py me                        compte connecté (consomme le code)

Chaque commande affiche du JSON sur la sortie standard.
"""
import hashlib
import json
import os
import secrets
import subprocess
import sys
import time

SITE_TOKEN_URL = "https://betojewelry.com/api/tiktok/token"
API = "https://open.tiktokapis.com/v2"
NONCE_FILE = os.environ.get("BETO_TIKTOK_NONCE_FILE", "/tmp/beto-tiktok-nonce")
MAX_SINGLE_CHUNK = 64 * 1024 * 1024
CHUNK = 10 * 1024 * 1024


def die(msg, detail=None):
    print(json.dumps({"ok": False, "erreur": msg, "detail": detail}, ensure_ascii=False))
    sys.exit(1)


def _curl(args, headers=None, timeout=120, data_file=None):
    """curl avec les en-têtes passés par stdin (jamais dans la ligne de commande)."""
    config = "".join(f'header = "{h}"\n' for h in (headers or []))
    cmd = ["curl", "-s", "-m", str(timeout), "-K", "-"] + args
    if data_file:
        cmd += ["--data-binary", f"@{data_file}"]
    out = subprocess.run(cmd, input=config, capture_output=True, text=True)
    try:
        return json.loads(out.stdout or "{}")
    except json.JSONDecodeError:
        return {"error": {"message": (out.stdout or out.stderr)[:300]}}


def cmd_nonce(_argv):
    nonce = secrets.token_urlsafe(48)
    fd = os.open(NONCE_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(nonce)
    h = hashlib.sha256(nonce.encode()).hexdigest()
    print(json.dumps({
        "ok": True,
        "empreinte": h,
        "sql": f"insert into agent_nonces (nonce_hash, purpose) values ('{h}', 'tiktok');",
        "valide": "10 minutes, une seule fois",
    }, ensure_ascii=False))


def access_token():
    try:
        with open(NONCE_FILE) as f:
            nonce = f.read().strip()
    except FileNotFoundError:
        die("aucun code : lancer `tiktok_direct.py nonce` puis écrire l'empreinte dans agent_nonces")
    os.remove(NONCE_FILE)
    d = _curl(["-X", "POST", SITE_TOKEN_URL], headers=[f"x-agent-nonce: {nonce}"], timeout=30)
    tok = d.get("access_token")
    if not tok:
        die("jeton TikTok refusé par le site", d.get("error"))
    return tok, d


def api_post(path, token, body, timeout=60):
    return _curl(["-X", "POST", f"{API}/{path}", "--data", json.dumps(body)],
                 headers=[f"Authorization: Bearer {token}", "Content-Type: application/json; charset=UTF-8"],
                 timeout=timeout)


def api_get(path, token, timeout=60):
    return _curl([f"{API}/{path}"], headers=[f"Authorization: Bearer {token}"], timeout=timeout)


def ok_or_die(d, what):
    err = d.get("error") or {}
    if err.get("code") not in (None, "ok"):
        die(f"{what} : refus de TikTok", err)
    return d.get("data") or {}


def upload_one(token, path):
    size = os.path.getsize(path)
    if size <= MAX_SINGLE_CHUNK:
        chunk, count = size, 1
    else:
        chunk, count = CHUNK, size // CHUNK
    data = ok_or_die(api_post("post/publish/inbox/video/init/", token, {
        "source_info": {"source": "FILE_UPLOAD", "video_size": size,
                        "chunk_size": chunk, "total_chunk_count": count}}), "init")
    publish_id, url = data.get("publish_id"), data.get("upload_url")
    if not publish_id or not url:
        die("init : réponse incomplète", data)

    tmp = f"{NONCE_FILE}.part"
    with open(path, "rb") as f:
        for i in range(count):
            start = i * chunk
            end = size - 1 if i == count - 1 else start + chunk - 1
            f.seek(start)
            with open(tmp, "wb") as part:
                part.write(f.read(end - start + 1))
            r = subprocess.run(
                ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-m", "600", "-X", "PUT", url,
                 "-H", "Content-Type: video/mp4", "-H", f"Content-Range: bytes {start}-{end}/{size}",
                 "--data-binary", f"@{tmp}"], capture_output=True, text=True)
            if r.stdout.strip() not in ("200", "201", "206"):
                os.remove(tmp)
                die(f"envoi du morceau {i + 1}/{count} refusé (HTTP {r.stdout.strip()})")
    os.remove(tmp)

    status = None
    for _ in range(20):
        s = ok_or_die(api_post("post/publish/status/fetch/", token, {"publish_id": publish_id}), "statut")
        status = s.get("status")
        if status in ("SEND_TO_USER_INBOX", "PUBLISH_COMPLETE", "FAILED"):
            break
        time.sleep(3)
    return {"fichier": os.path.basename(path), "publish_id": publish_id, "statut": status}


def cmd_upload(argv):
    if not argv:
        die("fichier manquant")
    for p in argv:
        if not os.path.isfile(p):
            die(f"fichier introuvable : {p}")
    token, _ = access_token()
    results = [upload_one(token, p) for p in argv]
    print(json.dumps({"ok": all(r["statut"] != "FAILED" for r in results), "brouillons": results},
                     ensure_ascii=False))


def cmd_videos(argv):
    n = int(argv[0]) if argv else 20
    token, _ = access_token()
    fields = "id,title,create_time,duration,view_count,like_count,comment_count,share_count,share_url"
    data = ok_or_die(api_post(f"video/list/?fields={fields}", token, {"max_count": min(n, 20)}), "video.list")
    print(json.dumps({"ok": True, "videos": data.get("videos", [])}, ensure_ascii=False))


def cmd_me(_argv):
    token, meta = access_token()
    data = ok_or_die(api_get("user/info/?fields=open_id,display_name", token), "user.info")
    print(json.dumps({"ok": True, "compte": data.get("user"), "scope": meta.get("scope"),
                      "jeton_valide_jusqua": meta.get("expires_at")}, ensure_ascii=False))


COMMANDS = {"nonce": cmd_nonce, "upload": cmd_upload, "videos": cmd_videos, "me": cmd_me}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        sys.exit(1)
    COMMANDS[sys.argv[1]](sys.argv[2:])
