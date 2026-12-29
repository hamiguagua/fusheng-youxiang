from 杯盏校片 import Inset
from batch import *
import batch as run
class Gestures(Inset):
 def bind(self,d):
  super().bind(d)
  if not self.ns.get('gripRevised'):
   f=base/'鼓掌与持物.py'
   exec(compile(f.read_text('utf-8'),str(f),'exec'),self.ns)
   self.ns['gripRevised']=1
if __name__=='__main__':
 keys=json.loads((base/'记录/旧角色调用.json').read_text('utf-8'))['sheetHand']+[470,482]
 if len(sys.argv)>1 and sys.argv[1]=='take':
  run.Frame=Gestures
  todo=list(map(int,sys.argv[2:]))
  assert todo and set(todo)<=set(keys)
  run.batch(todo)
 else:
  f=Gestures(540)
  A=[(470,[17,4*math.pi/9*12.25,2*math.pi/9*25,43]),(200,[12,18,27,28]),(421,[7,14,24,31]),(640,[9,14,29,44])]
  for n,(k,ts) in enumerate(A):
   f.bind(SHOW[k])
   book=Image.new('RGB',(1080,480))
   for j,sec in enumerate(ts):book.paste(f.draw(sec).resize((270,480),Image.Resampling.LANCZOS),(270*j,0))
   book.save(base/'校样'/('掌相'+str(n)+'.jpg'),quality=96,subsampling=0)
