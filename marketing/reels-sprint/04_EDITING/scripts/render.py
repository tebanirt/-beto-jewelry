import sys, hashlib, json, subprocess, os
sys.path.insert(0,'/tmp/claude-0/s/785002009242/scratchpad/sprint/scripts')
from lib import *
from concurrent.futures import ThreadPoolExecutor
IVORY=(246,241,232,255); GOLD=(205,176,122,255)
LOGO='/home/user/-beto-jewelry/public/logo.png'
def wrap(d,txt,f,maxw):
    out=[]
    for para in txt.split('\n'):
        words=para.split(' '); cur=''
        for w in words:
            t=(cur+' '+w).strip()
            if d.textlength(t,font=f)<=maxw: cur=t
            else: out.append(cur); cur=w
        out.append(cur)
    if len(out)==2:
        words=' '.join(out).split(' '); best=None
        for i in range(1,len(words)):
            a=' '.join(words[:i]); b=' '.join(words[i:])
            if b in ('?','!',':'): continue
            m=max(d.textlength(a,font=f),d.textlength(b,font=f))
            if m<=maxw and (best is None or m<best[0]): best=(m,[a,b])
        if best: out=best[1]
    return out
def tracked(d,xy,txt,f,fill,tr):
    x,y=xy
    for ch in txt:
        d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+tr
def tracked_w(d,txt,f,tr): return sum(d.textlength(ch,font=f)+tr for ch in txt)-tr
def text_png(main,sub,out,logo=False,size=68,cy=1425):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(BOD,size); fs=ImageFont.truetype(JOSTM,27)
    lines=wrap(d,main,f,840) if main else []
    lh=int(size*1.2); blockh=lh*len(lines)+(58 if sub else 0)
    lg=None
    if logo:
        fw=ImageFont.truetype(BOD,58); t='BETO JEWELRY'; ww=int(tracked_w(d,t,fw,10))
        lg=Image.new('RGBA',(ww+8,76),(0,0,0,0)); tracked(ImageDraw.Draw(lg),(4,0),t,fw,IVORY,10); blockh+=lg.height+30
    y=cy-blockh//2
    sh=Image.new('RGBA',(1080,1920),(0,0,0,0)); ds=ImageDraw.Draw(sh)
    yy=y+(lg.height+30 if lg else 0)
    pos=[]
    for ln in lines:
        w=d.textlength(ln,font=f); pos.append(((1080-w)/2,yy,ln)); yy+=lh
    for x,yy2,ln in pos: ds.text((x,yy2+3),ln,font=f,fill=(0,0,0,210))
    if sub:
        ws=tracked_w(d,sub,fs,6); tracked(ds,((1080-ws)/2,yy+18+2),sub,fs,(0,0,0,200),6)
    sh=sh.filter(ImageFilter.GaussianBlur(9)); im=Image.alpha_composite(im,sh); d=ImageDraw.Draw(im)
    if lg: im.alpha_composite(lg,((1080-lg.width)//2,y))
    for x,yy2,ln in pos: d.text((x,yy2),ln,font=f,fill=IVORY)
    if sub:
        ws=tracked_w(d,sub,fs,6); tracked(d,((1080-ws)/2,yy+18),sub,fs,GOLD,6)
    im.save(out)
def shot(s,first=False):
    key=hashlib.md5(json.dumps([s,first],sort_keys=True).encode()).hexdigest()[:10]
    out=f'{ROOT}/work/{key}.mp4'
    if os.path.exists(out): return out
    D=s['d']; n=int(round(D*24))
    v=cropf(s.get('z',1),s.get('cx',.5),s.get('cy',.5))+','+GRADE+',fps=24,setsar=1'
    cmd=['ffmpeg','-v','error','-y','-ss',str(s['ss']),'-t',str(D+0.5),'-i',f"{RAW}/{s['clip']}.mov"]
    if s.get('text') or s.get('sub') or s.get('logo'):
        png=f'{ROOT}/work/{key}.png'; text_png(s.get('text',''),s.get('sub',''),png,s.get('logo',False),cy=s.get('ty',1425))
        cmd+=['-loop','1','-framerate','24','-t',str(D+0.5),'-i',png]
        fade='' if first else ',fade=t=in:st=0.12:d=0.3:alpha=1'
        fc=f"[0:v]{v}[v];[1:v]format=rgba{fade}[t];[v][t]overlay=0:0,format=yuv420p[o]"
    else: fc=f"[0:v]{v},format=yuv420p[o]"
    cmd+=['-filter_complex',fc,'-map','[o]','-frames:v',str(n),'-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p',
          '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-an',out]
    subprocess.run(cmd,check=True); return out
def build(name,shots):
    with ThreadPoolExecutor(3) as ex: files=list(ex.map(lambda a: shot(a[1],a[0]==0),enumerate(shots)))
    lst=f'{ROOT}/work/{name}.txt'; open(lst,'w').write(''.join(f"file '{f}'\n" for f in files))
    out=f'{ROOT}/out/{name}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo',
        '-c:v','copy','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out],check=True)
    # check sheet: mid frame of each shot
    W=Image.new('RGB',(360*len(files),640))
    for i,f in enumerate(files):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(shots[i]['d']*0.6),'-i',f,'-vf','scale=360:640','-frames:v','1',f'{ROOT}/chk/t.jpg'],check=True)
        W.paste(Image.open(f'{ROOT}/chk/t.jpg'),(360*i,0))
    W.save(f'{ROOT}/chk/{name}.jpg',quality=88); print(name,'ok')
