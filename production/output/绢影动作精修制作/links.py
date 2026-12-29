"""保留真实的硬切，匹配同场连续表演的前后动作、脚步和镜头。
舞台、构图与角色重叠时才共享锚点。只对分镜参数求值，不叠化两个画面。
"""
import bisect,inspect,math,json,re,gzip
from pathlib import Path
from collections import defaultdict
from math import cos,sin,pi
import numpy as np
HERE=Path(__file__).resolve().parent
EDITS=json.loads((HERE/'接戏.json').read_text(encoding='utf8'))
MATCH=defaultdict(set)
for r in EDITS['same']:MATCH[r['k']].add(r['j'])
# 同一只纸箱里的物品与收拾的手按顺序移动，同一段舞步和鼓掌不切断。
MATCH[710].update(range(2,10))
MATCH[670].update((2,3,6,7,8,9))
MATCH[700].update((3,4,5,6))
MATCH[650].update((2,5,6,7))
MATCH[672].update((5,6,7,8,9))
MATCH[720].update((3,4,7,8,9))
MATCH[402].update(range(6,10))
MATCH[722].update(range(5,10))
MATCH[111].add(7)
MATCH[211].add(4)
MATCH[291].update((7,8,9))
MATCH[280].update((6,9))
MATCH[520].update((2,3,4,7))
MATCH[250].add(4)
MATCH[271].add(2)
MATCH[251].add(2)
MATCH[261].update((4,7))
def span(q):
 x=max(0.,min(1.,q));return x*x*x*(10.+x*(6.*x-15.))
def storyclock(ns,visit):
 fns=[visit]
 if 'common4' in visit.__code__.co_names:fns+=[ns['common4'],ns['runview']]
 cuts={0.,float(ns['Tfilm'])}
 for func in fns:
  cuts.update(float(z) for z in re.findall(r'\bt\s*<\s*(\d+\.?\d*)',inspect.getsource(func)))
 return sorted(t for t in cuts if t<=ns['Tfilm'])
