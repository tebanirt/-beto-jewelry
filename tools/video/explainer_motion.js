// Explainer motion layer: node explainer_motion.js <fontsDir> <spec.json> <outDir> <logo.png>
// spec = { total, fps, style: 'doc'|'edito', captions:[{w, t0, t1, hl}], elements:[{type, at, until, ...}] }
// Renders 1080x1920 transparent PNG frames (captions, titles, dates, annotations, grain, end card).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [,, F, specPath, outDir, logoPath] = process.argv;
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
for (const e of spec.elements) if (e.src) {
  const ext = e.src.toLowerCase().endsWith('.png') ? 'png' : 'jpeg';
  e.data = `data:image/${ext};base64,` + fs.readFileSync(e.src).toString('base64');
}
const FPS = spec.fps || 30;
const d = p => 'data:font/woff2;base64,' + fs.readFileSync(p).toString('base64');
const pkg = n => F + '/' + fs.readdirSync(F).filter(x => x.startsWith('fontsource-' + n) && !x.endsWith('.tgz')).sort().pop();
const BOD = `${pkg('bodoni-moda')}/files/bodoni-moda-latin`, JO = `${pkg('jost')}/files/jost-latin`;
let faces = '';
for (const w of [400, 500, 700, 900]) for (const s of ['normal', 'italic'])
  faces += `@font-face{font-family:Bodoni;font-weight:${w};font-style:${s};src:url(${d(`${BOD}-${w}-${s}.woff2`)}) format('woff2')}\n`;
for (const w of [300, 400, 500, 600, 700, 800]) faces += `@font-face{font-family:Jost;font-weight:${w};src:url(${d(`${JO}-${w}-normal.woff2`)}) format('woff2')}\n`;
const LOGO = 'data:image/png;base64,' + fs.readFileSync(logoPath).toString('base64');

