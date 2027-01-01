#!/usr/bin/env python3
"""Beto look: the reference grade for finished-ring videos ("black and gold", validated 1 Jan. 2027).

Input : 4K vertical Rec.709 clip (Blackmagic Camera, ProRes 422 HQ or HEVC 10-bit). Output: 1080 x 1920 (or any size), Rec.709.
Needs : python3, numpy, opencv-python-headless, ffmpeg.

  python3 beto_look.py IN.mov OUT.mp4 --preset glove --start 0.15 --dur 3.7            # ring found and framed automatically
  python3 beto_look.py IN.mov OUT.mp4 --preset mat_cool --size 720x900 --center 1150,1690 --zoom 1.45
  python3 beto_look.py --check OUT.mp4                                                 # the quality gate: PASS / FAIL per rule
  python3 beto_look.py --lut mat_cool beto_mat_cool.cube                               # LUT for DaVinci Resolve / CapCut (global part only)

The steps are in REFERENCE_BAGUES.md. Never use `stone` whitening on a coloured diamond (--colour-stone turns it off)."""
import argparse,subprocess,sys,json
import numpy as np, cv2
cv2.setNumThreads(1)
# wb = B,G,R gains; bp = black point; g = gamma; s = saturation. One preset per lighting set-up, so every session lands on the same look.
PRESETS=dict(
 glove   =dict(wb=(1.055,1.0,.99), bp=.045,g=.93,s=1.06,lint=True),    # black glove, 5450 K
 mat_cool=dict(wb=(.955,.985,1.045),bp=.16,g=.88,s=1.08,lint=False),   # turntable, 4900 K (greenish-blue mat)
 mat_warm=dict(wb=(1.14,1.0,.98),  bp=.12, g=.90,s=.97,lint=False))    # turntable, 5600 K (yellowish mat)
def crop(f,cx,cy,z,ty,W,H):
    """1. frame: crop the 4K picture around the ring, sub-pixel, supersampled. Never enlarges when w >= W."""
    sh,sw=f.shape[:2]; w=sw/z; h=w*H/W; x0=np.clip(cx-w/2,0,sw-w); y0=np.clip(cy-ty*h,0,max(sh-h,0)); k=2.0 if w/W>1.48 else 1.5; ow,oh=int(W*k),int(H*k); r=w/ow
    a=cv2.warpAffine(f,np.array([[r,0,x0],[0,r,y0]],np.float32),(ow,oh),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(cx-x0)*W/w,(cy-y0)*W/w,W/w
def ring_mask(a,rx,ry,hw,hh):
    H,W=a.shape[:2]; h4,w4=H//4,W//4; Y,X=np.mgrid[0:h4,0:w4].astype(np.float32)*4+2; q=cv2.resize(a.max(2),(w4,h4),interpolation=cv2.INTER_AREA)
    m=cv2.dilate((cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((3,3)))>.33).astype(np.uint8),np.ones((15,15)))*(np.abs(X-rx)<hw+45)*(np.abs(Y-ry)<hh+45)
    return cv2.resize(cv2.GaussianBlur(m.astype(np.float32),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)[...,None]
def look(f,cx,cy,z,ty,box,P,size=(1080,1920),stone=True,stages=None):
    W,H=size; a,rx,ry,s=crop(f,cx,cy,z,ty,W,H); S=lambda n: stages.append((n,np.clip(a,0,1).copy())) if stages is not None else None
    S('crop'); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); core=ring_mask(a,rx,ry,box[0]*s/2,box[1]*s/2)
    if P['lint']:                                                                   # 2. dust: fibres outside the ring are melted into the black
        o=cv2.GaussianBlur(cv2.morphologyEx(cv2.medianBlur((a*255).astype(np.uint8),5),cv2.MORPH_OPEN,np.ones((11,11),np.uint8)),(0,0),2.2).astype(np.float32)/255
        a=a*core+np.minimum(a,o*1.12+.006)*(1-core)
    a=a*np.array(P['wb'],np.float32); S('white balance')                            # 3. white balance
    a=np.clip((a-P['bp'])/(1-P['bp']-.02),0,1)**P['g']; S('blacks')                 # 4. black point + mid-tones
    a=a+.16*(a*a*(3-2*a)-a); g=a.mean(2,keepdims=True); a=g+(a-g)*P['s']; S('contrast')   # 5. S-curve + saturation
    u=1080/W; v=(1-.62*np.clip(np.sqrt(((xx-rx)*u/780)**2+((yy-ry)*u/980)**2)-.42,0,1))[...,None]; a=a*(v*(1-core)+core)   # 6. vignette around the ring
    a*=(1-.85*np.clip((.12*H-yy)/(.12*H),0,1)[...,None]*(1-core))*(1-.55*np.clip((yy-.615*H)/(.22*H),0,1)[...,None]*(1-core)); S('vignette')
    a=a+(a-cv2.GaussianBlur(a,(0,0),1.1))*.42*core; a=np.clip(a,0,1)
    mx=a.max(2); mn=a.min(2); ch=(mx-mn)/(mx+.06)                                    # 7. stone and gold, each on its own mask
    st=np.zeros_like(a[...,:1])
    if stone:
        st=np.clip((mx-.16)/.22,0,1)*np.clip((.34-ch)/.16,0,1); st=cv2.GaussianBlur(cv2.morphologyEx(st,cv2.MORPH_CLOSE,np.ones((21,21))),(0,0),9)[...,None]; st=np.clip(st*1.5-.25,0,1)
        y=a.mean(2,keepdims=True); low=np.clip((.20-(mx-mn))/.14,0,1)[...,None]; w=np.clip((y+(a-y)*(1-.72*low))*1.10,0,None); w=np.where(w>.86,.86+.14*(1-np.exp(-(w-.86)/.14)),w); a=a*(1-st)+w*st
    gm=cv2.GaussianBlur(np.clip((ch-.28)/.2,0,1)*np.clip((mx-.07)/.12,0,1),(0,0),2)[...,None]*(1-st); a=a*(1+.34*gm*np.clip((.85-mx)/.3,0,1)[...,None]); S('stone + gold')
    L=a.mean(2); lc=np.clip(L-cv2.GaussianBlur(L,(0,0),14),-.18,.18); fd=np.clip(L-cv2.GaussianBlur(L,(0,0),1.0),-.10,.10); k=np.clip((L-.10)/.12,0,1)
    a=np.clip(a+(lc*.22*k+fd*.55*k)[...,None],0,1); S('detail')                      # 8. facet contrast + fine detail
    return a
