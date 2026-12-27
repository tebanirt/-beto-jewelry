#!/usr/bin/env python3
"""Accès direct à Meta (Graph API) pour le studio vidéo de Beto Jewelry.

Remplace Supermetrics pour publier les reels, lire leurs chiffres et gérer
les commentaires. Brief §10, « Accès direct à Meta et à TikTok ».

Sécurité
- Le jeton de l'utilisateur système « BetoAgent » n'est jamais dans ce dépôt :
  c'est un secret de l'environnement cloud, ajouté par le proxy à chaque
  requête vers graph.facebook.com.
- Le jeton de la Page (nécessaire pour l'envoi des vidéos et les messages
  privés) est demandé à Meta au moment de l'appel, gardé en mémoire et jamais
  affiché ni écrit.
- Aucune commande n'envoie de message privé : les messages restent à Rayane.
- Aucune commande ne touche aux pubs.

Usage
  meta_direct.py prepare FICHIER.mp4 --caption FICHIER.txt [--manual] [--normal] [--ia] [--thumb-offset MS]
      Crée le conteneur Instagram (reel d'essai, passage MANUEL : règle du
      13 déc. 2026, rien ne va aux abonnés sans Rayane) et envoie la vidéo. Le conteneur reste valide 24 h :
      on le prépare d'avance, puis on le publie à l'heure prévue.
  meta_direct.py status CONTENEUR
  meta_direct.py publish CONTENEUR        publie et affiche media_id + permalink
  meta_direct.py insights MEDIA
  meta_direct.py media [N]                derniers reels (id, heure, commentaires)
  meta_direct.py comments MEDIA           commentaires d'un reel
  meta_direct.py reply COMMENTAIRE FICHIER.txt   réponse publique à un commentaire
  meta_direct.py dms [N]                  dernières conversations Instagram (lecture seule)

Chaque commande affiche du JSON sur la sortie standard.
"""
import json
import os
import subprocess
import sys
import time

GRAPH = "https://graph.facebook.com/v23.0"
IG_USER = "17841453213405228"   # @betojewelry
PAGE_ID = "100253036163798"     # Page Beto Jewelry


def _curl(args, timeout=60):
    out = subprocess.run(["curl", "-s", "-m", str(timeout)] + args,
                         capture_output=True, text=True)
    try:
        return json.loads(out.stdout or "{}")
    except json.JSONDecodeError:
        return {"error": {"message": (out.stdout or out.stderr)[:300]}}


def get(path, params=None, timeout=60):
    q = "&".join(f"{k}={v}" for k, v in (params or {}).items())
    return _curl([f"{GRAPH}/{path}" + (f"?{q}" if q else "")], timeout)


def post(path, fields, timeout=60):
    args = ["-X", "POST", f"{GRAPH}/{path}"]
    for k, v in fields.items():
        args += ["--form-string", f"{k}={v}"]
    return _curl(args, timeout)


def page_token():
    d = get(PAGE_ID, {"fields": "access_token"})
    tok = d.get("access_token")
    if not tok:
        die("jeton de Page introuvable", d)
    return tok


def die(msg, detail=None):
    print(json.dumps({"ok": False, "erreur": msg, "detail": (detail or {}).get("error", detail)},
                     ensure_ascii=False))
    sys.exit(1)


