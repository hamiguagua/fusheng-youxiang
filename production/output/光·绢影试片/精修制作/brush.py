# 540×960 比例设计，逐帧采样，所有动画时间单位为秒。
from pathlib import Path
from math import *
from functools import lru_cache
import sys,re,os,random,subprocess,shutil,time
import skia as s, moderngl as gl, numpy as np
from PIL import Image
here=Path(__file__).resolve().parent
os.chdir(here)
out=here.parent
cache=lru_cache
tau=pi*2
INK='211617';DARK='110f13';GOLD='e9b561';IVORY='f5daa1'
def sat(q):return 0. if q<0 else 1. if q>1 else q
def E(a,b,t):
 v=sat((t-a)/(b-a));return v*v*(3-2*v)
def S(a,b,t):
 v=sat((t-a)/(b-a));return v*v*v*(10+v*(6*v-15))
def F(t,a,w):return exp(-((t-a)/w)**2)
def W(t,a,b,d):return E(a-d,a+d,t)*E(b+d,b-d,t)
def mix(a,b,n):return a+(b-a)*n
def breath(t):return .63*sin(t*2.1)+.27*sin(2.89*t+.9)
def blink(t,*times):
 a=min((t-q for q in times),key=abs)
 return 1-E(-.079,.005,a)*E(.147,.029,a)
def U(x=0,y=0,k=1,r=0,ky=None):
 c.save()
 if x or y:c.translate(x,y)
 if r:c.rotate(r)
 if k!=1 or ky!=None:c.scale(k,k if ky==None else ky)
def V():c.restore()
def clip(p):
 c.save();c.clipPath(path(p),doAntiAlias=True)
def cr(x,y,w,h):
 c.save();c.clipRect(s.Rect.MakeXYWH(x,y,w,h))
@cache(8192)
def co(q):return (255<<24)|int(q,16)
def clr(q,a=1):
 if isinstance(q,tuple):return clr(q[0],q[1]*a)
 return (int(255*sat(a))<<24)|int(q,16)
@cache(1024)
def lineShade(x,y,X,Y,q):return s.GradientShader.MakeLinear([(x,y),(X,Y)],[clr(z) for z in q])
def lin(x,y,X,Y,*q):return lineShade(x,y,X,Y,q)
def rad(x,y,n,*q):return s.GradientShader.MakeRadial((x,y),n,[clr(z) for z in q])
sticky={}
def pinShader(q):
 sticky[q]=shaderInk(q);return q
@cache(512)
def shaderInk(q):
 z=s.Paint(AntiAlias=True);z.setShader(q)
 return z
def paint(q,a=1,w=0):
 if isinstance(q,str):
  z=s.Paint(AntiAlias=True);z.setColor(co(q))
 else:
  base=sticky.get(q) or shaderInk(q)
  if a==1 and w==0:return base
  z=s.Paint(base)
 z.setAlphaf(sat(a))
 if w>0:z.setStyle(s.Paint.kStroke_Style);z.setStrokeWidth(w);z.setStrokeCap(s.Paint.kRound_Cap);z.setStrokeJoin(s.Paint.kRound_Join)
 return z
def rect(x,y,w,h,q,a=1,r=0):
 if a<=0:return
 p=s.Rect.MakeXYWH(x,y,w,h)
 if r:c.drawRoundRect(p,r,r,paint(q,a))
 else:c.drawRect(p,paint(q,a))
def box(x,y,w,h,q,bd=INK,lw=1,r=0):
 rect(x-w/2,y-h/2,w,h,q,1,r)
 if bd:c.drawRoundRect(s.Rect.MakeXYWH(x-w/2,y-h/2,w,h),r,r,paint(bd,1,lw))
def o(x,y,w,h,q,a=1,lw=0):
 if a>0 and w>0 and h>0:c.drawOval(s.Rect.MakeXYWH(x-w,y-h,2*w,2*h),paint(q,a,lw))
def l(x,y,X,Y,q,a=1,w=1):
 if a>0:c.drawLine(x,y,X,Y,paint(q,a,w))