def probe(p):
    j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,avg_frame_rate,color_transfer:stream_side_data=rotation:format=duration','-of','json',p],stdout=subprocess.PIPE).stdout); s=j['streams'][0]
    rot=next((abs(int(d.get('rotation',0))) for d in s.get('side_data_list',[])),0); w,h=s['width'],s['height']; w,h=(h,w) if rot in (90,270) else (w,h); n,d=map(int,s['avg_frame_rate'].split('/')); return w,h,n/d,float(j['format']['duration']),s.get('color_transfer')
def frames(p,w,h,ss=0,n=None,vf=''):
    c=['ffmpeg','-v','error','-ss',f'{ss:.4f}','-i',p]+(['-frames:v',str(n)] if n else [])+['-vf',vf+'scale=out_color_matrix=bt709:in_color_matrix=bt709,format=bgr24','-f','rawvideo','-']; q=subprocess.Popen(c,stdout=subprocess.PIPE)
    while True:
        b=q.stdout.read(w*h*3)
        if len(b)<w*h*3: break
        yield np.frombuffer(b,np.uint8).reshape(h,w,3)
    q.stdout.close(); q.wait()
def find(f):
    """ring box (x0,x1,y0,y1) in source pixels: the sharp, bright area"""
    h,w=f.shape[:2]; k=w/270; s=cv2.resize(f.max(2),(270,int(h/k)),interpolation=cv2.INTER_AREA).astype(np.float32); e=np.abs(s-cv2.GaussianBlur(s,(0,0),3)); e[:int(.3*len(e))]=0; e[int(.92*len(e)):]=0
    m=cv2.GaussianBlur((e>22).astype(np.float32),(0,0),3)>.25; y,x=np.where(m); return [np.percentile(v,q)*k for v,q in ((x,1),(x,99),(y,1),(y,99))] if len(x) else None
def sharp(f,b):
    c=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)[int(b[2]):int(b[3]),int(b[0]):int(b[1])]; G=lambda s: cv2.GaussianBlur(c,(0,0),s); M=np.sqrt(np.maximum(0,cv2.blur((G(3)-G(9))**2,(61,61)))); D=np.sqrt(np.maximum(0,cv2.blur((G(1.2)-G(3))**2,(61,61)))); k=M>np.percentile(M,85); return float(np.median(D[k]/M[k])*100)
