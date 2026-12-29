from stage import *
from collections import deque
from concurrent.futures import ThreadPoolExecutor
import traceback,gc,datetime
def log(*items):
 print(datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),*items,flush=True)
def conform(d):
 if not d['dest'].exists() or not d['jacket'].exists():return False
 try:
  with av.open(str(d['dest'])) as m:
   v=m.streams.video[0];a=m.streams.audio[0]
   ok=v.cctx.width==1080 and v.cctx.height==1920 and v.frames==60*d['length'] and v.average_rate==60 and abs(float(a.duration*a.time_base)-d['length'])<.044
  with Image.open(d['jacket']) as qp:
   assert qp.size==(1080,1920);qp.verify()
  return ok
 except Exception:return False
def video(sf,d):
 target=d['dest'];target.parent.mkdir(parents=True,exist_ok=True)
 work=base/'记录'/(str(d['key'])+'-编码中.mp4')
 cover=base/'记录'/(str(d['key'])+'-题签.jpg')
 sf.bind(d)
 sf.draw(-1).save(cover,quality=97,subsampling=0)
 n=d['length']*60
 start=time.perf_counter()
 args=[ff,'-nostdin','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','nv12','-video_size','1080x1920','-framerate','60','-i','-','-i',str(d['mp4']),'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-c:a','copy','-c:v','h264_nvenc','-preset','p3','-rc','vbr','-b:v','14M','-cq','20','-maxrate','29M','-bufsize','38M','-g','120','-bf','3','-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart','-metadata','title='+d['series']+' · '+d['cat']+' · '+d['title'],'-metadata','album=浮生有相','-metadata','artist=浮生有相',str(work)]
 q=subprocess.Popen(args,stdin=subprocess.PIPE,bufsize=0,creationflags=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0))
 backlog=deque()
 try:
  sf.timestamp=0
  dark=[];last=0
  with ThreadPoolExecutor(1) as executor:
   for j in range(n+3):
    if j<n:
     slab=sf.draw(j/60.,2)
     if slab is None:continue
    else:slab=sf.tape[(j-3)%4]
    data=slab.read()
    frameId=j-3
    if 39<frameId<n-49:
     L=data[17119:2062301:4999]
     if max(L)<21:
      dark.append(frameId);last+=1
      if last>=3:raise ValueError(('empty video frame',d['key'],dark[:8]))
     else:last=0
    if len(backlog)>=4:assert backlog.popleft().result()==len(data)
    backlog.append(executor.submit(q.stdin.write,data))
    if j and j%1200==0:log(d['key'],j,n,'%.2fs'%(time.perf_counter()-start))
   while backlog:assert backlog.popleft().result()==3110400
 finally:
  q.stdin.close();q.wait()
 if q.returncode:raise RuntimeError(str(q.returncode))
 assert conform({**d,'dest':work,'jacket':cover}),('bad streams',d['key'])
 os.replace(cover,d['jacket']);os.replace(work,target)
 report=dict(checked=n-89,nearblack=dark,key=d['key'],shot=d['title'],frames=n,seconds=d['length'],mb=round(target.stat().st_size/1e6,2),fps=round(n/(time.perf_counter()-start),1))
 (base/'记录'/(str(d['key'])+'-出片.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf-8')
 log('OK',report)
def ids(arg):
 keep=[]
 for e in arg.split(','):
  if '-' in e:
   a,b=map(int,e.split('-'));keep.extend([k for k in sorted(SHOW) if a<=k<=b])
  else:keep.append(int(e))
 return keep
def batch(keys):
 if os.name=='nt':
  import ctypes
  f=ctypes.windll.kernel32
  f.SetPriorityClass(f.GetCurrentProcess(),0x4000)
 sf=Frame(1080);failed=[]
 for key in keys:
  d=SHOW[key]
  if conform(d) and key not in set(map(int,sys.argv[2:])):log('Exists',key);continue
  if key==310:raise ValueError('独立合成的《光》需先导入')
  free=shutil.disk_usage(folder).free/(1024**3)
  if free<6:raise RuntimeError('空间不足，请移出已渲染成片')
  log('begin',key,d['title'],'free GB',round(free,1))
  try:
   video(sf,d)
   if d['who']==2 or len(keys)<3:
    from shelf import make_page
    try:make_page()
    except OSError as exc:log('shelf',str(exc))
  except Exception as exc:
   failed.append(key);log('ERROR',key,repr(exc)[:280]);traceback.print_exc()
   if len(failed)>=3:break
  if key<60:
   sf.ns=None;sf.visit=None
   sys.modules.pop('studio',None)
   gc.collect()
 if failed:raise RuntimeError(('failed',failed))
 from shelf import make_page
 log('Batch complete',len(keys),'total on shelf',make_page())
if __name__=='__main__':batch(ids(sys.argv[1]))
