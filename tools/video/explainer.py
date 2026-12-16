"""explainer.py: voice-over explainer reels (history, settings, education).

A script is a list of lines. Each line = what the voice says + what the captions show + the shots
behind it + motion elements (titles, years, annotations) synced to words.

    python explainer.py <script.py> [--voice cb:mls_10] [--out DIR]

Line markup (text):
  {1886=mille huit cent quatre-vingt-six}  shown "1886", spoken as the words after "="
  *cathédrale*                             gold highlight in the captions
Elements: "at" is seconds from the line start, or "@word" = when that caption word is spoken.

Pipeline: TTS per line (cached, checked with faster-whisper, retried) -> word timings ->
shots (reelkit.render_shot) -> motion layer (explainer_motion.js, transparent PNG frames) ->
voice + ducked music bed -> loudnorm -14 LUFS.
"""
import hashlib, json, os, re, subprocess, sys, unicodedata, difflib, wave, shutil, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reelkit as rk  # noqa: E402
import footage_rules as fr  # noqa: E402

TTS = os.environ.get("BETO_TTS_DIR", "/tmp/tts")          # kvenv (kokoro + faster-whisper), cvenv (chatterbox), pvenv + piper/ voices
MUSIC = os.environ.get("BETO_MUSIC_DIR", f"{rk.WORK}/music")
VCACHE = f"{rk.WORK}/voice"
os.makedirs(VCACHE, exist_ok=True)
FPS = rk.FPS


# ---------------- text ----------------


_SRC_LEN = {}


def _avail(s):
    """Seconds of output this shot can fill from its source (None for stills or unknown)."""
    try:
        path, kind, *_ = rk.src_info(s["clip"])
    except Exception:
        return None
    if kind == "still":
        return None
    if path not in _SRC_LEN:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                           capture_output=True, text=True)
        try:
            _SRC_LEN[path] = float(r.stdout.strip())
        except ValueError:
            _SRC_LEN[path] = None
    L = _SRC_LEN[path]
    if L is None:
        return None
    end = fr.MAXEND.get(s["clip"], L)
    eff = s.get("speed", 1.0) * (0.5 if s.get("slowmo") else 1.0)
    return max(0.0, min(L, end) - s.get("start", 0)) / eff

def parse(text):
    """-> list of tokens {show, say, hl}; say may be several spoken words."""
    toks = []
    for m in re.finditer(r"\{([^=}]+)=([^}]+)\}|(\S+)", text):
        if m.group(1):
            show, say = m.group(1), m.group(2)
            # keep punctuation glued after the braces
        else:
            show = say = m.group(3)
        hl = "*" in show
        show = show.replace("*", ""); say = say.replace("*", "")
        toks.append(dict(show=show, say=say, hl=hl))
    # punctuation right after "}" (e.g. "{1886=...},") arrives as its own token: glue it to the previous one
    out = []
    for t in toks:
        if out and re.fullmatch(r"[,.;:!?…»)]+", t["show"]):
            out[-1]["show"] += t["show"]; out[-1]["say"] += t["show"]
        else:
            out.append(t)
    return out


def spoken(text):
    return " ".join(t["say"] for t in parse(text))


def norm(w):
    w = w.lower().replace("œ", "oe").replace("æ", "ae")  # NFD leaves the ligatures whole: « cœur » would never match « coeur »
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)


# ---------------- TTS ----------------

def voice_key(voice, text):
    return hashlib.md5(f"{voice}|{text}".encode()).hexdigest()[:14]


