from project import *
from motion import Performance
from links import connect
import textwrap,bisect
def install(ns,name,optional=False):
 file=WORK/name
 if not file.exists() and optional:return
 exec(compile(file.read_text('utf8'),str(file),'exec'),ns)
class Feature(Basis):
 def bind(self,d):
  super().bind(d)
  self.plan=Performance(d['key'])
  ns=self.ns
  ns['liveTrack']=self.plan
  if 'continuousHead' not in ns:
   install(ns,'face.py')
   if self.i>=60:
    install(ns,'actor.py',True)
    install(ns,'walk.py',True)
   for file in ('gesture.py','nursery.py','shots.py','ink.py','retakes.py'):
    install(ns,file,True)
  self.cuts=self.plan.cuts
  if self.i<60:self.cuts=[]
  connect(self)
  self.double=True
 def native(self,t):
  self.plan.frame(t)
  super().native(t)
 def shutter(self,t):
  if not self.double:return False
  # 同一帧的曝光样本只来自切点同一侧，不把两个景别重叠在一起。
  if self.cuts:
   i=bisect.bisect_right(self.cuts,t+.0004)
   if i>=len(self.cuts) or self.cuts[i]-t<=.00691:return False
  return True
env={}
exec(textwrap.dedent(inspect.getsource(Frame.draw)).replace('dual=False','dual=(raw and self.shutter(t))'),vars(sys.modules[Frame.__module__]),env)
Feature.draw=env['draw']
