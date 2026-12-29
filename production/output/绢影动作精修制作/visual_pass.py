"""在解码后的发布文件中查看重要动作，记录与原片镜头、身份和动作的差别。"""
from project import *
from take import complete
from look import grab,tile
from report import track,extract
from collections import Counter
REELS=PROOF/'发布实帧';REELS.mkdir(exist_ok=True)
# 优先检查实际的跨镜动作、动作幅度较大处、叙事中的交接点以及特殊道具。
selected={10:35.35,11:33.03,12:42.9,20:33.1,21:17.6,22:22.35,30:27.08,31:19.,32:46.13,40:12.,41:11.27,42:18.93,50:8.42,51:22.,52:23.,71:46.2,80:13.37,101:49.04,110:31.3,160:28.,171:38.,182:34.,200:25.23,251:31.7,310:23.35,321:34.2,331:33.2,350:47.,351:29.,352:25.7,402:33.79,421:29.8,470:40.2,482:35.4,491:39.7,571:21.4,670:23.1,700:24.51,710:23.6,721:27.03,722:16.08}
selected.update({21:14.66,31:5.6,40:5.53,352:48.06,452:29.78,650:31.1,672:33.48})
def find_time(k):
 if k in selected:return selected[k]
 best=None
 for j,tag,u in extract(k,track(k)):
  if not tag.startswith('h') or len(u)<13:continue
  yaw=u[:,5]*.924+u[:,8]*.026;vel=np.abs(np.gradient(yaw));amplitude=np.ptp(yaw)
  valid=np.logical_and.reduce([u[:,1]>71,u[:,1]<476,u[:,2]>163,u[:,2]<700,u[:,10]>.6])
  valid[:4]=False;valid[-4:]=False
  if not valid.any():continue
  q=np.where(valid,(.03+vel+.047*abs(yaw)+.05*min(.85,amplitude))*(.51+np.minimum(2.4,u[:,3])),0.)
  i=np.argmax(q)
  if best is None or q[i]>best[0]:best=(q[i],u[i,0]/15)
 return round(float(best[1]),4) if best is not None else 18.3
def record(k):
 dest=REELS/f'{k}.jpg';log=REELS/f'{k}.json';target=movie(k)
 if dest.exists() and log.exists():
  meta=json.loads(log.read_text('utf8'))
  if meta['stamp']==target.stat().st_mtime_ns and (k not in selected or meta['t']==selected[k]):return meta
 t=find_time(k)
 orig=grab(SHOW[k]['dest'],t).resize((256,456),Image.Resampling.LANCZOS)
 im=grab(target,t).resize((256,456),Image.Resampling.LANCZOS)
 im.save(dest,quality=96,subsampling=0)
 x=np.array(orig.convert('L'),float);y=np.array(im.convert('L'),float)
 delta=abs(x-y)
 ratio=(np.mean(y)+1e-5)/(np.mean(x)+1e-5);deltax=np.mean(delta)
 mp=dict(key=k,name=SHOW[k]['title'],frame=round(60*t),t=t,stamp=target.stat().st_mtime_ns,change=round(float(deltax),2),exposure=round(float(ratio),3),correlation=round(float(np.corrcoef(x.ravel(),y.ravel())[0,1]),3))
 storejson(log,mp)
 return mp
def display(meta):
 for s in range(1,9):
  seq=sorted([m for m in meta if SHOW[m['key']]['season']==s],key=lambda m:m['key'])
  if not seq:continue
  tile([Image.open(REELS/(str(m['key'])+'.jpg')) for m in seq],[str(m['key'])+' '+m['name'][:7] for m in seq],129,9,f'季{s}复核.jpg')
 risk=sorted(meta,key=lambda m:m['correlation'])[:10]
 print('相差较大的场次',[(r['key'],r['t'],r['correlation'])for r in risk])
 if risk and 'pair' in sys.argv:
  photos=[];names=[]
  for m in risk:
   k=m['key']
   photos.extend([grab(SHOW[k]['dest'],m['t']),Image.open(REELS/f'{k}.jpg')])
   names.extend([str(k)+' 原版',m['name']])
  tile(photos,names,143,6,'重拍处对照.jpg')
if __name__=='__main__':
 reduced();docs=[]
 for k in sorted(SHOW):
  if complete(k):docs.append(record(k))
 display(docs)
 print('实帧',len(docs))
 storejson(LOG/'画面抽查.json',docs)