def tts_batch(voice, texts):
    """voice: 'cb:<ref wav name or default>[:exag:cfg]' | 'kokoro:<voice>[:speed]' | 'piper:<model>[:speaker]' | 'pocket:<voice>' (default estelle).
    Returns list of wav paths (24k/22k mono), generated in one process per engine."""
    outs, todo = [], []
    for t in texts:
        p = f"{VCACHE}/{voice.replace(':', '_').replace('/', '_')}_{voice_key(voice, t)}.wav"
        outs.append(p)
        if not os.path.exists(p):
            todo.append((t, p))
    if not todo:
        return outs
    eng, _, arg = voice.partition(":")
    jobs = f"{VCACHE}/jobs_{os.getpid()}.json"
    json.dump(todo, open(jobs, "w"), ensure_ascii=False)
    if eng == "cb":
        parts = arg.split(":")
        ref = parts[0] if parts and parts[0] not in ("", "default") else ""
        refp = ""
        if ref:
            refp = ref if os.path.isabs(ref) else f"{TTS}/out/{ref}.wav"
        exag = parts[1] if len(parts) > 1 else "0.5"
        cfg = parts[2] if len(parts) > 2 else "0.5"
        code = (
            "import sys,json,torch,torchaudio as ta\n"
            "from chatterbox.mtl_tts import ChatterboxMultilingualTTS\n"
            "torch.set_num_threads(int(__import__('os').environ.get('TTS_THREADS','4')))\n"
            "m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')\n"
            f"jobs=json.load(open({jobs!r}))\n"
            "for t,p in jobs:\n"
            f"    kw=dict(language_id='fr')\n"
            f"    if {refp!r}: kw['audio_prompt_path']={refp!r}\n"
            f"    w=m.generate(t,exaggeration={float(exag)},cfg_weight={float(cfg)},**kw)\n"
            "    ta.save(p,w,m.sr); print('ok',p,flush=True)\n")
        py = f"{TTS}/cvenv/bin/python"
    elif eng == "kokoro":
        parts = arg.split(":")
        v = parts[0] or "ff_siwis"; sp = float(parts[1]) if len(parts) > 1 else 1.0
        code = (
            "import json,numpy as np,soundfile as sf\n"
            "from kokoro import KPipeline\n"
            "pl=KPipeline(lang_code='f',repo_id='hexgrad/Kokoro-82M')\n"
            f"jobs=json.load(open({jobs!r}))\n"
            "for t,p in jobs:\n"
            f"    a=[np.asarray(au) for _,_,au in pl(t,voice={v!r},speed={sp})]\n"
            "    sf.write(p,np.concatenate(a),24000); print('ok',p,flush=True)\n")
        py = f"{TTS}/kvenv/bin/python"
    elif eng == "pocket":
        # Pocket TTS (Kyutai, code MIT). 'pocket:<voice>[@<language>]', language french by default.
        # estelle (fr) = Kyutai's own recording, CC0; jane (en) = VCTK p339, CC BY 4.0: credit it in the caption.
        v, _, lang = (arg or "estelle").partition("@")
        lang = lang or "french"
        code = (
            "import json,torch,soundfile as sf\n"
            "from pocket_tts import TTSModel\n"
            "torch.set_num_threads(int(__import__('os').environ.get('TTS_THREADS','4')))\n"
            f"m=TTSModel.load_model(language={lang!r})\n"
            f"st=m.get_state_for_audio_prompt({v!r})\n"
            f"jobs=json.load(open({jobs!r}))\n"
            "for t,p in jobs:\n"
            "    a=m.generate_audio(st,t)\n"
            "    sf.write(p,a.detach().cpu().numpy().reshape(-1),m.sample_rate); print('ok',p,flush=True)\n")
        py = f"{TTS}/pocketvenv/bin/python"
    elif eng == "piper":
        parts = arg.split(":")
        model = f"{TTS}/piper/{parts[0]}.onnx"; spk = parts[1] if len(parts) > 1 else None
        for t, p in todo:
            cmd = [f"{TTS}/pvenv/bin/piper", "-m", model, "-f", p]
            if spk is not None:
                cmd += ["-s", spk]
            subprocess.run(cmd, input=t, text=True, check=True, capture_output=True)
        return outs
    else:
        raise SystemExit(f"unknown voice engine {eng}")
    env = dict(os.environ, HF_HUB_DISABLE_XET="1")
    r = subprocess.run([py, "-c", code], capture_output=True, text=True, env=env)
    if r.returncode != 0:
        print(r.stderr[-3000:]); raise SystemExit("TTS failed")
    return outs


WHISPER_CODE = r"""
import sys, json, os
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
res = {}
for f in json.load(open(sys.argv[1])):
    segs, _ = m.transcribe(f, language=sys.argv[3], beam_size=5, word_timestamps=True, vad_filter=False)
    res[f] = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False)
"""


