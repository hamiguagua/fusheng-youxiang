from render import *
from verify import checkm,decode,soundtrack
import struct
VERSION='表演-1.1'
def remux(source,fresh,final,choose,nframes):
 with av.open(str(source)) as orig,av.open(str(fresh)) as rep,av.open(str(final),'w',options={'movflags':'+faststart'}) as dst:
  vi=orig.streams.video[0];au=orig.streams.audio[0];rv=rep.streams.video[0]
  assert vi.time_base==rv.time_base==Fraction(1,15360)
  assert vi.cctx.extradata==rv.cctx.extradata
  ov=dst.add_stream_from_template(vi);oa=dst.add_stream_from_template(au)
  dst.metadata.update(orig.metadata)
  dst.metadata['album']='浮生有相 · 动作精修全八季'
  queued=(p for p in rep.demux(rv) if p.pts is not None)
  acount=written=changed=0;outside=hashlib.sha256();audio=hashlib.sha256()
  for p in orig.demux():
   if p.pts is None:continue
   if p.stream.index==vi.index:
    assert p.is_keyframe==(written%120==0),(source,written,p.pts)
    if written//120 in choose:
     freshPacket=next(queued);assert freshPacket.is_keyframe==p.is_keyframe
     off=(written-changed)*256;freshPacket.pts+=off;freshPacket.dts+=off
     assert freshPacket.dts==p.dts and written//120*120<=freshPacket.pts//256<min((written//120+1)*120,nframes),(written,freshPacket.dts,p.dts)
     p=freshPacket;changed+=1
    else:outside.update(bytes(p))
    written+=1;p.stream=ov
   elif p.stream.index==au.index:
    audio.update(struct.pack('<qqqI',p.pts,p.dts,p.duration,p.size));audio.update(bytes(p));acount+=1;p.stream=oa
   else:continue
   dst.mux(p)
  assert written==nframes and changed==len(choose)*120 and next(queued,None)==None
  return (audio.hexdigest(),acount,str(au.time_base)),outside.hexdigest()
