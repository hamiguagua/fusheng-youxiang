"""目标片段 21.000 ≤ t < 26.000；与原片的两个闭合 GOP 边界对接，不重压区间外画面。"""
from studio import *
from hashlib import sha256
from collections import namedtuple
import json,ctypes
PATCH=D/'转脸画面.mp4'
FINAL=OUT/'光·转脸修订版.mp4'
REPORT=D/'轨道核对.json'
def run(cmd):
 return sp.run([str(FF),'-hide_banner','-v','error','-nostdin','-y']+list(map(str,cmd)),check=True)
def render():
 if os.name=='nt':
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 f=camera(1080)
 temp=D/'转脸画面.临时.mp4'
 cmd=[str(FF),'-hide_banner','-v','error','-nostdin','-y','-f','rawvideo','-pixel_format','nv12','-video_size','1080x1920','-framerate','60','-i','pipe:0','-vf','setsar=1','-c:v','h264_nvenc','-preset','p6','-rc','vbr','-cq','19','-b:v','16M','-maxrate','30M','-bufsize','48M','-profile:v','high','-g','120','-bf','3','-movflags','+faststart','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-metadata','title=光 · 浮生有相 · 纸上身','-metadata','artist=浮生有相',str(temp)]
 q=sp.Popen(cmd,stdin=sp.PIPE,bufsize=0)
 tic=time.perf_counter()
 try:
  for n in range(START,END):
   im=f.draw(n/RATE,True)
   assert len(im)==3110400 and max(im[123:2072000:4239])>=23
   assert q.stdin.write(im)==len(im)
   if (n-START)%15==0 or n==END-1:print(f'第{n-START+1:>3}帧    t = {n/60:7.3f}    用时 {time.perf_counter()-tic:.1f} s',flush=True)
 finally:q.stdin.close();q.wait()
 if q.returncode:raise RuntimeError('转脸视频编码失败')
 temp.replace(PATCH)
 print('转脸画面已写入',PATCH.stat().st_size,flush=True)
def pack(src):
 movie=av.open(str(src));v=movie.streams.video[0];a=movie.streams.audio[0];vid={};aud=[]
 for q in movie.demux(v,a):
  if q.size==0:continue
  check=sha256(bytes(q)).digest()
  if q.stream.index==v.index:vid[round(q.pts*v.time_base*RATE)]=check
  if q.stream.index==a.index:aud.append((q.pts*a.time_base,q.duration*a.time_base,check))
 movie.close()
 return vid,aud
def splice():
 with av.open(str(MOV)) as orig, av.open(str(PATCH)) as patch:
  v=orig.streams.video[0];w=patch.streams.video[0]
  if v.cctx.extradata!=w.cctx.extradata:
   print(w.cctx.extradata.hex());raise ValueError('视频头不匹配，不能原样拼接')
  assert w.time_base==v.time_base and w.frames==END-START
  tick=round(1/(RATE*v.time_base))
  replacement=[q for q in patch.demux(w) if q.size]
  assert len(replacement)==END-START and replacement[0].is_keyframe
  assert sorted([q.pts//tick for q in replacement])==list(range(300))
  raw=D/'无声全片.mp4'
  with av.open(str(raw),'w') as joined:
   vv=joined.add_stream_from_template(v);j=n=0
   for q in orig.demux(v):
    if not q.size:continue
    if START*tick<=q.pts<END*tick:
     if not j:assert q.is_keyframe and q.pts==START*tick
     use=replacement[j]
     use.pts+=START*tick;use.dts+=START*tick
     assert use.dts==q.dts
     j+=1
    else:
     use=q
     if q.pts==END*tick:assert q.is_keyframe
    use.stream=vv;joined.mux(use);n+=1
   assert n==3300 and j==300
 temp=D/'待核全片.mp4'
 run(['-i',raw,'-i',MOV,'-map','0:v:0','-map','1:a:0','-map_metadata','1','-metadata','title=光 · 转脸修订版','-c','copy','-movflags','+faststart',temp])
 before,a=pack(MOV);after,b=pack(temp)
 diff=sorted(i for i in before if before[i]!=after[i])
 assert before.keys()==after.keys() and a==b and len(before)==3300
 assert diff==list(range(1260,1560))
 info={'原片':MOV.name,'修订版':FINAL.name,'修改起始帧（从0计数）':min(diff),'修改最后一帧':max(diff),'改动画面帧数':len(diff),'原样保留画面帧数':len(before)-len(diff),'音频数据包':len(a),'每个音频包内容与时间戳相同':a==b}
 print(info,flush=True)
 REPORT.write_text(json.dumps(info,ensure_ascii=False,indent=2),'utf-8')
 temp.replace(FINAL)
if __name__=='__main__':
 if 'join' not in sys.argv:render()
 splice()