const LIB = `
const GOLD='#D8B978', GOLD2='#B8955A', CREAM='#F5EFE4', INK='#0E0D0C';
const W=1080, H=1920;
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
const easeIO=x=>x<0?0:x>1?1:(x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
let S, root, cvs, ctx;
function el(tag, css, html){const e=document.createElement(tag); e.style.cssText=css; if(html!==undefined) e.innerHTML=html; root.appendChild(e); return e;}
window.M = {
  init(spec, logo){
    S=spec; root=document.getElementById('s'); S.logo=logo;
    cvs=document.createElement('canvas'); cvs.width=W; cvs.height=H; cvs.style.cssText='position:absolute;left:0;top:0;z-index:5'; root.appendChild(cvs); ctx=cvs.getContext('2d');
    for(const e of S.elements) M.build(e);
    M.capLayer=el('div','position:absolute;left:70px;right:70px;top:'+(S.capY||1110)+'px;z-index:20;text-align:center;');
  },
  build(e){
    const z = e.z||10;
    if(e.type==='title'){
      const it = e.italic?'italic':'normal';
      e.node=el('div',\`position:absolute;left:0;right:0;top:\${e.y}px;text-align:center;z-index:\${z};font-family:\${e.font||'Bodoni'};font-style:\${it};font-weight:\${e.weight||400};font-size:\${e.size||150}px;line-height:1.02;color:\${e.color||CREAM};letter-spacing:\${e.ls||0}px;text-shadow:0 6px 40px rgba(0,0,0,.55);\`, e.text);
    } else if(e.type==='kicker'){
      e.node=el('div',\`position:absolute;left:0;right:0;top:\${e.y}px;text-align:center;z-index:\${z};font-family:Jost;font-weight:500;font-size:\${e.size||34}px;letter-spacing:\${e.ls||10}px;color:\${e.color||GOLD};text-transform:uppercase;text-shadow:0 2px 18px rgba(0,0,0,.7);\`, '');
    } else if(e.type==='year'){
      e.node=el('div',\`position:absolute;left:0;right:0;top:\${e.y}px;text-align:center;z-index:\${z};font-family:Bodoni;font-weight:400;font-size:\${e.size||300}px;line-height:1;color:\${GOLD};text-shadow:0 10px 60px rgba(0,0,0,.6);font-variant-numeric:lining-nums;\`, '');
    } else if(e.type==='endcard'){
      e.node=el('div',\`position:absolute;left:0;right:0;top:\${e.y||300}px;text-align:center;z-index:30;\`,
        \`<div style="font-family:Bodoni;font-style:italic;font-size:92px;line-height:1.05;color:\${CREAM};text-shadow:0 6px 40px rgba(0,0,0,.6)">\${e.text}</div>
         <div style="margin:34px auto 0;width:\${e.w||640}px;padding:26px 0;border:2px solid \${GOLD};font-family:Jost;font-weight:600;font-size:40px;letter-spacing:6px;color:\${CREAM};background:rgba(14,13,12,.55);text-transform:uppercase">\${e.cta}</div>
         <div style="margin-top:22px;font-family:Jost;font-weight:500;font-size:34px;letter-spacing:8px;color:\${GOLD};text-transform:uppercase;text-shadow:0 2px 18px rgba(0,0,0,.7)">\${e.sub||''}</div>\`);
    } else if(e.type==='logo'){
      e.node=el('img',\`position:absolute;left:\${(W-(e.w||260))/2}px;top:\${e.y||250}px;width:\${e.w||260}px;z-index:30;filter:drop-shadow(0 4px 20px rgba(0,0,0,.6));\`);
      e.node.src=S.logo;
    } else if(e.type==='tag'){
      e.node=el('div',\`position:absolute;\${e.right?'right':'left'}:60px;top:\${e.y||290}px;z-index:\${z};font-family:Jost;font-weight:500;font-size:\${e.size||26}px;letter-spacing:5px;color:\${CREAM};background:rgba(14,13,12,.5);padding:8px 16px;border:1px solid rgba(245,239,228,.5);text-transform:uppercase\`, e.text);
    } else if(e.type==='chip'){
      e.node=el('div',\`position:absolute;left:0;right:0;top:\${e.y}px;text-align:center;z-index:\${z}\`,
        \`<span style="display:inline-block;font-family:Jost;font-weight:600;font-size:\${e.size||44}px;letter-spacing:3px;color:\${INK};background:\${GOLD};padding:14px 30px;text-transform:uppercase">\${e.text}</span>\`);
    }
    if(e.node){e.node.style.opacity=0;}
  },
  frameAlpha(e,t){
    const fi=e.fadeIn??0.35, fo=e.fadeOut??0.25;
    if(t<e.at||t>e.until) return 0;
    return Math.min(ease((t-e.at)/fi), ease((e.until-t)/fo));
  },
  render(t){
    ctx.clearRect(0,0,W,H);
    let vis=false;
    // an endcard with capTo lifts the captions above it while it is on screen (keeps both readable, out of the app's bottom UI)
    const cy0=S.capY||1110; let lift=0, liftTo=cy0;
    for(const e of S.elements){ if(e.type==='endcard'&&e.capTo!=null){const a=M.frameAlpha(e,t); if(a>lift){lift=a; liftTo=e.capTo;}} }
    M.capLayer.style.top=(cy0+(liftTo-cy0)*lift)+'px';
    for(const e of S.elements){
      const a=M.frameAlpha(e,t);
      if(e.node){
        e.node.style.opacity=a; if(a>0) vis=true;
        const p=clamp((t-e.at)/(e.dur||0.7),0,1);
        if(e.type==='title'){
          // mask wipe from bottom + slight rise; 'zoom' option = slow push
          const k=ease(p);
          e.node.style.clipPath=\`inset(\${(1-k)*100}% 0 0 0)\`;
          const z=e.push?1+0.04*clamp((t-e.at)/(e.until-e.at),0,1):1;
          e.node.style.transform=\`translateY(\${(1-k)*40}px) scale(\${z})\`;
        } else if(e.type==='kicker'){
          const n=Math.floor(clamp((t-e.at)/((e.text.length)*0.035),0,1)*e.text.length);
          e.node.textContent=e.text.slice(0,n);
        } else if(e.type==='year'){
          const k=easeIO(clamp((t-e.at)/(e.dur||1.1),0,1));
          const v=Math.round((e.from??(e.to-120))+(e.to-(e.from??(e.to-120)))*k);
          e.node.textContent=String(v);
          e.node.style.transform=\`scale(\${1.06-0.06*k})\`;
          e.node.style.letterSpacing=\`\${(1-k)*30}px\`;
        } else if(e.type==='endcard'||e.type==='chip'||e.type==='logo'||e.type==='tag'){
          const k=ease(clamp((t-e.at)/0.5,0,1));
          e.node.style.transform=\`translateY(\${(1-k)*30}px)\`;
        }
        continue;
      }
      if(a<=0) continue;
      vis=true;
      ctx.save(); ctx.globalAlpha=a;
      const p=clamp((t-e.at)/(e.dur||0.8),0,1), k=easeIO(p);
      if(e.type==='circle'){  // hand-drawn ellipse annotation
        ctx.strokeStyle=e.color||GOLD; ctx.lineWidth=e.lw||7; ctx.lineCap='round';
        ctx.shadowColor='rgba(0,0,0,.5)'; ctx.shadowBlur=12;
        ctx.beginPath();
        const N=120, a0=-0.6;
        for(let i=0;i<=N*k*1.06;i++){const th=a0+i/N*Math.PI*2; const wob=1+0.025*Math.sin(th*3);
          const x=e.x+e.rx*wob*Math.cos(th), y=e.y+e.ry*wob*Math.sin(th); i?ctx.lineTo(x,y):ctx.moveTo(x,y);}
        ctx.stroke();
      } else if(e.type==='arrow'){
        ctx.strokeStyle=e.color||GOLD; ctx.lineWidth=e.lw||6; ctx.lineCap='round'; ctx.shadowColor='rgba(0,0,0,.5)'; ctx.shadowBlur=10;
        const [x1,y1,x2,y2]=e.pts, cx=(x1+x2)/2+(e.bend||0), cy=(y1+y2)/2-(e.bend||0);
        ctx.beginPath(); let lx=x1, ly=y1; ctx.moveTo(x1,y1);
        for(let i=1;i<=60*k;i++){const s=i/60; lx=(1-s)*(1-s)*x1+2*(1-s)*s*cx+s*s*x2; ly=(1-s)*(1-s)*y1+2*(1-s)*s*cy+s*s*y2; ctx.lineTo(lx,ly);} ctx.stroke();
        if(k>0.98){const ang=Math.atan2(y2-cy,x2-cx); ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x2-30*Math.cos(ang-0.45),y2-30*Math.sin(ang-0.45)); ctx.moveTo(x2,y2); ctx.lineTo(x2-30*Math.cos(ang+0.45),y2-30*Math.sin(ang+0.45)); ctx.stroke();}
      } else if(e.type==='arches'){  // two gold pointed arches traced over an architecture photo
        ctx.strokeStyle=e.color||GOLD; ctx.lineWidth=e.lw||6; ctx.shadowColor='rgba(0,0,0,.6)'; ctx.shadowBlur=16;
        for(const [bx,by,bw,bh] of e.arches){
          ctx.beginPath(); const steps=80, n=Math.floor(steps*k);
          for(let i=0;i<=n;i++){const s=i/steps; let x,y;
            if(s<0.5){const u=s*2; x=bx+bw/2*u; y=by-bh*Math.sin(u*Math.PI/2);} else {const u=(s-0.5)*2; x=bx+bw/2+bw/2*u; y=by-bh*Math.cos(u*Math.PI/2);}
            i?ctx.lineTo(x,y):ctx.moveTo(x,y);} ctx.stroke(); }
      } else if(e.type==='line'){  // gold rule that draws itself
        ctx.strokeStyle=e.color||GOLD; ctx.lineWidth=e.lw||3; ctx.beginPath();
        ctx.moveTo(e.x1,e.y1); ctx.lineTo(e.x1+(e.x2-e.x1)*k, e.y1+(e.y2-e.y1)*k); ctx.stroke();
      } else if(e.type==='grain'){  // film grain + vignette (documentary look)
        const g=ctx.createRadialGradient(W/2,H*0.45,H*0.25,W/2,H*0.5,H*0.75);
        g.addColorStop(0,'rgba(0,0,0,0)'); g.addColorStop(1,\`rgba(0,0,0,\${e.vig??0.55})\`); ctx.fillStyle=g; ctx.fillRect(0,0,W,H);
        const seed=Math.floor(t*24); let r=seed*9301+49297;
        const rnd=()=>{r=(r*9301+49297)%233280; return r/233280;};
        ctx.globalAlpha=a*(e.amt??0.10);
        for(let i=0;i<5200;i++){ctx.fillStyle=rnd()>0.5?'#fff':'#000'; ctx.fillRect(rnd()*W,rnd()*H,2,2);}
      } else if(e.type==='flash'){
        ctx.fillStyle=e.color||'#fff'; ctx.globalAlpha=a*(1-p); ctx.fillRect(0,0,W,H);
      } else if(e.type==='scrim'){  // darken the frame under text
        const g=ctx.createLinearGradient(0,0,0,H); for(const [s,c] of (e.stops||[[0,'rgba(0,0,0,.55)'],[0.45,'rgba(0,0,0,0)'],[0.6,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.6)']])) g.addColorStop(s,c);
        ctx.fillStyle=g; ctx.fillRect(0,0,W,H);
      } else if(e.type==='frame'){  // thin gold frame / corner brackets
        ctx.strokeStyle=e.color||GOLD; ctx.lineWidth=3; const m=e.m||60, L=90*k;
        for(const [x,y,sx,sy] of [[m,m+200,1,1],[W-m,m+200,-1,1],[m,H-m-560,1,-1],[W-m,H-m-560,-1,-1]]){ctx.beginPath(); ctx.moveTo(x,y+sy*L); ctx.lineTo(x,y); ctx.lineTo(x+sx*L,y); ctx.stroke();}
      }
      ctx.restore();
    }
    // captions: groups of words, active word highlighted
    let html='';
    const cur=S.captions.filter(c=>t>=c.g0 && t<c.g1);
    if(cur.length){ vis=true;
      for(const c of cur){
        const on=t>=c.t0, act=t>=c.t0 && t<c.t1+0.05;
        const col = (c.hl && on) ? GOLD : CREAM;
        // the pop is smaller on long words: a 6 % scale on "arrière-grand-mère" ate the whole gap to the word before it
        const sc = act ? 1 + 0.06*Math.min(1, 6/Math.max(1, c.w.length)) : 1;
        // words not yet spoken keep their place but are hidden (a transparent colour still drew the dark text-shadow)
        html+=\`<span style="display:inline-block;margin:0 9px;transform:scale(\${sc});color:\${col};visibility:\${on?'visible':'hidden'};transition:none">\${c.w}</span>\`;
      }
    }
    M.capLayer.innerHTML = html ? \`<div style="font-family:\${S.capFont||'Jost'};font-weight:\${S.capWeight||700};font-size:\${S.capSize||64}px;line-height:1.18;\${S.capUpper?'text-transform:uppercase;':''}letter-spacing:\${S.capLs??0}px;text-shadow:0 3px 3px rgba(0,0,0,.65),0 0 28px rgba(0,0,0,.55);">\${html}</div>\` : '';
    return vis;
  }
};`;

