from 骨架校片 import Body
from 先导题字校片 import *
from collections import deque
from concurrent.futures import ThreadPoolExecutor
# 以 60 帧为一秒，入点取自最终成片。左栏为本镜的出点。
edit=[
 (2.05,310,38.39,'开门'),(4,10,6.25,'表针'),(5.57,10,11.72,'平安'),(6.38,10,21.88,'有出息'),
 (7.08,10,23.49,'嫁得好'),(8.10,10,26.88,'门外'),(10.73,10,34.73,'第一声'),(12.40,21,24.09,'名字'),
 (14.35,11,12.88,'报喜'),(16.05,100,26.05,'一只鸟'),(18.25,100,30.97,'擦去'),(20.25,100,40.84,'人'),
 (21.87,41,50.77,'不疼'),(23.45,50,7.06,'不许哭'),(25.60,271,39.34,'长大'),
 (27.22,321,34.68,'举杯'),(28.65,400,44.11,'红绸'),(29.48,410,17.58,'三十年'),
 (30.60,200,25.61,'面具'),(32.00,310,6.78,'月亮'),(33.86,310,8.68,'观众'),(36.44,310,12.65,'光'),
 (38.60,310,17.64,'手心'),(39.92,470,41.8,'掌声'),(43.26,310,47.67,'回头'),
 (43.80,310,51.02,'一息'),(45.85,721,28.98,'阿衡'),(48.19,720,26.99,'阿照'),
 (50.32,521,6.35,'归林'),(54.,722,10.45,'童年'),(60.,0,0,'浮生有相')]
tg=folder/'先导片'
stageOut=base/'记录/先导未验收.mp4'
w,h=1080,1920
wh=w*h
fps=60
def decode(k,first,num):
 src=SHOW[k]['dest']
 with av.open(str(src)) as c:
  s=c.streams.video[0];s.codec_context.thread_type='FRAME';s.codec_context.thread_count=4
  c.seek(int(first/60/s.time_base),stream=s)
  idx=0
  for pic in c.decode(s):
   i=round(pic.pts*pic.time_base*60)
   if i<first:continue
   assert i==first+idx,(k,first,i,idx)
   yield pic.to_ndarray(format='yuv420p').reshape(-1)
   idx+=1
   if idx==num:break
  assert idx==num
def holdFace(f,k,first,num):
 f.bind(SHOW[k])
 opts=json.loads((base/'记录/全身换镜表.json').read_text('utf8'))[str(k)]
 f.ns.update(variableSilk=set(opts['wide']),notes={})
 for j in range(num):
  raw=f.draw((j+first)/60,1);v=np.frombuffer(raw,dtype=np.uint8)
  yield np.concatenate([v[:wh],v[wh::2],v[wh+1::2]])
def mainTitle(num):
 f=titleFrame(1080)
 for j in range(num):
  raw=f.draw((j+.18)/60.,1)
  v=np.frombuffer(raw,dtype=np.uint8)
  yield np.concatenate([v[:wh],v[wh::2],v[wh+1::2]])
def smooth(x):
 v=min(1.,max(0.,x));return v*v*(3.-2*v)
def lower(v,q):
 if q>=.9999:return v
 z=np.arange(256,dtype='f')
 y=np.uint8(np.clip(16+(z-16)*q+.5,0,255));u=np.uint8(np.clip(128+(z-128)*q+.5,0,255))
 return np.concatenate((y[v[:wh]],u[v[wh:]]))
def color(v,t):
 if t<.46:return lower(v,smooth(t/.46))
 if 30.31<t<30.6:return lower(v,1-.63*smooth((t-30.31)/.29))
 if 30.6<=t<31.:return lower(v,.37+.63*smooth((t-30.6)/.4))
 if 43.<t<43.26:return lower(v,1-.97*smooth((t-43.)/.26))
 if 43.26<=t<43.8:return lower(v,.03)
 if 43.8<=t<44.35:return lower(v,.03+.97*smooth((t-43.8)/.55))
 if 53.5<t<54.:return lower(v,1-smooth((t-53.5)/.5))
 return v
def make():
 args=[ff,'-v','error','-nostdin','-y','-f','rawvideo','-pixel_format','yuv420p','-video_size','1080x1920','-framerate','60','-i','pipe:0','-i',str(base/'记录/先导母线.wav'),'-map','0:v','-map','1:a','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-multipass','fullres','-b:v','19M','-maxrate','34M','-bufsize','48M','-cq','17','-g','120','-bf','3','-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-af','volume=1.1dB','-c:a','aac','-b:a','288k','-ar','48000','-metadata','title=浮生有相 · 先导片','-metadata','artist=浮生有相','-metadata','album=浮生有相 · 绢影','-movflags','+faststart',str(stageOut)]
 q=subprocess.Popen(args,stdin=subprocess.PIPE,bufsize=0)
 ix=0;backlog=deque();faces=None
 srcT=[]
 try:
  with ThreadPoolExecutor(1) as ops:
   for end,k,begin,tag in edit:
    count=round(60*end)-ix
    srcT.append([round(ix/60,3),round(end,3),tag,SHOW[k]['title'] if k else '原创片尾',round(begin*60)/60,count])
    if k in [720,721]:
     if faces is None:
      faces=Body(1080)
     pieces=holdFace(faces,k,round(begin*60),count)
    else:pieces=decode(k,round(begin*60),count) if k else mainTitle(count)
    for data in pieces:
     frame=color(data,ix/60)
     if len(backlog)>=4:assert backlog.popleft().result()==wh*3//2
     backlog.append(ops.submit(q.stdin.write,memoryview(frame)))
     ix+=1
    print(ix,tag,flush=True)
   while backlog:assert backlog.popleft().result()==wh*3//2
 finally:
  q.stdin.close();q.wait()
 assert ix==3600 and q.returncode==0,(ix,q.returncode)
 with (base/'记录/先导剪辑表.csv').open('w',encoding='utf-8-sig',newline='') as f:
  wr=csv.writer(f);wr.writerow(['片内起点','片内终点','意象','原集','原集起点','帧数']);wr.writerows(srcT)
 print(stageOut,stageOut.stat().st_size)
if __name__=='__main__':make()
