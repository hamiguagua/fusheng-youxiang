"""从发行版索引载入 216 集分镜、时长和文件名。绘图无需下载影片。"""
from pathlib import Path
import sys,os,csv,shutil,json,subprocess, time,math,random
sys.dont_write_bytecode=True
base=Path(__file__).resolve().parent
os.chdir(base)
sys.path.insert(0,str(base.parent/'丹青长卷制作'))
from screen import load_lib
from catalog import SHOW,master,out as prior
import skia as sk,moderngl as gl, numpy as np, av
from PIL import Image
folder=base.parent/'浮生有相·绢影全八季'
reference=base.parent/'光·绢影试片'
ff=os.environ.get("FFMPEG","ffmpeg")
data=list(csv.DictReader((base.parents[2]/'data'/'episodes.csv').open(encoding='utf-8-sig')))
assert len(data)==216
for line in data:
 key=((int(line['季'])-1)*9+int(line['集']))*10+['纸上身','一身轻重','恰逢春'].index(line['篇章'])
 d=SHOW[key]
 assert d['title']==line['片名']
 name=line['视频'].replace('动作精修版','绢影精修版')
 fn=folder/name
 d.update(row=line,length=int(line['时长（秒）']),dest=fn,jacket=fn.with_name(fn.stem+'-封面.jpg'))
def readFirst(n):
 sys.modules.pop('studio',None)
 f=master/'丹青版'/'render.py'
 save=sys.argv
 sys.argv=['render.py',str(n),'proof']
 g={'__name__':'bound','__file__':str(f)}
 try:
  exec(compile(f.read_text('utf8').split("\nns['master']")[0],str(f),'exec'),g)
 finally:os.chdir(base);sys.argv=save
 return g['ns']
def readLater():
 sys.modules.pop('studio',None)
 try:return load_lib()
 finally:os.chdir(base)
if __name__=='__main__':
 if sys.argv[1]=='take':
  # 光由独立的精修工程生成，采用重拍后的长镜头。
  d=SHOW[310];d['dest'].parent.mkdir(exist_ok=True,parents=True)
  fresh=base/'记录/光终剪临时.mp4'
  shutil.copyfile(reference/'光·终剪版.mp4',fresh)
  os.replace(fresh,d['dest'])
  subprocess.run([ff,'-loglevel','error','-y','-i',str(reference/'光·绢影版封面.png'),'-q:v','1','-pix_fmt','yuvj444p','-frames:v','1','-update','1',str(d['jacket'])],check=True)
  print(d['dest'],d['dest'].stat().st_size,Image.open(d['jacket']).size)
  print('duration',sum(d['length'] for d in SHOW.values()))
 if sys.argv[1]=='info':
  import inspect
  for n in map(int,sys.argv[2:]):
   g=readFirst(n) if n<60 else readLater()
   e=n%10
   print(n,g['dur'],g['titles'],g.get('shots',['']*3)[e])
   fn=g['visit'+'ABC'[e]]
   print('visit',fn.__code__.co_filename,fn.__code__.co_names)
   for item in ['board','hand4','coat61','face61','torso','baby','family','cherub','writeHand','jointEye','flatArm']:
    if callable(g.get(item)):print(item,inspect.signature(g[item]))
