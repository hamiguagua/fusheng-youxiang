"""按原剪辑决定表重建 60 秒的先导片。片尾直接取自已交付原片，原声逐包保留。"""
from take import *
from shelfplus import SHORT
import ast
trailerOld=Path(os.environ.get('FUSHENG_SCREENINGS', WORK.parents[2]/'screenings'))/'先导片'/'浮生有相·先导片.mp4'
recipe=(SRC/'绢影先导.py').read_text('utf8')
edl=ast.literal_eval(recipe[recipe.index('edit=[')+5:recipe.index('\ntg=')])
wh=1080*1920
exec(recipe[recipe.index('def smooth('):recipe.index('def make(')])
encoder=ast.parse(recipe)
def config():
 func=next(n for n in encoder.body if isinstance(n,ast.FunctionDef) and n.name=='make')
 node=func.body[0].value
 out=[e.value if isinstance(e,ast.Constant) else '' for e in node.elts]
 return out[out.index('-c:v'):out.index('-af')]
def sequence(path,first,total):
 with av.open(str(path)) as m:
  v=m.streams.video[0];v.cctx.thread_type='FRAME';v.cctx.thread_count=4
  m.seek(int(Fraction(first,60)/v.time_base),stream=v);seen=0
  for frame in m.decode(v):
   fid=round(frame.pts*frame.time_base*60)
   if fid<first:continue
   assert fid==first+seen
   yield frame.to_ndarray(format='yuv420p').reshape(-1)
   seen+=1
   if seen>=total:break
  assert seen==total,(path,first,total,seen)
def cleanclose(sf,k,first,total):
 sf.bind(SHOW[k]);sf.ns['notes']={}
 sf.timestamp=0
 for j in range(total+3):
  slab=sf.draw((first+j)/60.,2) if j<total else sf.tape[(j-3)%4]
  if slab is None:continue
  raw=np.frombuffer(slab.read(),dtype=np.uint8)
  yield np.concatenate([raw[:wh],raw[wh::2],raw[wh+1::2]])
def pictures():
 mark=0;cuts=[]
 sf=None
 for end,k,start,tag in edl:
  stop=round(60*end);count=stop-mark;first=round(60*start)
  if k in (720,721):
   if sf is None:sf=Feature(1080)
   gen=cleanclose(sf,k,first,count)
  elif k:gen=sequence(movie(k),first,count)
  else:gen=sequence(trailerOld,mark,count)
  pos=mark
  for p in gen:
   yield color(p,mark/60.) if k else p
   mark+=1
  cuts.append(dict(key=k,name=tag,source_frame=first if k else pos,begin=pos,end=stop))
  assert mark==stop
  log('先导',tag,'至第',mark,'帧')
 storejson(LOG/'先导片分镜.json',cuts)
 assert mark==3600
def build():
 missing=[k for _,k,_,_ in edl if k and not complete(k)]
 if missing:raise ValueError(('待精修',missing))
 reduced()
 work=TEMP/'先导片全画幅.mp4'
 args=[ff,'-nostdin','-hide_banner','-v','error','-y','-f','rawvideo','-pixel_format','yuv420p','-video_size','1080x1920','-framerate','60','-i','pipe:0','-i',str(trailerOld),'-map','0:v:0','-map','1:a:0',*config(),'-c:a','copy','-movflags','+faststart','-metadata','title=浮生有相 · 全八季先导片','-metadata','album=浮生有相 · 动作精修全八季',str(work)]
 q=subprocess.Popen(args,stdin=subprocess.PIPE,bufsize=0,creationflags=FLAG)
 backlog=deque();ct=0
 try:
  with ThreadPoolExecutor(1) as pool:
   for plane in pictures():
    if len(backlog)>=4:assert backlog.popleft().result()==wh*3//2
    backlog.append(pool.submit(q.stdin.write,memoryview(plane)));ct+=1
   while backlog:assert backlog.popleft().result()==wh*3//2
 finally:
  q.stdin.close();q.wait()
 assert ct==3600 and q.returncode==0
 meta=checkm(work,3600,other=trailerOld)
 decoded=decode(work,3600,teaser=True)
 SHORT.parent.mkdir(exist_ok=True,parents=True)
 os.replace(work,SHORT)
 storejson(LOG/'先导片校验.json',dict(path=SHORT,stamp=SHORT.stat().st_mtime_ns,**meta,**decoded))
 print('完成',SHORT,ct,'帧','原声',meta['audio_packets'],flush=True)
if __name__=='__main__':
 if 'status' in sys.argv:
  print('options',config());print('缺',[(k,SHOW[k]['title'])for k in sorted({i[1]for i in edl}-{0})if not complete(k)])
 else:build()
