from take import *
from links import MATCH
from types import SimpleNamespace
def gaplist():
 result={}
 for k in sorted(SHOW):
  if k<60 or k==310:continue
  d=SHOW[k];p=Performance(k)
  loc=SimpleNamespace(plan=p,cuts=p.cuts,len=d['length'])
  q,_=plan(k,loc)
  ts=[i*2 for i in range(1,d['length']//2) if (i in q)!=(i-1 in q)]
  if ts:result[k]=ts
 return result
def build(batch):
 out=[]
 folder=PROOF/'重绘边界';folder.mkdir(exist_ok=True)
 print('准备',len(batch),sys.argv,flush=True)
 if sys.argv[1]!='compare':
  typ=Basis if sys.argv[1]=='basis' else Feature
  f=typ(216)
  for k,ts in batch.items():
   dest=folder/f'{typ.__name__}-{k}.npy'
   sigfile=dest.with_suffix('.json')
   if dest.is_file() and sigfile.exists() and json.loads(sigfile.read_text('utf8'))==ts and '--force' not in sys.argv:continue
   print('取样',k,len(ts),flush=True)
   f.bind(SHOW[k])
   arr=[np.array(f.draw(t),dtype=np.uint8) for t in ts]
   np.save(dest,np.array(arr));storejson(sigfile,ts)
  return
 for typ in [Basis,Feature]:
  q={}
  for k,ts in batch.items():
   path=folder/f'{typ.__name__}-{k}.npy'
   arr=np.load(path,mmap_mode='r')
   assert len(ts)==len(arr)
   for idx,t in enumerate(ts):q[k,t]=arr[idx]
  out.append(q)
 print('边界',len(out[0]),'涉及分集',len(batch),flush=True)
 risk=[];pictures=[];notes=[]
 for (k,t),before in out[0].items():
  after=out[1][k,t]
  diff=np.abs(after.astype('int16')-before.astype('int16')).mean(axis=2)
  mx=diff.reshape(32,12,18,12).mean(axis=(1,3)).max()
  if mx>3.0 or diff.mean()>.3:
   risk.append([k,t,round(float(mx),2),round(float(diff.mean()),3)])
   pictures.extend([Image.fromarray(before),Image.fromarray(after)])
   notes.extend([f'{k} {t}秒',SHOW[k]['title']])
 if pictures:
  from sys import path
  path.insert(0,str(WORK))
  from look import tile
  tile(pictures,notes,127,8,'编码衔接.jpg')
 print(risk[:30],len(risk))
 storejson(LOG/'编码边界.json',dict(candidates=batch,alerts=risk))
if __name__=='__main__':
 reduced();build(gaplist())