const css = `${faces}html,body{margin:0;background:transparent}#s{position:relative;width:1080px;height:1920px;overflow:hidden}`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div id="s"></div></body></html>`);
  const ok = await p.evaluate(async () => {
    const specs = ['400 40px Bodoni', 'italic 400 40px Bodoni', '500 40px Jost', '600 40px Jost', '700 40px Jost'];
    for (const s of specs) await document.fonts.load(s, 'Aàé');
    return specs.every(s => document.fonts.check(s, 'Aàé'));
  });
  if (!ok) { console.error('FONT LOAD FAILED'); process.exit(1); }
  await p.addScriptTag({ content: LIB });
  await p.evaluate(([s, logo]) => M.init(s, logo), [spec, LOGO]);
  const cdp = await p.context().newCDPSession(p);
  await cdp.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
  const n = Math.ceil(spec.total * FPS);
  let blank = null;
  for (let i = 0; i < n; i++) {
    const vis = await p.evaluate(t => M.render(t), i / FPS);
    const f = path.join(outDir, String(i).padStart(5, '0') + '.png');
    if (!vis && blank) { fs.copyFileSync(blank, f); continue; }
    const r = await cdp.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true });
    fs.writeFileSync(f, Buffer.from(r.data, 'base64'));
    if (!vis && !blank) blank = f;
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
