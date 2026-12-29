"""对实际解码帧量取局部运动。归一化互相关跟踪使用固定搜索窗口，只用于校验。"""
from project import *
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter
from scipy.signal import savgol_filter
import statistics
def center_motion(prev,curr,x,y,r=34,h=13):
 a,b=round(x),round(y)
 old=prev[b-r:b+r+1,a-r:a+r+1].astype(np.float32)
 new=curr[b-r-h:b+r+h+1,a-r-h:a+r+h+1].astype(np.float32)
 old=gaussian_filter(old,1.21);new=gaussian_filter(new,1.21);side=r*2+1
 def local_sum(src):
  out=np.pad(np.cumsum(np.cumsum(src,axis=0,dtype=float),axis=1),((1,0),(1,0)))
  return out[side:,side:]+out[:-side,:-side]-out[side:,:-side]-out[:-side,side:]
 old-=old.mean()
 corr=fftconvolve(new,old[::-1,::-1],mode='valid')
 denom=np.sqrt(np.maximum(1.,(local_sum(new**2)-local_sum(new)**2/old.size)*(old**2).sum()))
 score=corr/denom
 yy,xx=np.unravel_index(np.argmax(score),score.shape)
 def sub(a,m,b):return .5*(b-a)/max(2*m-b-a,1.e-8)
 if not(0<xx<h*2 and 0<yy<h*2):raise ValueError(('out of range',x,y,xx,yy))
 dx=xx-h+sub(score[yy,xx-1],score[yy,xx],score[yy,xx+1])
 dy=yy-h+sub(score[yy-1,xx],score[yy,xx],score[yy+1,xx])
 return x+dx,y+dy,float(score[yy,xx])
def audit(path,start,n,points,save):
 tracks=[[(*q,1.)] for q in points];prev=None
 with av.open(str(path)) as m:
  v=m.streams.video[0];v.cctx.thread_type='FRAME';v.cctx.thread_count=4
  m.seek(int(start/60/v.time_base),stream=v)
  for picture in m.decode(v):
   fid=round(picture.time*60)
   if fid<start:continue
   if fid>=start+n:break
   cur=np.frombuffer(picture.planes[0],dtype=np.uint8).reshape(-1,picture.planes[0].line_size)[:1920,:1080].copy()
   if prev is not None:
    for trajectory in tracks:
     x,y,_=trajectory[-1];trajectory.append(center_motion(prev,cur,x,y))
   prev=cur
 assert all(len(q)==n for q in tracks)
 out=[]
 for t in tracks:
  u=np.array(t);v=np.diff(u[:,:2],axis=0);speed=np.linalg.norm(v,axis=1)
  accel=np.linalg.norm(np.diff(v,axis=0),axis=1)
  ripple=np.sqrt(np.mean(np.sum((v-savgol_filter(v,15,2,axis=0))**2,axis=1)))
  data=dict(from_frame=start,frames=n,start=t[0][:2],end=np.round(u[-1,:2],2).tolist(),min_score=round(float(np.min(u[:,2])),4),p90_speed=round(float(np.percentile(speed,90)),4),p95_change=round(float(np.percentile(accel,95)),4),step_rms=round(float(ripple),4))
  out.append(data);print(save,data,flush=True)
 np.save(PROOF/f'{save}.npy',np.array(tracks))
 return out
def main():
 reduced()
 first=2844;n=222
 # 鼻尖上方、眉间、下唇。对两版取同一屏幕区域。
 pt=[(648,1036),(644,918),(634,1092)]
 d0=audit(SHOW[101]['dest'],first,n,pt,'原版跟踪')
 d1=audit(movie(101),first,n,pt,'精修跟踪')
 storejson(LOG/'第一名·连续帧校验.json',dict(before=d0,after=d1))
if __name__=='__main__':main()