def voice_lang(voice):
    """whisper language code for a voice spec."""
    if "@english" in voice or voice.startswith("kokoro:a") or voice.startswith("kokoro:b"):
        return "en"
    return "fr"


def whisper_words(paths, lang="fr"):
    cache = {}
    todo = []
    for p in paths:
        c = p[:-4] + ".words.json"
        if os.path.exists(c):
            cache[p] = json.load(open(c))
        else:
            todo.append(p)
    if todo:
        jin, jout = f"{VCACHE}/wq_{os.getpid()}.json", f"{VCACHE}/wr_{os.getpid()}.json"
        json.dump(todo, open(jin, "w"))
        env = dict(os.environ, HF_HUB_DISABLE_XET="1")
        r = subprocess.run([f"{TTS}/kvenv/bin/python", "-c", WHISPER_CODE, jin, jout, lang], capture_output=True, text=True, env=env)
        if r.returncode != 0:
            print(r.stderr[-3000:]); raise SystemExit("whisper failed")
        res = json.load(open(jout))
        for p in todo:
            json.dump(res[p], open(p[:-4] + ".words.json", "w"), ensure_ascii=False)
            cache[p] = res[p]
    return [cache[p] for p in paths]


def wer(ref_words, hyp_words):
    # Whisper splits elisions (« qu 'une », « l 'amour »): split both sides on apostrophes before comparing
    split = lambda ws: [x for w in ws for x in re.split(r"['’]", w)]
    a = [norm(w) for w in split(ref_words) if norm(w)]
    b = [norm(w) for w in split(hyp_words) if norm(w)]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    match = sum(bl.size for bl in sm.get_matching_blocks())
    return 1 - match / max(1, len(a))


def wav_dur(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def trim_wav(p):
    """trim leading/trailing silence (TTS engines pad differently); returns new path."""
    out = p[:-4] + ".trim.wav"
    if not os.path.exists(out):
        rk.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af",
                "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
                "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,"
                "aresample=48000", "-ac", "1", out])
    return out


def voice_lines(voice, lines, max_tries=3, tol=0.12):
    """Generate each line, check intelligibility; regenerate a bad line (stochastic engines) up to max_tries."""
    texts = [spoken(l["text"]) for l in lines]
    paths = tts_batch(voice, texts)
    stochastic = voice.startswith(("cb", "pocket"))
    if voice.startswith("pocket"):
        max_tries = max(max_tries, 6)  # a Pocket take costs about 2 s: draw more of them
    best = {}  # line -> (error, path): the clearest take wins, not the last one drawn
    for attempt in range(max_tries + 1):
        words = whisper_words(paths, voice_lang(voice))
        bad = []
        for i, (t, w) in enumerate(zip(texts, words)):
            refw = t.split()
            hyp = " ".join(x[0] for x in w).split()
            e = wer(refw, hyp)
            # numbers spelled out come back as digits: do not count them against the line
            unclear = (e > tol and not re.search(r"\d", " ".join(hyp))) or e > 0.35
            if unclear:
                bad.append(i)
            if i not in best or (unclear, e) < (best[i][2], best[i][0]):
                best[i] = (e, paths[i], unclear)
        if not bad or not stochastic or attempt == max_tries:
            break
        print(f"retry lines {bad} (attempt {attempt + 1})")
        for i in bad:
            # new take: each extra trailing space is a new cache key; earlier takes stay cached,
            # so a rebuild finds the same takes and keeps the same best one
            paths[i] = tts_batch(voice, [texts[i] + " " * (attempt + 1)])[0]
    paths = [best[i][1] for i in range(len(texts))]
    still = [i for i in range(len(texts)) if best[i][2]]
    if still:
        print("WARN unclear lines:", still)
    trimmed = [trim_wav(p) for p in paths]
    return trimmed, whisper_words(trimmed, voice_lang(voice))


# ---------------- timing ----------------

