import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT='/tmp/claude-0/s/785002009242/scratchpad/sprint'
RAW=f'{ROOT}/raw'; F=f'{ROOT}/fonts'
BOD=f'{F}/f2.ttf'; BODI=f'{F}/f1.ttf'; JOST=f'{F}/f4.ttf'; JOSTM=f'{F}/f5.ttf'
GRADE="eq=contrast=1.07:saturation=1.14:gamma=0.97,unsharp=5:5:0.45:5:5:0.0"
def cropf(z=1.0,cx=0.5,cy=0.5):
    W=int(2160/z)//2*2; H=int(3840/z)//2*2
    X=min(max(int(cx*2160-W/2),0),2160-W); Y=min(max(int(cy*3840-H/2),0),3840-H)
    return f"crop={W}:{H}:{X}:{Y},scale=1080:1920:flags=lanczos"
def frame(clip,t,out,z=1.0,cx=0.5,cy=0.5,small=True):
    vf=cropf(z,cx,cy)+","+GRADE+(",scale=360:640" if small else "")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{RAW}/{clip}.mov','-vf',vf,'-frames:v','1','-q:v','3',out],check=True)
