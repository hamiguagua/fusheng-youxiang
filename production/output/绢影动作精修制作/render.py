from engine import *
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import traceback,hashlib,time,datetime,gc
def log(*items):print(datetime.datetime.now().isoformat(timespec="seconds"),*items,flush=True)
FLAG=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0)
def encodeArgs(dst):
 return [ff,'-nostdin','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','nv12','-video_size','1080x1920','-framerate','60','-i','pipe:0','-an','-c:v','h264_nvenc','-preset','p3','-rc','vbr','-b:v','14M','-cq','20','-maxrate','29M','-bufsize','38M','-g','120','-bf','3','-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',str(dst)]
def roll(sf,seq,dst,job='sample'):
 n=len(seq);wall=time.monotonic();ct=0;q=subprocess.Popen(encodeArgs(dst),stdin=subprocess.PIPE,bufsize=0,creationflags=FLAG)
 sf.timestamp=0;backlog=deque();dark=[];tile=1080*1920*3//2
 try:
  with ThreadPoolExecutor(1) as pool:
   for j in range(n+3):
    slab=sf.draw(seq[j]/60.,2) if j<n else sf.tape[(j-3)%4]
    if slab is None:continue
    data=slab.read();fid=seq[j-3]
    if len(data)!=tile:raise IOError('short GPU read')
    if 39<fid<sf.len*60-50 and max(data[17119:2062301:4999])<21:dark.append(fid)
    if len(dark)>2:raise ValueError(('blank',sf.i,dark[:8]))
    if len(backlog)>=4:assert backlog.popleft().result()==tile
    backlog.append(pool.submit(q.stdin.write,data));ct+=1
    if ct%600==0:
     storejson(LOG/f'进度-{job}.json',dict(pid=os.getpid(),key=sf.i,title=sf.info['title'],written=ct,total=n,fps=round(ct/(time.monotonic()-wall),2)))
   while backlog:assert backlog.popleft().result()==tile
 finally:
  q.stdin.close();q.wait()
 assert q.returncode==0 and not dark and ct==n,(q.returncode,n,ct,dark)
 return round(n/(time.monotonic()-wall),1)
def sample():
 sf=Feature(1080)
 for k,l,h in [(101,47,52),(571,21,26),(80,11,18),(710,16,22),(470,36,41)]:
  t0=time.monotonic()
  sf.bind(SHOW[k]);file=PROOF/f'试映{k}.mp4'
  fps=roll(sf,range(l*60,h*60),file)
  with av.open(str(srcmovie(k))) as orig,av.open(str(file)) as fresh:
   v=orig.streams.video[0];vv=fresh.streams.video[0]
   audio=orig.streams.audio[0]
   log(k,SHOW[k]['title'],fps,'fps',round(time.monotonic()-t0,1),'s',v.time_base,vv.time_base,'same H264',v.cctx.extradata==vv.cctx.extradata,'aac',audio.frames,audio.time_base,'bytes',file.stat().st_size)
   if v.cctx.extradata!=vv.cctx.extradata:log(v.cctx.extradata.hex(),vv.cctx.extradata.hex())
if __name__=='__main__' and sys.argv[1]=='sample':reduced();sample()
