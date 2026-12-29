from exports import *
from fractions import Fraction
def verify(file,length,width):
 print(file.name,flush=True)
 total=0;steps=[];blacks=[];freeze=[];video_times=[];audio=[];last=None
 with av.open(str(file)) as movie:
  v=movie.streams.video[0];a=movie.streams.audio[0]
  assert v.frames==length*60 and v.cctx.width==width and v.cctx.height==width*16//9
  assert v.average_rate==60 and v.duration*v.time_base==length
  assert a.cctx.rate==48000
  v.cctx.thread_type='AUTO';v.cctx.thread_count=6
  for pk in movie.demux():
   for f in pk.decode():
    if isinstance(f,av.AudioFrame):
     audio.append(f.to_ndarray())
     continue
    assert f.pts*f.time_base==Fraction(total,60)
    t=f.time
    small=f.reformat(width=108,height=192,format='gray').to_ndarray().astype(np.int16)
    if small.max()<6:blacks.append(total)
    if last is not None:
     err=abs(small-last)
     if not err.max():freeze.append(total)
     if (file==FINAL and (1260<total<1560 and total!=1418)) or (file==REEL and 60<total<360 and total!=218) or (file==DIFF and total!=158):
      steps.append([total,round(float(err.mean()),4)])
    last=small
    total+=1
  audio=np.concatenate(audio,axis=1)
  N=audio.shape[-1]
  peak=float(np.abs(audio).max())
  info=dict(frames=total,seconds=length,fps=60,width=width,height=width*16//9,audioSamples=N,soundPeak=round(peak,5),black=blacks,identical=freeze,topMovements=sorted(steps,key=lambda k:k[1],reverse=True)[:5])
  assert total==length*60
  assert peak<=1.0 and abs(length*48000-N)<=1024
  assert all(k>54*60 for k in blacks+freeze)
  (D/(file.stem+'.核对.json')).write_text(json.dumps(info,ensure_ascii=False,indent=2),'utf8')
  print(info,flush=True)
if __name__=='__main__':
 for k,(file,length,width) in zip(['final','diff','reel','mobile'],[(FINAL,55,1080),(DIFF,5,1080),(REEL,7,1080),(MOBILE,55,720)]):
  if len(sys.argv)==1 or k in sys.argv:verify(file,length,width)