def connect(sf):
 n=sf.ns;k=sf.i;plan=sf.plan
 plan.links=MATCH[k]
 plan.joinChanges={};plan.turnExtra=0.;plan.lookExtra=0.
 if k<60:
  sf.cuts=plan.cuts=storyclock(n,sf.visit)
  backdrop=n['stageSilk']
  def earlySilk(*args,**kw):
   i=max(0,min(len(plan.cuts)-2,bisect.bisect_right(plan.cuts,plan.t)-1))
   j=n['J'];n['J']=int(plan.cuts[i]/5)
   try:return backdrop(*args,**kw)
   finally:n['J']=j
  n['stageSilk']=earlySilk
  return
 if '_coherent' not in n:
  _stage=n['stageSilk'];cam=n['cam'];prior=n['starPlayer']
  def stableLayer(*args,**kw):
   j=n['J'];prev=j
   while prev in n['liveTrack'].links:prev-=1
   n['J']=prev
   try:return _stage(*args,**kw)
   finally:n['J']=j
  def cameraRun():
   j=n['J'];k=n['N'];q=n['V'];links=n['liveTrack'].links
   def lens(i,u):
    r=u if (k+i)%3 else 1.-u
    return np.array([270.+(r-.5)*17.*sin(7*k+i),480.+7.*cos(k+i)*r,1.017+(.045+.031*(i%3))*r])
   if j not in links and j+1 not in links:
    return cam(*lens(j,q*q*(3.-2.*q)))
   # 保留推拉方向，衔接处的焦距和画心相同。
   a=lens(j,0.);b=lens(j,1.)
   if j in links:a=(a+lens(j-1,1.))*.5
   if j+1 in links:b=(b+lens(j+1,.0))*.5
   w=q*q*(3.-2.*q)
   drift=(lens(j,.5)-(a+b)*.5)*(.55*sin(pi*q)**2)
   cam(*(a*(1.-w)+b*w+drift))
  def continuous(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
   plan=n['liveTrack'];j=n['J']
   plan.turnExtra=0.;plan.lookExtra=0.
   if j in plan.links:
    name='s'+person+'.'+pose
    identity=name+'_'+str(plan.counts.get(name,0))
    r=plan.joinChanges.get((j,identity))
    if r is not None:
     d=plan.t-plan.cuts[j]
     # 贴近同一机位时，将上一个动势带入本镜；口型按当下的音轨原时刻重算。
     x+=r[0]*(1.-span(d/1.08));y+=r[1]*(1.-span(d/1.08));k+=r[2]*(1.-span(d/1.08))
     emotion+=r[3]*(1.-span(d/1.24))
     duration=1.11+.58*min(1.,abs(r[4]))
     if abs(r[4])>.051:
      turn+=r[4]*(1.-span(d/duration))
      plan.turnExtra=r[4]*.5*(span((d-.133)/duration)-span((d+.133)/duration))
     if abs(r[5])>.065:
      down+=r[5]*(1.-span(d/1.08));plan.lookExtra=r[5]*.5*(span((d-.133)/1.08)-span((d+.133)/1.08))
     if abs(r[6])>.16:tilt+=r[6]*(1.-span(d/1.09))
     if not isinstance(motion,(tuple,list)) and abs(r[7])>.03:
      if r[7]>.76 and pose in ('heart','hold','watch','chin','hand','pin','palm','fear'):
       # 连续的拿、看、捂胸，只稍微放松，不能让手掉回身侧再抬起。
       motion=motion+(1.-motion)*min(1.,r[7])*(1.-.169*span(d/1.73))
      else:
       motion+=r[7]*(1.-span(d/1.42))
      motion=max(0.,min(1.,motion))
     if abs(r[9])>.05:step+=r[9]*(1.-span(d/.79))
     if abs(r[10])>.035:closed=max(0.,min(1.,closed+r[10]*(1.-span(d/.58))))
   try:return prior(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
   finally:plan.turnExtra=plan.lookExtra=0.
  code=inspect.getsource(n['showFilm'])
  code=code[:code.index(' q=E(0,1,V)')]+' cameraRun()\n'+code[code.index(' if Y==1:firstStory()'):]
  n.update(_coherent=True,cameraRun=cameraRun,stageSilk=stableLayer,starPlayer=continuous)
  exec(compile(code,'连贯表演与摄影机','exec'),n)
 sf.visit=n['showFilm']
 if not plan.links:return
 with gzip.open(HERE/'原始轨迹'/f'{k}.json.gz','rt') as h:tracks=json.load(h)['rows']
 for j in sorted(plan.links):
  cut=int(math.ceil((plan.cuts[j]-.00365)*15.))
  def collect(i):return {key:np.array(vals[4:],float) for key,*vals in tracks[i][1] if key.startswith('s')}
  left=collect(cut-1);right=collect(cut)
  for identity in left.keys()&right.keys():
   a=left[identity];b=right[identity];d=a-b
   if abs(d[2])>.15 or np.hypot(d[0],d[1])>35:continue
   # 经过临界点的机位始终保持同一套骨架。正常连续的匀速运动无需再纠正。
   if (a[2]-1.7)*(b[2]-1.7)<0 or {j,j-1}&n['variableSilk']:n['variableSilk'].update((j,j-1))
   pre=collect(cut-2).get(identity,a);post=collect(cut+1).get(identity,b)
   gap=d+.5*(a-pre+post-b)
   gap[np.abs(gap)<.007]=0.
   if identity.endswith('.waltz_0'):gap[:]=0.
   if k==331 or (k==700 and j in (3,4,5,6)):gap[7]=0.
   if k in (260,262) and j in ((2,5,6,9) if k==260 else (4,)):gap[0]=0.
   if abs(d[0])<1 or abs(d[0])<3*abs(a[0]-pre[0]):gap[0]=0.
   if abs(d[1])<1 or abs(d[1])<3*abs(a[1]-pre[1]):gap[1]=0.
   plan.joinChanges[j,identity]=gap.tolist()
 # 跨相邻镜头保留步相，不把着地的一瞬重置为摆动。
 from scipy.interpolate import CubicSpline
 groups=defaultdict(list)
 for j,tag in plan.curves:
  i=j
  while i in plan.links and (i-1,tag) in plan.curves:i-=1
  groups[i,tag].append(j)
 for (i,tag),seq in groups.items():
  if len(seq)<2:continue
  points=sum((plan.anchors[j,tag] for j in sorted(seq)),[])
  ts,xs,ys,ks,steps=np.array(points).T
  if max(np.diff(ts))>.21 or max(abs(np.diff(xs)))>38:continue
  vel=max(abs(np.diff(xs)/np.diff(ts)))
  curve=(CubicSpline(ts,xs,bc_type='natural'),CubicSpline(ts,ys,bc_type='natural'),ts[0],ts[-1],float(vel))
  for j in seq:plan.curves[j,tag]=curve
