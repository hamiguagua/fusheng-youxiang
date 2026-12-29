from project import *
import hashlib,struct
from fractions import Fraction
def soundtrack(path):
 h=hashlib.sha256()
 with av.open(str(path)) as src:
  a=src.streams.audio[0];count=0
  for p in src.demux(a):
   if p.pts is None:continue
   h.update(struct.pack('<qqqI',p.pts,p.dts,p.duration,p.size));h.update(bytes(p));count+=1
  return h.hexdigest(),count,str(a.time_base)
def checkm(path,number,other=None,aud=None,gops=None):
 # 逐包检查成片视频时间戳和已保留的声音。额外核对片长和颜色标记。
 with av.open(str(path)) as q:
  v=q.streams.video[0];a=q.streams.audio[0]
  assert len(q.streams.video)==len(q.streams.audio)==1
  assert (v.cctx.width,v.cctx.height,v.average_rate,v.frames)==(1080,1920,Fraction(60),number)
  assert abs(float(a.duration*a.time_base)-number/60)<.045
  tags=[];dec=[];keys=[];sound=hashlib.sha256();n=0;outside=hashlib.sha256()
  assert v.cctx.name=='h264' and a.cctx.name=='aac'
  assert v.cctx.format.name=='yuv420p'
  for p in q.demux():
   if p.pts is None:continue
   if p.stream.index==v.index:
    if p.is_keyframe:keys.append(len(tags))
    if gops is not None and len(tags)//120 not in gops:outside.update(bytes(p))
    tags.append(p.pts);dec.append(p.dts)
   elif p.stream.index==a.index:
    sound.update(struct.pack('<qqqI',p.pts,p.dts,p.duration,p.size));sound.update(bytes(p));n+=1
  step=Fraction(1,60)/v.time_base
  assert len(tags)==number and sorted(tags)==[j*step for j in range(number)],('PTS',len(tags),number)
  assert len(np.unique(np.diff(dec)))==1 and dec[1]-dec[0]==step,('DTS',dec[:4])
  assert n>number*.44
  if gops is not None:assert keys==list(range(0,number,120))
  ref=aud if aud else soundtrack(other)
  assert (sound.hexdigest(),n,str(a.time_base))==ref,('soundtrack',path,sound.hexdigest(),n,a.time_base,ref)
  return dict(frames=number,fps=60,width=v.cctx.width,height=v.cctx.height,pts=True,video=v.cctx.name,pix_fmt=v.cctx.format.name,colour=int(v.cctx.colorspace),audio_packets=n,audio=sound.hexdigest(),audio_exact=True,unmodified_digest=outside.hexdigest())
def decode(path,n,teaser=False,localpass=None):
 args=[ff,'-nostdin','-hide_banner','-v','error','-xerror','-c:v','h264_cuvid','-resize','108x192','-i',str(path),'-an','-sn','-vf','format=gray','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','pipe:1']
 p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,creationflags=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0))
 if p.returncode or len(p.stdout)!=n*108*192:
  args=[ff,'-nostdin','-hide_banner','-v','error','-xerror','-threads','6','-i',str(path),'-an','-sn','-vf','scale=108:192:flags=fast_bilinear,format=gray','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','pipe:1']
  p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,creationflags=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0))
 im=np.frombuffer(p.stdout,dtype=np.uint8).reshape(-1,192,108)
 assert len(im)==n,(path,len(im),n)
 mx=im.max(axis=(1,2));idx=np.arange(n);window=(idx>39)&(idx<n-50)
 if teaser:window &= ~(((idx>=2579)&(idx<2662))|((idx>=3220)&(idx<3269)))
 black=np.flatnonzero((mx<5)&window)
 assert len(black)==0,('black',black[:9].tolist(),path)
 tn=im[:,::2,::2].astype(np.int16)
 diff=np.abs(np.diff(tn,axis=0)).mean(axis=(1,2))
 repeated=np.flatnonzero((diff==0)&window[1:])
 high=np.flatnonzero(diff>np.maximum(5.,.52+np.minimum(np.roll(diff,1),np.roll(diff,-1))*5.7))
 flash=[]
 for i in high:
  if 0<i<n-2 and diff[i+1]>4 and np.abs(tn[i]-tn[i+2]).mean()<.31*diff[i]:flash.append(int(i+1))
 hits=sorted(((int(i+1),round(float(diff[i]),2)) for i in high if diff[i]>5.),key=lambda z:-z[1])[:52]
 local={}
 if localpass is not None:
  from passage import find
  k,cuts=localpass
  a,b=find(k,im,dict(cuts=cuts))
  local=dict(local_events=a,local_seams=b)
 return dict(**local,decoded=len(im),dark=len(black),repeat_count=len(repeated),repeats=list(map(int,repeated[:12])),single_frame_changes=flash,peak_changes=hits,avg_change=round(float(np.mean(diff)),4))