A=dict(clip='C085',ss=0.4,d=3.0); R=dict(clip='C088',ss=7.6,d=3.5,z=2,cx=.5,cy=.47); B=dict(clip='C085',ss=4.6,d=2.5)
E=dict(clip='C089',ss=6.0,d=2.5,z=1.5,cx=.5,cy=.667); Z=dict(clip='C085',ss=16.0,d=2.5)
V={}
V['BETO_F01_secret_FR']=[dict(A,text="Cette bague cache un secret."),dict(R,text="Une pierre cachée, à l'intérieur."),dict(B,text="Un anneau gravé."),dict(E,text="Dessinée sur mesure."),dict(Z,logo=True,sub="CONSULTATION GRATUITE · MONTRÉAL")]
V['BETO_F01_secret_EN']=[dict(A,text="This ring hides a secret."),dict(R,text="A hidden stone, inside the band."),dict(B,text="An engraved band."),dict(E,text="Custom designed."),dict(Z,logo=True,sub="FREE CONSULTATION · MONTRÉAL")]
V['BETO_F01_secret_CLEAN_sans_texte']=[A,R,B,E,Z]
V['BETO_F01b_accroche_interieur_FR']=[dict(R,text="Regarde à l'intérieur de l'anneau."),dict(A,d=2.5,text="Marquise, six griffes."),dict(B,text="Un anneau gravé."),dict(E,text="Dessinée sur mesure."),dict(Z,logo=True,sub="CONSULTATION GRATUITE · MONTRÉAL")]
H1=dict(clip='C079',ss=5.6,d=3.0,z=1.5,cx=.5,cy=.60); H2=dict(clip='C079',ss=15.2,d=3.0,z=1.5,cx=.5,cy=.60)
H3=dict(clip='C076',ss=1.5,d=3.0,z=1.5,cx=.51,cy=.613); H4=dict(clip='C079',ss=0.6,d=2.5,z=1.5,cx=.5,cy=.60)
V['BETO_A01_halo_cache_FR']=[dict(H1,text="De face, elle paraît simple."),dict(H2,text="De côté, un halo caché."),dict(H3,text="Des petits diamants, sous la pierre."),dict(H4,logo=True,sub="BAGUES SUR MESURE · MONTRÉAL")]
V['BETO_A01_halo_cache_EN']=[dict(H1,text="From the front, it looks simple."),dict(H2,text="From the side, a hidden halo."),dict(H3,text="Small diamonds, under the stone."),dict(H4,logo=True,sub="CUSTOM RINGS · MONTRÉAL")]
P1=dict(clip='C072',ss=0.5,d=3.5,z=1.8,cx=.5,cy=.56); P2=dict(clip='C073',ss=1.0,d=3.0,z=1.5,cx=.5,cy=.458); P3=dict(clip='C072',ss=6.5,d=2.5,z=2.0,cx=.5,cy=.58)
V['BETO_A02_pierre_rose_FR']=[dict(P1,text="Et si elle n'était pas\u00a0blanche\u00a0?"),dict(P2,text="Six griffes, une pierre rose."),dict(P3,logo=True,sub="BAGUES SUR MESURE · MONTRÉAL")]
T1=dict(clip='C083',ss=3.0,d=3.0,z=1.5,cx=.5,cy=.617); T2=dict(clip='C083',ss=9.5,d=3.0,z=1.5,cx=.5,cy=.617); T3=dict(clip='C083',ss=0.4,d=2.5,z=1.5,cx=.5,cy=.617)
V['BETO_A03_alternance_FR']=[dict(T1,text="Compte les pierres."),dict(T2,text="Marquises et ronds, en alternance."),dict(T3,logo=True,sub="BAGUES SUR MESURE · MONTRÉAL")]
sel=sys.argv[1:] or list(V)
for k in sel: build(k,V[k])