def bez(x,y,a,b,d,e,X,Y,q,z=1,w=1):c.drawPath(s.Path().moveTo(x,y).cubicTo(a,b,d,e,X,Y),paint(q,z,w))
def poly(ls,q,a=1,w=0):c.drawPath(s.Path.Polygon(ls,True),paint(q,a,w))
@cache(5000)
def svg(code):
 p=s.Path()
 for tok in re.findall('[MLQCZ][^MLQCZ]*',code):
  ch=tok[0]
  if ch=='Z':p.close();continue
  t=[float(v) for v in tok[1:].replace(',',' ').split()]
  if ch=='M':p.moveTo(*t[:2]);t=t[2:];ch='L'
  n={'L':2,'Q':4,'C':6}[ch]
  for i in range(0,len(t),n):{'L':p.lineTo,'Q':p.quadTo,'C':p.cubicTo}[ch](*t[i:i+n])
 return p
def path(q):return svg(q) if isinstance(q,str) else q
def p(z,q,a=1,w=0):
 if a>0:c.drawPath(path(z),paint(q,a,w))
def edge(z,q,b=INK,w=1.45):
 p(z,q)
 if b:p(z,b,1,w)
def fog(x,y,w,h,q,a):
 if a<=0:return
 U(x,y,w,0,h)
 o(0,0,1,1,rad(0,0,1,q,(q,.36),(q,0)),a)
 V()
def light(x,y,r,q='ffb342',a=.7):
 if r<=0 or a<=0:return
 z=s.Paint(paint(rad(x,y,r,q,(q,.29),(q,.086),(q,.027),(q,0)),a))
 z.setBlendMode(s.BlendMode.kScreen);c.drawCircle(x,y,r,z)
def tint(q,a=1):rect(-120,-120,792,1233,q,a)
def cam(x=270,y=480,k=1,r=0):U(270,480,k,r);c.translate(-x,-y)
@cache(20)
def still(q):
 src=here/Path(q)
 if not src.is_file():src=here.parent/'制作'/src.name
 b=s.Data.MakeWithCopy(src.read_bytes())
 return s.Image.MakeFromEncoded(b).makeTextureImage(gctx,s.GrMipmapped.kYes)
def bg(q,x=270,y=480,k=1,a=1):
 im=still(q+'.png');h=k*960;w=h*im.width()/im.height()
 c.drawImageRect(im,s.Rect.MakeXYWH(x-w/2,y-h/2,w,h),s.SamplingOptions(s.FilterMode.kLinear),paint('ffffff',a))
@cache(64)
def font(name,h):
 f=s.Font(s.Typeface.MakeFromFile((os.environ.get('FUSHENG_FONT') or os.path.join(os.environ.get('FUSHENG_FONTS','C:/Windows/Fonts'),name+'.TTF'))),h);f.setSubpixel(True);f.setEdging(s.Font.Edging.kAntiAlias);return f
def text(q,x,y,h,col=IVORY,a=1,track=0,name='STKAITI'):
 f=font(name,h);x-=.5*(sum(f.measureText(g) for g in q)+(len(q)-1)*track)
 for g in q:
  c.drawString(g,x,y,f,paint(col,a));x+=track+f.measureText(g)
def ginkgo(x,y,k,r,q=GOLD,a=1):
 U(x,y,k,r)
 p('M0 37 C-31 13 -65 12 -63 -11 Q-60 -19 -49 -19 Q-51 -28 -41 -27 Q-35 -42 -24 -35 Q-17 -47 -3 -38 L0 -18 Q3 -46 11 -39 Q23 -44 27 -35 Q37 -39 44 -27 Q55 -25 55 -14 C73 -8 28 11 0 37Z',q,a)
 for u in range(-4,5):
  bez(0,36,u*3,13,u*11,-9,u*13,-35+1.45*u*u,'65341e',a*.66,1.39)
 bez(0,34,-1,54,16,60,19,64,q,a,2.4);V()
def motes(t,n=38,strength=.6):
 for i in range(n):
  x=(171.46*i+13*sin(t*.71+i*2.14)+5*t)%552-5
  y=(73.17*i-t*(5.71+i%5)+9*sin(i*8+t))%979
  o(x,y,.59+.27*(i%4),.79+.18*(i%3),'ffdb87',strength*(.55+.43*sin(i*.94+t*2.01)))
def load_scene():
 for name in ['portrait','hands','house','crowd','shots','velvet','actor','palm','gallery','sequence','lookers','retake']:
  file=here/(name+'.py')
  if file.exists():exec(compile(file.read_text('utf-8'),str(file),'exec'),globals())