def check(p):
    w,h,fps,dur,tr=probe(p); R=[]; J=list(np.linspace(.08,.9,6)*dur); F=[next(frames(p,w,h,t,1),None) for t in J]; F=[x for x in F if x is not None]
    bg=[np.median(np.concatenate([x[:,:int(.04*w)].max(2).ravel(),x[:,-int(.04*w):].max(2).ravel()]))/2.55 for x in F]; cl=[(x.min(2)>250).mean()*100 for x in F]; q=[]; mg=[]
    for x in F:
        b=find(x)
        if b: q.append(sharp(x,b)); mg.append(min(b[0],w-b[1])/w*100)
    ok=lambda n,v,c: R.append((c,f"{'PASS' if c else 'FAIL'}  {n}: {v}"))
    ok('size',f'{w}x{h} at {fps:.2f} fps',min(w,h)>=720 and fps>=23); ok('black background (edge brightness, max 12 %)',f'{np.median(bg):.1f} %',np.median(bg)<=12); ok('burnt white (max 4 % of the picture)',f'{max(cl):.2f} %',max(cl)<=4)
    if q: ok('sharpness of the ring (min 39)',f'lowest {min(q):.0f}, typical {np.median(q):.0f}',min(q)>=39); ok('space around the ring (min 2 % each side)',f'{min(mg):.1f} %',min(mg)>=2)
    print('\n'.join(r[1] for r in R)); return all(r[0] for r in R)
def lut(P,out,N=33):
    r=np.linspace(0,1,N,dtype=np.float32); B,G,R=np.meshgrid(r,r,r,indexing='ij'); a=np.stack([B,G,R],-1).reshape(-1,3)*np.array(P['wb'],np.float32); a=np.clip((a-P['bp'])/(1-P['bp']-.02),0,1)**P['g']; a=a+.16*(a*a*(3-2*a)-a); g=a.mean(1,keepdims=True); a=np.clip(g+(a-g)*P['s'],0,1)
    mx,mn=a.max(1),a.min(1); ch=(mx-mn)/(mx+.06); st=(np.clip((mx-.16)/.22,0,1)*np.clip((.34-ch)/.16,0,1))[:,None]; y=a.mean(1,keepdims=True); low=np.clip((.20-(mx-mn))/.14,0,1)[:,None]; w=(y+(a-y)*(1-.72*low))*(1+.10*(1-y)); a=a*(1-st)+w*st
    gm=(np.clip((ch-.28)/.2,0,1)*np.clip((mx-.07)/.12,0,1))[:,None]*(1-st); a=np.clip(a*(1+.34*gm*np.clip((.85-mx)/.3,0,1)[:,None]),0,1)
    with open(out,'w') as f: f.write(f'TITLE "Beto black and gold"\nLUT_3D_SIZE {N}\n'); f.writelines(f'{v[2]:.6f} {v[1]:.6f} {v[0]:.6f}\n' for v in a)
def main():
    A=argparse.ArgumentParser(); A.add_argument('src',nargs='?'); A.add_argument('out',nargs='?'); A.add_argument('--preset',default='glove',choices=PRESETS); A.add_argument('--start',type=float,default=0); A.add_argument('--dur',type=float); A.add_argument('--size',default='1080x1920'); A.add_argument('--center'); A.add_argument('--zoom',type=float); A.add_argument('--push',type=float,default=.05); A.add_argument('--ty',type=float,default=.42); A.add_argument('--crf',type=int,default=16); A.add_argument('--colour-stone',action='store_true'); A.add_argument('--check'); A.add_argument('--lut',nargs=2)
    a=A.parse_args()
    if a.check: sys.exit(0 if check(a.check) else 1)
    if a.lut: return lut(PRESETS[a.lut[0]],a.lut[1])
    w,h,fps,dur,tr=probe(a.src); W,H=map(int,a.size.split('x')); d=min(a.dur or dur,dur-a.start); n=int(d*fps)
    if tr not in ('bt709','unknown',None): print('WARNING: not Rec.709 ('+str(tr)+'): convert the HDR/Log first, or the picture will look washed out')
    bx=[find(next(frames(a.src,w,h,a.start+d*k,1))) for k in (.02,.25,.5,.75,.96)]; bx=np.array([b for b in bx if b]); x0,x1,y0,y1=bx[:,0].min(),bx[:,1].max(),bx[:,2].min(),bx[:,3].max()
    cx,cy=map(float,a.center.split(',')) if a.center else ((x0+x1)/2,(y0+y1)/2); z=a.zoom or float(np.clip(min(w/((x1-x0)*1.16),w*H/W/((y1-y0)*1.9)),1,1.6)); bw,bh=x1-x0,y1-y0
    if w/z<W: print(f'WARNING: only {w/z:.0f} source pixels for {W} output pixels: this will look soft')
    print(f'ring {x0:.0f}-{x1:.0f} x {y0:.0f}-{y1:.0f}, zoom {z:.2f}, {n} frames')
    e=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',f'{fps}','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf',str(a.crf),'-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',a.out],stdin=subprocess.PIPE)
    for i,f in enumerate(frames(a.src,w,h,a.start,n)): e.stdin.write((look(f,cx,cy,z*(1+a.push*i/max(n-1,1)),a.ty,(bw,bh),PRESETS[a.preset],(W,H),not a.colour_stone)*255+.5).astype(np.uint8).tobytes())
    e.stdin.close(); e.wait(); check(a.out)
if __name__=='__main__': main()
