from engine import *
from look import tile
from links import MATCH
from take import complete
def heat(a,b):
 z=np.abs(a.astype('int16')-b.astype('int16')).mean(2);blocks=z.reshape(32,18,18,18).mean((1,3))
 return z.mean(),blocks.max(),np.mean(z>28)
def record(f,k):
 f.bind(SHOW[k]);clips=[]
 for j in sorted(MATCH[k]):
  t=f.cuts[j];seq=[f.draw(t+a) for a in (-.019,-.0011,.0011,.019)]
  num=np.array(seq,dtype=np.uint8)
  d=[heat(a,b) for a,b in zip(num,num[1:])]
  major=float(d[1][1])-max(d[0][1],d[2][1]);major=round(major,3)
  clips.append([k,j,round(t,4),major,round(float(d[1][1]),3),round(float(d[1][0]),3),round(float(d[1][2]),5)])
  if major>8 or d[1][1]>27:
   seq[1].save(PROOF/'局部'/f'{k}-{j}-前.jpg',quality=94)
   seq[2].save(PROOF/'局部'/f'{k}-{j}-后.jpg',quality=94)
 return clips
def gallery(clip):
 found=[g for g in clip if g[3]>8 or g[4]>27];found.sort(key=lambda z:-z[3])
 for i in range(0,len(found),12):
  imgs=[];labels=[]
  for k,j,t,major,peak,d,r in found[i:i+12]:
   imgs.extend([Image.open(PROOF/'局部'/f'{k}-{j}-{who}.jpg') for who in ('前','后')])
   labels.extend([f'{k}-{j} {t:.2f}',SHOW[k]['title']])
  tile(imgs,labels,127,8,'局部%d.jpg'%(i//12))
 print('检点',len(clip),'留意',len(found),[g[:4]for g in found][:18])
if __name__=='__main__':
 reduced()
 (PROOF/'局部').mkdir(exist_ok=True)
 f=Feature(324);q=[]
 for k in sorted(MATCH.keys()):
  q.extend(record(f,k))
  print(k,len(q),flush=True)
 storejson(LOG/'动作局部差异.json',q)
 gallery(q)
