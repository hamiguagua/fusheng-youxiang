from engine import *
from look import tile
from links import MATCH
def review():
 reduced();f=Feature(360);arrays=[];errors=[];meta=[]
 for k in sorted(MATCH,key=lambda k:[571,251,402,710].index(k) if k in [571,251,402,710] else k+5):
  f.bind(SHOW[k])
  for j in sorted(MATCH[k]):
   t=f.cuts[j];seq=[f.draw(t+a) for a in (-.045,-.003,.003,.045)]
   im=np.array(seq,dtype=np.int16)
   d=np.abs(np.diff(im,axis=0))
   diff=d.mean(axis=(1,2,3))
   meta.append([k,j,round(t,4),*[round(float(q),4) for q in diff],float(round(np.mean(d[1]>30),5))])
   if diff[1]>2.5:errors.append((diff[1],k,j,seq[1],seq[2]))
   if k in (571,251,402,710)and len(arrays)<4 and (k!=402 or j==6):arrays.append((k,j,seq))
  print(k,len(meta),'potential transitions',len(errors),flush=True)
 storejson(WORK/'连戏复查.json',meta)
 for i in range(0,len(errors),12):
  imgs=[];labels=[]
  for d,k,j,a,b in sorted(errors,key=lambda r:-r[0])[i:i+12]:
   imgs.extend([a,b]);labels.extend(['%d-%d %.2f'%(k,j,d),SHOW[k]['title']])
  tile(imgs,labels,151,8,'场差%d.jpg'%(i//12))
 imgs=[];labels=[]
 for k,j,seq in arrays:
  for z,im in enumerate(seq):
   imgs.append(im);labels.append(f'{k} {j} {z}')
 tile(imgs,labels,180,4,'连戏.jpg')
 print('all',len(meta),len(errors),'max',sorted(meta,key=lambda r:-r[4])[:3])
if __name__=='__main__':review()