def cmd_prepare(argv):
    if not argv:
        die("fichier manquant")
    path = argv[0]
    caption, trial, strategy, thumb, ia = "", True, "MANUAL", None, False
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--caption":
            caption = open(argv[i + 1], encoding="utf-8").read().strip(); i += 1
        elif a == "--manual":
            strategy = "MANUAL"  # déjà la valeur par défaut
        elif a == "--normal":
            trial = False
        elif a == "--ia":
            ia = True  # étiquette « Infos IA » d'Instagram : voix, image ou vidéo réaliste faite par IA
        elif a == "--thumb-offset":
            thumb = argv[i + 1]; i += 1
        i += 1
    size = os.path.getsize(path)
    fields = {"media_type": "REELS", "upload_type": "resumable", "caption": caption}
    if trial:
        fields["trial_params"] = json.dumps({"graduation_strategy": strategy})
    if ia:
        fields["is_ai_generated"] = "true"
    if thumb:
        fields["thumb_offset"] = thumb
    c = post(f"{IG_USER}/media", fields)
    if "id" not in c or "uri" not in c:
        die("création du conteneur refusée", c)
    tok = page_token()
    up = subprocess.run(["curl", "-s", "-m", "600", "-X", "POST", c["uri"],
                         "-H", f"Authorization: OAuth {tok}", "-H", "offset: 0",
                         "-H", f"file_size: {size}", "--data-binary", f"@{path}"],
                        capture_output=True, text=True)
    del tok
    if '"success":true' not in up.stdout.replace(" ", ""):
        die("envoi de la vidéo refusé", {"error": up.stdout[:300]})
    st = {}
    for _ in range(30):
        st = get(c["id"], {"fields": "status_code,status"})
        if st.get("status_code") in ("FINISHED", "ERROR", "EXPIRED"):
            break
        time.sleep(10)
    print(json.dumps({"ok": st.get("status_code") == "FINISHED", "conteneur": c["id"],
                      "statut": st.get("status_code"), "detail": st.get("status"),
                      "essai": trial, "etiquette_ia": ia, "strategie": strategy if trial else None,
                      "expire_dans": "24 h"}, ensure_ascii=False))


def cmd_publish(argv):
    cid = argv[0]
    st = get(cid, {"fields": "status_code"})
    if st.get("status_code") != "FINISHED":
        die("conteneur pas prêt", st)
    r = post(f"{IG_USER}/media_publish", {"creation_id": cid})
    if "id" not in r:
        die("publication refusée", r)
    m = get(r["id"], {"fields": "permalink,timestamp"})
    print(json.dumps({"ok": True, "media_id": r["id"], "permalink": m.get("permalink"),
                      "publie_a": m.get("timestamp")}, ensure_ascii=False))


def cmd_insights(argv):
    metrics = ("views,reach,saved,shares,likes,comments,total_interactions,ig_reels_avg_watch_time,"
               "ig_reels_video_view_total_time,reels_skip_rate")
    d = get(f"{argv[0]}/insights", {"metric": metrics})
    if "error" in d:
        die("chiffres illisibles", d)
    print(json.dumps({m["name"]: m["values"][0]["value"] for m in d.get("data", [])},
                     ensure_ascii=False))


def cmd_media(argv):
    n = argv[0] if argv else "10"
    d = get(f"{IG_USER}/media", {"fields": "id,timestamp,media_product_type,comments_count,like_count,permalink",
                                 "limit": n})
    print(json.dumps(d.get("data", d), ensure_ascii=False))


def cmd_comments(argv):
    d = get(f"{argv[0]}/comments", {"fields": "id,text,username,timestamp,replies%7Busername,text%7D"})
    print(json.dumps(d.get("data", d), ensure_ascii=False))


def cmd_reply(argv):
    text = open(argv[1], encoding="utf-8").read().strip()
    r = post(f"{argv[0]}/replies", {"message": text})
    print(json.dumps({"ok": "id" in r, "reponse": r.get("id"), "detail": r.get("error")},
                     ensure_ascii=False))


def cmd_dms(argv):
    n = argv[0] if argv else "10"
    tok = page_token()
    d = _curl([f"{GRAPH}/{PAGE_ID}/conversations?platform=instagram&limit={n}"
               "&fields=updated_time,messages.limit(3)%7Bfrom,created_time,message%7D"
               f"&access_token={tok}"])
    del tok
    if "error" in d:
        die("messages illisibles", d)
    out = []
    for c in d.get("data", []):
        msgs = [{"de": (m.get("from") or {}).get("username"), "a": m.get("created_time"),
                 "texte": m.get("message") or "[pièce jointe]"}
                for m in reversed((c.get("messages") or {}).get("data", []))]
        out.append({"maj": c.get("updated_time"), "messages": msgs})
    print(json.dumps(out, ensure_ascii=False))


CMDS = {"prepare": cmd_prepare, "status": lambda a: print(json.dumps(get(a[0], {"fields": "status_code,status"}))),
        "publish": cmd_publish, "insights": cmd_insights, "media": cmd_media,
        "comments": cmd_comments, "reply": cmd_reply, "dms": cmd_dms}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS:
        print(__doc__)
        sys.exit(1)
    CMDS[sys.argv[1]](sys.argv[2:])