def word_times(line, ww, dur):
    """Map caption tokens to times using whisper words (sequence alignment), interpolating gaps."""
    toks = parse(line["text"])
    say_words = []  # (token index, spoken word)
    for i, t in enumerate(toks):
        for w in t["say"].split():
            say_words.append((i, w))
    a = [norm(w) for _, w in say_words]
    b = [norm(w[0]) for w in ww]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    st = [None] * len(a); en = [None] * len(a)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            st[blk.a + k] = ww[blk.b + k][1]; en[blk.a + k] = ww[blk.b + k][2]
    # interpolate missing by character weight between known anchors
    n = len(a)
    known = [i for i in range(n) if st[i] is not None]
    if not known:
        tot = sum(len(x) + 1 for x in a); acc = 0
        for i in range(n):
            st[i] = dur * acc / tot; acc += len(a[i]) + 1; en[i] = dur * acc / tot
    else:
        bounds = [(-1, 0.0)] + [(i, None) for i in known] + [(n, dur)]
        for (i0, _), (i1, _) in zip(bounds, bounds[1:]):
            if i1 - i0 <= 1:
                continue
            t0 = en[i0] if i0 >= 0 else 0.0
            t1 = st[i1] if i1 < n else dur
            seg = range(i0 + 1, i1)
            tot = sum(len(a[i]) + 1 for i in seg) or 1; acc = 0
            for i in seg:
                st[i] = t0 + (t1 - t0) * acc / tot; acc += len(a[i]) + 1; en[i] = t0 + (t1 - t0) * acc / tot
    res = []
    for ti, t in enumerate(toks):
        idx = [k for k, (i, _) in enumerate(say_words) if i == ti]
        res.append(dict(w=t["show"], hl=t["hl"], t0=min(st[k] for k in idx), t1=max(en[k] for k in idx)))
    return res


def group_captions(words, max_words=3, max_chars=18):
    groups, cur = [], []
    for w in words:
        cur.append(w)
        chars = sum(len(x["w"]) + 1 for x in cur)
        end = re.search(r"[,.;:!?…]$", w["w"])
        if len(cur) >= max_words or chars >= max_chars or end:
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        g0 = g[0]["t0"] - 0.05
        g1 = groups[gi + 1][0]["t0"] - 0.05 if gi + 1 < len(groups) else g[-1]["t1"] + 0.35
        for w in g:
            out.append(dict(w=w["w"], t0=w["t0"], t1=w["t1"], g0=g0, g1=g1, hl=w["hl"]))
    return out


# ---------------- build ----------------

