"""片内逐帧局部检查。记录小面积突变，比如落笔、物件入画或手指的接触。"""
from take import *
from links import MATCH
import numpy as np
LOCAL=LOG/'局部实片'
LOCAL.mkdir(exist_ok=True)
def pairframes(k,src=None):
 path=movie(k) if not src else src
 n=SHOW[k]['length']*60
 args=[ff,'-nostdin','-hide_banner','-v','error','-xerror','-c:v','h264_cuvid','-resize','108x192','-i',str(path),'-an','-sn','-vf','format=gray','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','pipe:1']
 p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,creationflags=FLAG)
 if p.returncode or len(p.stdout)!=n*108*192:
  args=[ff,'-nostdin','-hide_banner','-v','error','-xerror','-threads','3','-i',str(path),'-an','-sn','-vf','scale=108:192:flags=fast_bilinear,format=gray','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','pipe:1']
  p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,creationflags=FLAG,check=True)
 raw=np.frombuffer(p.stdout,dtype=np.uint8).reshape(-1,192,108)
 assert len(raw)==n
 return raw
def find(k,raw,rec):
 n=len(raw)
 scores=np.zeros((n,32,18),np.float32)
 for a in range(1,n,96):
  b=min(a+96,n)
  delta=np.abs(np.subtract(raw[a:b],raw[a-1:b-1],dtype=np.int16))
  scores[a:b]=np.sum(delta.reshape(b-a,32,6,18,6),axis=(2,4),dtype=np.uint16)/36.
 flat=scores.reshape(n,-1)
 peak=flat.max(1)
 # 平滑运动在相邻帧也带来变化。检查邻域基线以上的单帧峰值。
 close=np.maximum(np.roll(peak,-1),np.roll(peak,1))
 near=np.maximum(np.roll(peak,2),np.roll(peak,-2))
 single=peak-1.74*close-.18*near
 mark=np.zeros(n,dtype=np.int16)
 for j,c in enumerate(rec['cuts']):
  i=int(math.ceil((c-.0004)*60.))
  mark[max(0,i-1):i+2]=j+1
 if k==310:
  mark[:1261]=-1;mark[1559:]=-1
 mark[:10]=-1;mark[-10:]=-1
 idx=np.flatnonzero((single>14.5)&(peak>21.5)&(mark>=0))
 events=[];seams=[]
 for i in idx:
  j=int(mark[i]-1)
  if j!=-1 and j not in MATCH[k]:continue
  cell=flat[i].argmax()
  e=[int(i),round(float(peak[i]),2),round(float(single[i]),2),int(cell%18*60+30),int(cell//18*60+30),j]
  (seams if j>=0 else events).append(e)
 return events,seams
def audit(k):
 path=movie(k);stamp=path.stat().st_mtime_ns
 dest=LOCAL/f'{k}.json'
 if dest.is_file():
  meta=json.loads(dest.read_text('utf-8'))
  if meta['stamp']==stamp:return meta
 rec=json.loads((LOG/f'{k}-成片.json').read_text(encoding='utf8'))
 raw=pairframes(k)
 events,seams=find(k,raw,rec)
 meta=dict(key=k,title=SHOW[k]['title'],stamp=stamp,frames=len(raw),events=events,seams=seams)
 if path.stat().st_mtime_ns==stamp:storejson(dest,meta)
 print(k,len(events),len(seams),[(round(e[0]/60.,3),e[2]) for e in sorted(events+seams,key=lambda e:-e[2])[:6]],flush=True)
 return meta
def collate(which=0):
 found=[]
 for path in LOCAL.glob('*.json'):
  z=json.loads(path.read_text('utf8'));k=z['key']
  if movie(k).stat().st_mtime_ns!=z['stamp']:continue
  for a in z['events']+z['seams']:
   if a[2]>=which:found.append([k,*a])
 return sorted(found,key=lambda z:-z[3])
def report(limit=14.5):
 found=collate(limit)
 from collections import Counter
 print('已检查',len(list(LOCAL.glob('*.json'))),'需复看',len(found),'涉及',len(set(e[0] for e in found)),Counter(e[0] for e in found).most_common(25))
 print([(k,round(i/60.,3),sc,j) for k,i,p,sc,x,y,j in found[:23]])
 storejson(LOG/'成片接触点.json',found)
def focus(keys):
 for k in keys:
  if not complete(k):continue
  audit(k)
if __name__=='__main__':
 reduced()
 args=sys.argv[1:]
 if not args:focus(sorted(SHOW))
 elif args[0]=='report':pass
 elif args[0]=='priority':focus([452,700,710,722,100,102,10,101,500,402,511,372,171,200,691,141])
 else:focus(list(map(int,args)))
 report()
