from project import *
from collections import Counter,defaultdict
import gzip,traceback
tracks=WORK/'原始轨迹';tracks.mkdir(exist_ok=True)
fps=15
def dummy(*x,**kw):return None
class Recorder:
 def __init__(self,n):
  self.n=n
  for k in ('bodySilk','ov','stroke','legsForBody','kidLegs5','sideDress','flatArm','piping','shineSilk','stageSilk','leaf','label','wearable','ln','inked','glow','rect','path','timepiece','fingerSheet','tint','vignette','dust','rain','showTitle','sealEnd','endcard','layerSilk','clothtop','tableX','backHair','handDigitInk_unset'):
   if k in n:n[k]=dummy
  self.star=n.get('starPlayer')
  if self.star:n['starPlayer']=self.actor
  n.update(hSilk=self.head,agedHead=self.head,baby=self.baby,windowChild=self.baby,hand4=self.palm)
  for tag in ('palmMeet','sheetHand','holdAtRim','childHand','grip','infant','sleevePortrait','writeHand','handB','embraceX','fullHand','oldhand','restPalm','sleeveTo','handX','forefather','cheek4','penX','pen','foreX'):
   if callable(n.get(tag)):n[tag]=self.trace(n[tag],tag)
  self.start()
 def start(self):
  self.counts=Counter();self.items=[];self.who='';self.calls=set()
 def trace(self,func,name):
  def wrapper(*p,**kw):
   self.calls.add(name)
   return func(*p,**kw)
  return wrapper
 def add(self,tag,values):
  mid=self.n['c'].getTotalMatrix();coord=mid.mapXY(0,0)
  x=coord.x();y=coord.y();scale=math.hypot(mid.getScaleX(),mid.getSkewY());phi=math.degrees(math.atan2(mid.getSkewY(),mid.getScaleX()))
  j=self.counts[tag];self.counts[tag]+=1
  self.items.append([tag+'_'+str(j),*[round(float(i),5) for i in (x,y,scale,phi,*values)]])
 def actor(self,t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
  self.who=person
  self.add('s'+person+'.'+pose,[x,y,k,emotion,turn,down,tilt,motion if not isinstance(motion,(list,tuple)) else 1,talk,step,closed])
  self.star(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed);self.who=''
 def head(self,t,boy,age,turn,joy,pain,look,dx,angle,eye,mouth,wet=0):
  self.add('h'+str(int(boy))+'.'+str(int(age))+'.'+self.who,(turn,joy-pain,look,dx,angle,eye,mouth,wet))
 def baby(self,t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
  self.add('b'+str(int(boy)),(x,y,k,emotion,cry,blink,gaze,twist))
 def palm(self,t,x,y,k,ang,d=1,close=0,spread=0,point=0,adult=False,shade=False):
  self.add('p'+self.who,(x,y,k,ang,d,close,spread,point,adult,shade))
def scan(keys):
 reduced();f=Basis(180);cache=None
 for k in keys:
  if k==310:continue
  file=tracks/f'{k}.json.gz'
  if file.is_file():continue
  f.bind(SHOW[k]);ns=f.ns
  if cache!=id(ns):r=Recorder(ns);cache=id(ns)
  canvas=sk.Canvas(1,1)
  ns['c']=ns['m'].c=ns['M'].c=canvas
  rows=[];cd=Counter();t0=time.monotonic()
  cuts=[float(v) for v in ns.get('shotClock',[])]
  for j in range(int(f.len*fps)):
   t=j/fps+.00365
   if k<60: ns.update(T0=t,stillX=False,V=t%5/5,J=int(t/5))
   r.start();canvas.save()
   f.visit(t)
   canvas.restore()
   assert canvas.getSaveCount()==1
   rows.append([int(ns['J']),r.items,sorted(r.calls)])
   cd.update(i[0][0] for i in r.items);cd.update(r.calls)
  with gzip.open(file.with_suffix('.tmp'),'wt',encoding='utf8',compresslevel=2) as g:json.dump(dict(k=k,fps=fps,cuts=cuts,rows=rows,counts=cd),g,separators=(',',':'))
  os.replace(file.with_suffix('.tmp'),file)
  print(k,SHOW[k]['title'],round(time.monotonic()-t0,2),dict(cd),flush=True)
if __name__=='__main__':scan([int(v) for v in sys.argv[1:]] or sorted(SHOW))
