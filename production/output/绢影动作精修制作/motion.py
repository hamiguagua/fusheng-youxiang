"""分镜内保持身份，使用原始时间计算头的惯性、视线超前量和肩带滞后量。
绝不在剪辑点两侧拟合。微表情仍按原工程逐帧求值。
"""
from pathlib import Path
import gzip,json,math
from collections import defaultdict
import numpy as np
from math import sin,cos,exp,sqrt,pi
HERE=Path(__file__).resolve().parent
def sat(a):return max(0.,min(1.,a))
def ease(a):
 x=sat(a);return x*x*(3.-2.*x)
class Performance:
 def __init__(self,k):
  self.k=k
  with gzip.open(HERE/'原始轨迹'/f'{k}.json.gz','rt') as f:meta=json.load(f)
  self.rate=meta['fps'];self.cuts=meta['cuts'];self.n=len(meta['rows'])
  self.shots=defaultdict(set);self.actors={};self.spans=[];self.anchors=defaultdict(list)
  for i,(j,items,calls) in enumerate(meta['rows']):
   if items or calls:self.shots[j].update([e[0][0] for e in items]+calls)
   for name,*p in items:
    if name.startswith('s'):
     self.anchors[j,name].append((i/self.rate+.00365,p[4],p[5],p[6],p[13]))
    if not name.startswith('h'):continue
    key=(j if k>=60 else 0,name)
    # 在同一角色同一景别内对各时刻的眼线与转角作评估
    if key not in self.actors:self.actors[key]=np.full((self.n,9),np.nan)
    self.actors[key][i]=[p[4]*.924+p[7]*.026,p[6],p[8],p[5],p[0],p[1],p[2],p[4],p[7]]
  self.curves={}
  for name,pts in self.anchors.items():
   if len(pts)<4 or max(abs(p[4]) for p in pts)<.001:continue
   from scipy.interpolate import CubicSpline
   ts,xs,ys,ks,steps=np.array(pts).T
   vel=max(abs(np.diff(xs)/np.diff(ts)))
   self.curves[name]=(CubicSpline(ts,xs,bc_type='natural'),CubicSpline(ts,ys,bc_type='natural'),ts[0],ts[-1],float(vel))
  self.frame(0.)
 def frame(self,t):
  self.t=t;self.counts={};self.role='';self.offset=0.;self.force=0.;self.seat=0;self.id=None;self.drift=0
 def preview(self,boy,age,turn,look,dx,angle,j):
  role=self.role
  tag='h'+str(int(boy))+'.'+str(int(age))+'.'+role
  order=self.counts.get(tag,0);self.counts[tag]=order+1
  name=(j if self.k>=60 else 0,tag+'_'+str(order))
  now=turn*.924+dx*.026
  phase=(self.k*.713+(.59 if boy else 0.)+order*2.417+int(age)*.631+sum(map(ord,role))*.37)%(2*pi)
  if name in self.actors:
   A=self.actors[name];f=(self.t-.00365)*self.rate
   lo=max(0,min(self.n-1,int(math.floor(f))));hi=min(lo+1,self.n-1)
   cur=A[lo];e=f-lo
   # 缺帧、切镜、不同头型不跨越，保留独立取景。
   if math.isfinite(cur[0]) and math.isfinite(A[hi,0]):
    def side(d):
     l=max(0,min(self.n-1,lo+d));h=min(l+1,self.n-1);b=A[l];c=A[h]
     if not(math.isfinite(b[0]) and math.isfinite(c[0])):return now,look,angle,0.
     r=1.-ease(abs(cur[6]-b[6])/(.25+.25*cur[6]))
     r*=1.-ease((math.hypot(b[4]-cur[4],b[5]-cur[5])-67)/100.)
     r*=1.-ease((abs(b[0]-now)-.32)/.38)
     x=b[0]+(c[0]-b[0])*e;y=b[1]+(c[1]-b[1])*e;z=b[2]+(c[2]-b[2])*e
     return now+(x-now)*r,look+(y-look)*r,angle+(z-angle)*r,r
    left=side(-2);right=side(2)
    r0=1.-ease((abs(now-(cur[0]+(A[hi,0]-cur[0])*e))-.025)*12.)
    # 头部有极轻的阻尼。眼睛开始转动比头早约两个采样间隔。
    v=(right[0]-left[0])*.5*r0
    vY=(right[1]-left[1])*.5*r0
    lag=((left[0]+right[0])*.5-now)*.205*r0
    ang=((left[2]+right[2])*.5-angle)*.11*r0
    return now+lag-.089*v,angle+ang,v,vY,phase
  return now,angle,0.,0.,phase
 def shoulder(self,t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed):
  self.role=person
  name='s'+person+'.'+pose
  i=self.counts.get(name,0);self.counts[name]=i+1;self.id=name+'_'+str(i)
  pos=(self.seat%5);self.seat+=1
  self.offset=(.081*sin(1.825*self.k+.662*ord(person))+pos*.177) if pos or person in 'jmfragsb' else 0.
  h=(.23*cos(.8*self.k+pos*1.93)+self.offset)
  self.force=math.tanh(turn*1.17)*.89
  if pose=='waltz':return 0.,0.,0.
  return self.force, .4*sin(t*1.7+h*5)+.48*sin(t*2.39-.21+h*4),h
 def leave(self):
  self.role='';self.offset=0.;self.force=0.
