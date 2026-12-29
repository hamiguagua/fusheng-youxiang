"""取每一集跳转段的起、承、落三格，核对按钮与实际回看的内容。"""
from take import *
from look import tile
from concurrent.futures import ThreadPoolExecutor
P=PROOF/'回看片段';P.mkdir(exist_ok=True)
M={int(k):v for k,v in json.loads((WORK/'动作时间点.json').read_text('utf8')).items()}
def cut(k):
 a,label,b=M[k]
 source=movie(k)
 sign=[source.stat().st_mtime_ns,a,b]
 cache=P/f'{k}.json';img=P/f'{k}.jpg'
 if cache.is_file() and img.is_file() and json.loads(cache.read_text('utf8'))==sign:return img
 samples=np.asarray([round((a+(b-a)*v)*60) for v in (.036,.498,.953)])
 out=Image.new('RGB',(337,200),'#191313')
 cmd=[ff,'-nostdin','-hide_banner','-loglevel','error','-xerror','-c:v','h264_cuvid','-resize','216x384','-ss',str(samples[0]/60-.001),'-i',str(source),'-an','-sn','-frames:v',str(int(samples[-1]-samples[0])+1),'-vf','format=nv12,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','pipe:1']
 p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,creationflags=FLAG)
 if p.returncode==0 and len(p.stdout)==(int(samples[-1]-samples[0])+1)*216*384*3:
  arr=np.frombuffer(p.stdout,np.uint8).reshape(-1,384,216,3)
  for j,i in enumerate(samples-samples[0]):out.paste(Image.fromarray(arr[i]).resize((111,200),Image.Resampling.LANCZOS),(113*j,0))
 else:
  with av.open(str(source)) as c:
   v=c.streams.video[0];v.cctx.thread_count=4;v.cctx.thread_type='FRAME';c.seek(int(samples[0]/60/v.time_base),stream=v);idx=0
   for f in c.decode(v):
    if round(f.time*60)<samples[idx]:continue
    out.paste(f.to_image().resize((111,200),Image.Resampling.LANCZOS),(113*idx,0));idx+=1
    if idx==3:break
   assert idx==3
 out.save(img,quality=97,subsampling=0)
 storejson(cache,sign)
 return img
def main():
 reduced()
 with ThreadPoolExecutor(max_workers=2) as pool:
  for season in range(1,9):
   keys=sorted(k for k,v in SHOW.items() if v['season']==season)
   images=list(pool.map(cut,keys))
   for section in (0,1):
    start=section*15;end=start+15
    labels=[f'{k}　{SHOW[k]["title"]}　{M[k][0]:.1f}s　{M[k][1]}' for k in keys[start:end]]
    tile([Image.open(p)for p in images[start:end]],labels,337,3,'回看片段第%d季%d.jpg'%(season,section),200/337)
   print('片段核对',season,len(keys),flush=True)
if __name__=='__main__':main()