def plan(k,sf):
 n=60*sf.len
 if k<60:return list(range(n//120)),['独立分镜']
 shots=set(sf.plan.shots)
 if k in (710,670):shots.update(range(1,10))
 if k==402:shots.update(range(3,10))
 if k==410:shots.update(range(2,8))
 if k==582:shots.update((1,2,3))
 if k==651:shots.update((1,4,6))
 if k==722:shots.update(range(4,10))
 if k==111:shots.update((2,4,6,7,9))
 if k==700:shots.update(range(1,10))
 if k in (82,90,91,92,100,102,182,291,330,370,391,400,411,461,511,220,280,520,202,250,251,252,261,271,452,341,372,451,491,390,600,650,672,720):shots.update(range(1,10))
 if k==470 or k==482:shots.update(range(1,10))
 if k in (321,352,350,342,460,471):shots.update(range(1,10))
 shots.discard(10)
 choices=set()
 for j in shots:
  a,b=sf.cuts[j:j+2]
  choices.update(range(int(math.floor(a/2)),int(math.ceil(b/2))))
 choices={z for z in choices if 0<=z<n//120}
 assert choices,(k,shots)
 return sorted(choices),sorted(shots)
def preserveSound(k,src,final,sig):
 # 部分原片的尾包有剪短时长标记。用原版封装器重写时间表，保持每个 AAC 包和持续时间一致。
 if soundtrack(final)==sig:return
 repaired=TEMP/f'{k}-原声复封.mp4'
 args=[ff,'-v','error','-nostdin','-y','-i',str(final),'-i',str(src),'-map','0:v:0','-map','1:a:0','-c','copy','-map_metadata','0','-movflags','+faststart',str(repaired)]
 subprocess.run(args,check=True,creationflags=FLAG)
 if soundtrack(repaired)!=sig:raise RuntimeError(('original sound required',k,soundtrack(repaired),sig))
 os.replace(repaired,final)
def complete(k):
 rec=LOG/f'{k}-成片.json'
 if not rec.exists() or not movie(k).is_file():return False
 try:
  meta=json.loads(rec.read_text('utf8'))
  return meta['stamp']==movie(k).stat().st_mtime_ns and meta['src_stamp']==srcmovie(k).stat().st_mtime_ns and meta['decoded']==SHOW[k]['length']*60 and meta['version']==VERSION
 except Exception:return False
def produce(sf,k,job,force=False):
 import msvcrt
 # 并行批次可从两个方向独立验收，同一集同一时刻只能有一个编码任务。
 with (LOG/f'{k}.lock').open('a+b') as h:
  if h.tell()==0:h.write(b'c');h.flush()
  h.seek(0)
  try:msvcrt.locking(h.fileno(),msvcrt.LK_NBLCK,1)
  except OSError:
   log('另一批次正在制作',k)
   return
  try:return produce_one(sf,k,job,force)
  finally:
   h.seek(0)
   msvcrt.locking(h.fileno(),msvcrt.LK_UNLCK,1)
def produce_one(sf,k,job,force=False):
 if not force and complete(k):return
 src=srcmovie(k);old=SHOW[k]['dest'];target=movie(k);d=SHOW[k];n=d['length']*60
 target.parent.mkdir(exist_ok=True,parents=True)
 if not cover(k).is_file():shutil.copyfile(d['jacket'],cover(k))
 if shutil.disk_usage(WORK).free<3900*1024**2:raise OSError('disk space')
 fresh=TEMP/f'{k}-动作.mp4';final=TEMP/f'{k}-成片.mp4'
 st=src.stat().st_mtime_ns;t0=time.monotonic();label=d['title']
 log('开始',k,label)
 if k==310:
  shutil.copyfile(src,final)
  assert hashlib.sha256(src.read_bytes()).digest()==hashlib.sha256(final.read_bytes()).digest()
  rec=checkm(final,n,other=old)
  stats=dict(revised=300,acting=['21至26秒'],kept=n-300,render_fps=0,from_verified_version=True,cuts=[])
 else:
  sf.bind(d)
  actions,shotlist=plan(k,sf)
  seq=[j for q in actions for j in range(q*120,(q+1)*120)]
  speed=roll(sf,seq,fresh,job)
  # 同一镜头始终使用同一套动画，在原有 IDR 处接回无需重拍的内容。
  sig,retained=remux(src,fresh,final,set(actions),n)
  preserveSound(k,src,final,sig)
  rec=checkm(final,n,aud=sig,gops=set(actions));assert rec['unmodified_digest']==retained
  stats=dict(revised=len(seq),acting=shotlist,gops=actions,kept=n-len(seq),render_fps=speed,cuts=sf.cuts)
  if fresh.is_file() and fresh.parent==TEMP and fresh.name==f'{k}-动作.mp4':fresh.unlink()
 perf=decode(final,n,localpass=(k,stats['cuts']))
 assert src.stat().st_mtime_ns==st
 os.replace(final,target)
 elapsed=round(time.monotonic()-t0,2)
 info=dict(key=k,name=label,version=VERSION,src_stamp=st,stamp=target.stat().st_mtime_ns,size=target.stat().st_size,elapsed=elapsed,**stats,**rec,**perf)
 storejson(LOG/f'{k}-成片.json',info)
 if 'local_events' in info:
  ld=LOG/'局部实片';ld.mkdir(exist_ok=True)
  snapshot=dict(key=k,title=label,stamp=info['stamp'],frames=n,events=info['local_events'],seams=info['local_seams'])
  where=ld/f'{k}.json';tmp=ld/f'{k}.pass'
  tmp.write_text(json.dumps(snapshot,ensure_ascii=False,indent=1),encoding='utf8');os.replace(tmp,where)
 log('完成',job,k,label,'重绘',stats['revised'],'总帧',n,elapsed,'秒',stats['render_fps'],'fps','重复',perf['repeat_count'],'闪烁',perf['single_frame_changes'][:8])
 gc.collect()
def main():
 import argparse
 from passage import find as continuity_score
 a=argparse.ArgumentParser()
 a.add_argument('job')
 a.add_argument('ids',nargs='*',type=int)
 a.add_argument('--force',action='store_true')
 a.add_argument('--group',type=int,nargs=2)
 a.add_argument('--min',type=int,default=10)
 a.add_argument('--skip',type=str,default='')
 args=a.parse_args();reduced();f=Feature(1080);problems=[]
 ids=args.ids or sorted(SHOW);skip=set(map(int,args.skip.split(','))) if args.skip else set()
 if args.group:ids=[k for k in ids if (k//10*3+k%10)%args.group[1]==args.group[0]]
 start=time.monotonic();new=0
 for k in ids:
  if k in skip or k<args.min:continue
  if not args.force and complete(k):continue
  try:produce(f,k,args.job,args.force);new+=1
  except Exception as ex:
   log('失败',k,repr(ex));traceback.print_exc();problems.append(k)
   if len(problems)>2 or 'disk space' in str(ex):break
   if f.c.getSaveCount()!=1:break
 log('结束',args.job,'新片',new,'耗时',round(time.monotonic()-start,1),'失败',problems)
 if problems:raise RuntimeError(problems)
if __name__=='__main__':main()