def build(script, voice=None, out_dir=None, preview=False):
    name = script["name"]
    voice = voice or script.get("voice", "kokoro:ff_siwis")
    lines = script["lines"]
    gap = script.get("gap", 0.22)
    lead = script.get("lead", 0.15)
    wavs, wws = voice_lines(voice, lines)
    # timeline
    t = lead
    starts, durs = [], []
    for l, w in zip(lines, wavs):
        d = wav_dur(w)
        starts.append(t); durs.append(d)
        t += d + l.get("pause", gap)
    tail = script.get("tail", 1.6)
    total = t - lines[-1].get("pause", gap) + tail
    # captions + elements
    caps, els = [], []
    for li, (l, ww, st, d) in enumerate(zip(lines, wws, starts, durs)):
        wt = word_times(l, ww, d)
        if not l.get("nocap"):
            for c in group_captions(wt, script.get("cap_words", 3), script.get("cap_chars", 18)):
                c = dict(c); c["t0"] += st; c["t1"] += st; c["g0"] += st; c["g1"] += st
                caps.append(c)
        for e in l.get("els", []):
            e = dict(e)
            for k in ("at", "until"):
                v = e.get(k)
                if isinstance(v, str) and v.startswith("@"):
                    key = norm(v[1:])
                    hit = next((x for x in wt if norm(x["w"]).startswith(key)), None)
                    if hit is None:
                        raise SystemExit(f"word {v} not found in line {li}")
                    e[k] = st + (hit["t0"] if k == "at" else hit["t1"])
                elif v == "end":
                    e[k] = st + d + l.get("pause", gap)
                elif v == "next":
                    e[k] = starts[li + 1] if li + 1 < len(lines) else total
                elif v is not None:
                    e[k] = st + float(v)
            e.setdefault("at", st)
            e.setdefault("until", starts[li + 1] if li + 1 < len(lines) else total)
            if e.get("until") == "total":
                e["until"] = total
            els.append(e)
    for e in script.get("global", []):
        e = dict(e); e.setdefault("at", 0); e["until"] = total if e.get("until") in (None, "total") else e["until"]
        els.append(e)
    # shots: each line's span [start, next start) split between its shots by weight; first line starts at 0
    items, nfrs = [], []
    for li, l in enumerate(lines):
        a = 0.0 if li == 0 else starts[li]
        b = starts[li + 1] if li + 1 < len(lines) else total
        span = b - a
        shots = l["shots"]
        wsum = sum(s.get("w", 1) for s in shots)
        acc = a
        for k, s in enumerate(shots):
            dd = span * s.get("w", 1) / wsum
            if k == len(shots) - 1:
                dd = b - acc
            fr.check(s["clip"], s.get("start", 0), dd, s.get("speed", 1.0) * (0.5 if s.get("slowmo") else 1.0), where=f"{name} line {li} shot {k}")
            nfr = round((acc + dd) * FPS) - round(acc * FPS)
            sp = rk.S(s["clip"], s.get("start", 0), nfr / FPS, zoom=s.get("zoom"), cx=s.get("cx"), cy=s.get("cy"),
                      speed=s.get("speed", 1.0), slowmo=s.get("slowmo", False), fx=s.get("fx", ()), fit=s.get("fit", False), yoff=s.get("yoff", 60),
                      fitbg=s.get("fitbg"), fitw=s.get("fitw"), reveal=s.get("reveal"))
            if dd < 1.95 and not s.get("short_ok"):
                print(f"WARN shot under 2 s: line {li} shot {k} {dd:.2f}s")
            avail = _avail(s)
            if avail is not None and avail + 0.3 < dd:
                print(f"WARN clip too short, last frame held {dd - avail:.1f}s: line {li} shot {k} {s['clip']} "
                      f"(has {avail:.1f}s, needs {dd:.1f}s): add slowmo=True, a lower speed or a second shot")
            items.append(sp); nfrs.append(nfr); acc += dd
    out_dir = out_dir or f"{rk.WORK}/trials"
    os.makedirs(out_dir, exist_ok=True)
    work = f"{rk.WORK}/explainer/{name}"
    if os.path.isdir(work):
        shutil.rmtree(work)
    os.makedirs(f"{work}/frames", exist_ok=True)
    # 1. shots -> base video
    files = [rk.render_shot(s) for s in items]
    inp = sum((["-i", f] for f in files), [])
    n = len(files)
    # each shot is held to exactly its planned frame count: a source clip that runs out freezes on its last frame
    # instead of pulling every later shot earlier (16 Dec 2026: the shots drifted up to 3 s from the voice)
    fc = "".join(f"[{i}:v]fps={FPS},setsar=1,settb=1/{FPS},setpts=N/({FPS}*TB),"
                 f"tpad=stop_mode=clone:stop_duration=30,trim=end_frame={nfrs[i]},setpts=PTS-STARTPTS[c{i}];" for i in range(n))
    fc += "".join(f"[c{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
    base = f"{work}/base.mp4"
    rk.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[v]", "-t", f"{total:.3f}", *rk.ENC, base])
    # 2. motion layer
    spec = dict(total=total, fps=FPS, captions=caps, elements=els, **script.get("style", {}))
    json.dump(spec, open(f"{work}/spec.json", "w"), ensure_ascii=False, indent=1)
    if preview:  # only a few frames for a quick look
        spec["preview"] = True
    rk.run(["node", f"{HERE}/explainer_motion.js", rk.FONTS, f"{work}/spec.json", f"{work}/frames", rk.LOGO])
    # 3. audio: voice track + music bed ducked under the voice
    vin = []
    vf = ""
    for i, (w, st) in enumerate(zip(wavs, starts)):
        vin += ["-i", w]
        vf += f"[{i}:a]adelay={int(st * 1000)}|{int(st * 1000)},apad[v{i}];"
    vf += "".join(f"[v{i}]" for i in range(len(wavs))) + f"amix=inputs={len(wavs)}:normalize=0:duration=longest,atrim=0:{total:.3f}[vo]"
    voice_wav = f"{work}/voice.wav"
    rk.run(["ffmpeg", "-v", "error", "-y", *vin, "-filter_complex", vf, "-map", "[vo]", "-ar", "48000", "-ac", "1", voice_wav])
    mus = script.get("music")
    mix = f"{work}/mix.wav"
    if mus:
        mstart = script.get("music_start", 0)
        mvol = script.get("music_vol", 0.30)
        rk.run(["ffmpeg", "-v", "error", "-y", "-i", voice_wav, "-ss", str(mstart), "-i", f"{MUSIC}/{mus}.mp3", "-filter_complex",
                f"[0:a]aformat=channel_layouts=stereo,asplit=2[vx][sc];"
                f"[1:a]aformat=channel_layouts=stereo,atrim=0:{total:.3f},volume={mvol},"
                f"afade=t=in:d=0.4,afade=t=out:st={total - 1.4:.2f}:d=1.4[m];"
                f"[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];"
                f"[vx][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                "-map", "[a]", "-ar", "48000", mix])
    else:
        rk.run(["ffmpeg", "-v", "error", "-y", "-i", voice_wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", mix])
    # 4. compose
    out = f"{out_dir}/{name}.mp4"
    rk.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-framerate", str(FPS), "-i", f"{work}/frames/%05d.png", "-i", mix,
            "-filter_complex", f"[1:v]format=rgba[o];[0:v][o]overlay=0:0:format=auto,format=yuv420p[v]",
            "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high",
            "-level", "4.2", "-pix_fmt", "yuv420p", "-r", str(FPS), "-maxrate", "16M", "-bufsize", "32M",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", out])
    json.dump(dict(voice=voice, total=total, starts=starts, durs=durs, captions=caps), open(f"{work}/timing.json", "w"),
              ensure_ascii=False, indent=1)
    print(f"OK {out} {total:.1f}s voice={voice}")
    return out, total


EN_VOICE = "pocket:jane@english"  # closest catalog voice to Estelle (pitch ~207 Hz vs 229 Hz), North American, CC BY 4.0


def _swap(v, table):
    if isinstance(v, str):
        return table.get(v, v)
    if isinstance(v, list):
        return [_swap(x, table) for x in v]
    if isinstance(v, dict):
        return {k: _swap(x, table) for k, x in v.items()}
    return v


def english(script, en):
    """English twin of a French script (Rayane, 11 Dec. 2026: every French video also goes out in English).
    en = dict(name=..., texts=[one per line], swap={French element string or '@mot': English}, voice=optional).
    Shots and timing stay the same; only the voice, captions and on-screen text change."""
    import copy
    sc = copy.deepcopy(script)
    assert len(en["texts"]) == len(sc["lines"]), "EN texts must match the French lines one for one"
    sc["name"] = en["name"]; sc["voice"] = en.get("voice", EN_VOICE)
    # 13 Dec. 2026: the first EN twins (same montage) got 0 and 22 views vs 108 and 113 in French. Instagram swaps
    # near-identical reels for the "original" in recommendations, so the twin opens on another shot and music.
    for k in ("music", "music_start", "music_vol"):
        if k in en:
            sc[k] = en[k]
    if "first_shots" in en:
        sc["lines"][0]["shots"] = en["first_shots"]
    table = en.get("swap", {})
    for line, t in zip(sc["lines"], en["texts"]):
        line["text"] = t
        if "els" in line:
            line["els"] = _swap(line["els"], table)
    if "global" in sc:
        sc["global"] = _swap(sc["global"], table)
    return sc


def load_script(path, lang="fr"):
    spec = importlib.util.spec_from_file_location("expl_script", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    if lang == "en":
        if not hasattr(m, "EN"):
            raise SystemExit(f"{path}: no EN block (texts + swap) for the English twin")
        return english(m.SCRIPT, m.EN)
    return m.SCRIPT


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("--voice"); ap.add_argument("--out"); ap.add_argument("--name")
    ap.add_argument("--lang", default="fr", choices=["fr", "en"])
    a = ap.parse_args()
    sc = load_script(a.script, a.lang)
    if a.name:
        sc = dict(sc, name=a.name)
    build(sc, voice=a.voice, out_dir=a.out)
