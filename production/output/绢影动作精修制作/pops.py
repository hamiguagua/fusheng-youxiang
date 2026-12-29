from report import *
from collections import Counter
def run():
 rows=[];episodes=Counter();hands=[];casts=[]
 for k in sorted(SHOW):
  if k==310 or k<60:continue
  t=track(k);rate=t['fps']
  for j,name,u in extract(k,t):
   if name.startswith('s'):
    # position in world, face, arm action or gaze discontinuity away from a shot boundary
    keys=['x','y','size','feeling','face','down','tilt','arm','walk','closed']
    items=u[:,[5,6,7,8,9,10,11,12,14,15]]
    scale=np.array([46.,39.,.15,.175,.193,2.,6.1,.26,.27,.74])
    d=np.abs(np.diff(items,axis=0))/scale
    for i in np.flatnonzero(d.max(axis=1)>1.):
     m=d[i].argmax()
     rows.append([k,j,name,round(float(u[i,0]/rate),3),keys[m],u[i,int([5,6,7,8,9,10,11,12,14,15][m])],u[i+1,int([5,6,7,8,9,10,11,12,14,15][m])]])
     episodes[k]+=1
   elif name.startswith('p') and len(u)>6:
    th=np.radians(u[:,4])
    x=u[:,1]+u[:,3]*(u[:,5]*np.cos(th)-u[:,6]*np.sin(th))
    y=u[:,2]+u[:,3]*(u[:,5]*np.sin(th)+u[:,6]*np.cos(th))
    speed=np.hypot(np.diff(x),np.diff(y));jump=abs(np.diff(np.unwrap(np.radians(u[:,8]+u[:,4]))))*180/np.pi
    for i in np.flatnonzero((speed>65)|(jump>33)):
     if -120<x[i]<660 and -80<y[i]<1100:hands.append([k,j,name,round(float(u[i,0]/rate),3),round(float(speed[i]),2),round(float(jump[i]),2)])
  for i in range(1,len(t['rows'])):
   jl,prev,_=t['rows'][i-1];jr,cur,_=t['rows'][i]
   if jl!=jr:continue
   chain=lambda a:sorted([x[0]for x in a if x[0].startswith('s')])
   if chain(prev)!=chain(cur):casts.append([k,jl,round(i/rate,3),chain(prev),chain(cur)])
 storejson(WORK/'手部和走位.json',dict(actor=rows,hands=hands,casts=casts))
 print('events',len(rows),episodes.most_common(18),'hands',len(hands),Counter(i[0]for i in hands).most_common(20),'casts',len(casts),Counter(i[0] for i in casts).most_common(20))
 print('poses',rows[:9],'hand',hands[:6],'characters',casts[:6])
if __name__=='__main__':run()
