from pathlib import Path
import sys,os,inspect,math,ctypes
WORK=Path(__file__).resolve().parent
SRC=WORK.parent/'绢影全八季制作'
sys.path.insert(0,str(SRC))
if str(WORK) not in sys.path:sys.path.insert(0,str(WORK))
from 行步校片 import Walking,Frame,SHOW
from 掌相校片 import Gestures
from library import *
ROOT=Path(os.environ.get('FUSHENG_WORKDIR', WORK.parent/'浮生有相·动作精修全八季')).resolve()
LIGHT=reference/'转脸修订'/'光·转脸修订版.mp4'
PROOF=WORK/'校片'
LOG=WORK/'记录'
TEMP=WORK/'暂存'
for p in (ROOT,PROOF,LOG,TEMP):p.mkdir(parents=True,exist_ok=True)
WIDE=json.loads((SRC/'记录/全身换镜表.json').read_text('utf8'))
def reduced():
 if os.name=='nt':
  f=ctypes.windll.kernel32
  f.SetPriorityClass(f.GetCurrentProcess(),0x4000)
def movie(k):
 v=SHOW[k]['dest']
 return ROOT/str(v.relative_to(folder)).replace('绢影精修版','动作精修版')
def cover(k):return movie(k).with_name(movie(k).stem+'-封面.jpg')
def srcmovie(k):return LIGHT if k==310 else SHOW[k]['dest']
def storejson(file,doc):
 tmp=file.with_suffix('.new')
 tmp.write_text(json.dumps(doc,ensure_ascii=False,indent=1,default=str),encoding='utf-8');os.replace(tmp,file)
class Basis(Walking):
 def bind(self,d):
  if d['key']<60:
   Frame.bind(self,d)
  else:
   super().bind(d)
  self.ns['variableSilk']=set(WIDE.get(str(self.i),{}).get('wide',[]))
if __name__=='__main__':
 f=Basis(270)
 for k in map(int,sys.argv[1:]):
  f.bind(SHOW[k]);n=f.ns
  print(k,SHOW[k]['title'],selfclock:=n.get('shotClock'),f.samples)
  print('actor',[(v,n[v].__code__.co_filename,n[v].__code__.co_firstlineno) for v in ('hSilk','_savedPlayer','older4','childHand','blip','hand4','agedHead','baby','foreX','starPlayer','sheetHand','board','family','body4','coat61') if callable(n.get(v))])
  print('visit',f.visit.__code__.co_filename,f.visit.__code__.co_names)
  for name in ('_savedPlayer','blip','showFilm'):
   if name in n:
    try:print(inspect.getsource(n[name])[:2200])
    except:print(n[name].__code__.co_names)
  f.draw(3.5)
