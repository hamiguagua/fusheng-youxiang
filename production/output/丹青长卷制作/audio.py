# 仅用《浮生有相》项目库里的配乐分轨与效果声。按各集表演重新剪辑。
from catalog import *
import numpy as np,soundfile as sf
sys.path.insert(0,str(home.parent/'先导片'/'制作'))
import foley as F
R=48000
sources=sorted((master/'声音').glob('music-*.wav'))+[next((home.parent/'音乐'/'浮生有相').glob('*.wav'))]
sources+=sorted((home.parent/'音乐'/'浮生有相'/'制作文件').glob('music-80*.wav'))
def fx(u,k,p,n):
 r=F.r
 J=1+r.uniform(-.09,.12)
 if k in ('tick','gear','knock','wood','lock','cup','flash'):
  if k=='cup':F.pin(u,.086,p,.53*J);F.wood(u+.03,.037,p,1.71*J)
  elif k=='lock':F.wood(u,.077,p,1.72);F.pin(u+.079,.063,p,.84)
  elif k=='flash':F.wood(u,.062,p,2.74);F.crumple(u,.21,p,.035,13)
  else:
   for j in range({'knock':2,'wood':1,'tick':4,'gear':6}[k]):
    F.wood(u+j*dict(knock=.246,wood=0,tick=1,gear=.182)[k],.055 if k!='tick' else .025,p,(2.51 if k=='tick' else 1.24)*J*(1-.08*(j%2)))
 elif k in ('cloth','paper','leaf','pen','step','run'):
  if k in ('step','run'):
   for j in range(4 if k=='step' else 7):F.step(u+(.45 if k=='step' else .245)*j,p*.49+.51*(j/4-.6),.106*J)
  else:
   d={'paper':.76,'cloth':.56,'pen':1.69,'leaf':1.03}[k]
   F.crumple(u,d,p,.037 if k=='paper' else .018,27)
   if k=='pen':
    a=F.clock(d);F.put(u,F.noise(len(a),1950,6050)*(.009+.004*np.sin(a*56))*np.sin(a*np.pi/d)**2,p)
 elif k in ('thunder','boom','drop','heart'):
  F.thud(u,.162 if k!='heart' else .096)
  if k=='thunder':
   a=F.clock(3.4);F.put(u,F.noise(len(a),64,218)*.084*np.exp(-.91*a)*(1-np.exp(-48*a))*(.6+.23*np.sin(a*16)),p)
   F.crumple(u,.44,p,.055,17)
  if k=='heart':F.thud(u+.28,.065)
  if k=='drop':F.wood(u+.064,.04,p,.69)
 elif k in ('wave','wind','door'):
  if k=='door':F.creak(u,1.14,p,.019);F.wood(u+1.18,.057,p*.62,.68)
  else:F.gust(u,3.5,.022 if k=='wind' else .043,p)
 elif k in ('bird','water','chime','bell','ring'):
  if k in ('bell','chime','ring'):
   F.pin(u,.078,p,{'ring':.79,'bell':.41,'chime':1.11}[k]*J)
   if k=='ring':F.pin(u+.29,.048,p,.85*J)
  else:
   for i in range(4 if k=='bird' else 9):
    w=F.clock(r.uniform(.11,.26));vv=w/w[-1]
    sig=np.sin(np.pi*vv)**2
    if k=='bird':freq=(r.uniform(2100,3000)+750*np.sin(4*vv+i)+90*np.sin(18*vv))
    else:freq=r.uniform(670,1250)*(1+.54*vv)
    F.put(u+i*(.39 if k=='bird' else .174),.023*sig*np.sin(np.cumsum(freq)*(2*np.pi/R)),p)
 else:raise ValueError(k)
def soundtrack(d,D,cues):
 N=d['key'];I=d['who'];Y=d['season'];F.r=r=np.random.default_rng(393+N)
 F.D=D;F.N=L=R*D;t=F.t=np.arange(L,dtype='f')/R
 F.a=a=np.zeros((L,2),'f')
 def smooth(v):v=np.clip(v,0,1);return v*v*(3-2*v)
 def music(which,at,duration,pick,weight,fade):
  p=sources[which];f=sf.info(p);start=round(max(0,f.frames-duration*f.samplerate-1)*pick)
  assert f.samplerate==R,(f.samplerate,p)
  b=sf.read(p,start=start,frames=int(duration*R),dtype='float32',always_2d=True)[0]
  n=min(len(b),len(a)-round(at*R));x=t[:n]
  envelope=smooth(x/fade)*smooth((x[-1]-x)/fade)*weight/(np.sqrt(np.mean(b*b))+1.e-7)
  a[round(at*R):round(at*R)+n]+=b[:n]*envelope[:,None]
 mid=round(D*(.45+r.uniform(-.06,.08)),2)
 first=[0,2,1][I] if N%4 else [6,4,5][I]
 second=[[3,4,0,6],[2,6,3,4],[5,1,4,3]][I][(Y+d['ep'])%4]
 if second==first:second=3
 music(first,0,mid+2.61,r.random(),.077,1.87)
 music(second,mid-1.23,D-mid+1.23,r.random(),.083,1.88)
 a*=np.interp(t,[0,4,D*.57,D*.72,D*.8,D*.88,D-3,D],[.81,.95,.83,.57,.19 if I!=2 else .51,.86,.91,0]).astype('f')[:,None]
 for j in range(2):
  # 窗外的风。向同一镜头加入宽立体声底噪。
  z=r.normal(0,.58,round(D*700)).astype('f')
  a[:,j]+=np.interp(t,np.linspace(0,D,len(z)),z)*(.004+.002*np.cos(t*1.13))
 if N in (61,62):
  for j in range(2):a[:,j]+=r.normal(0,.007,len(t)).astype('f')*(.7+.32*np.cos(t*1.4))
 for at,k in cues:fx(float(at),k,r.uniform(-.45,.45),N)
 a*=smooth(t/.29)[:,None]*smooth((D-t)/.71)[:,None]
 a[:]=np.tanh(a*min(2.1,.118/(np.sqrt(np.mean(a*a))+.00001)))*.88
 wav=home/f'轨{N}.wav'
 sf.write(wav,a,R)
 return wav
