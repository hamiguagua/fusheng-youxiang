from take import *
HIGHLIGHTS=ROOT/'动作对照'
HIGHLIGHTS.mkdir(exist_ok=True)
# 起点按画格记录。两层只采用相同的剪裁，未作变速。
segments=[
 (571,1182,192,704,'抚胸的手怎样接到下一镜'),
 (101,2844,222,536,'视线和下颌先后转向'),
 (331,1884,180,620,'从指向对方到收回手'),
 (402,1944,192,462,'两人转身，交握的手不分开'),
 (710,1308,198,563,'拿起物件时，手腕跟着走'),
 (722,795,168,782,'迈步、转肩和挥手')]
def draw(src,txt,desc,col,side,point,n,y,i):
 font=r"fontfile='C\:/Windows/Fonts/msyhbd.ttc'"
 base=r"fontfile='C\:/Windows/Fonts/msyh.ttc'"
 return (f"[{src}:v]trim=start_frame={point}:end_frame={point+n},settb=1/60,setpts=N,"
 f"crop=1080:940:0:{y},scale=1022:890:flags=lanczos:out_color_matrix=bt709,setsar=1,pad=1080:960:28:70:color=0x120f0e,"
 f"drawbox=x=39:y=21:w=4:h=29:color={col}:t=fill,"
 f"drawtext={font}:text='{txt}':x=63:y=18:fontsize=31:fontcolor={col},"
 f"drawtext={base}:text='{desc}':x=w-tw-42:y=21:fontsize=26:fontcolor=0xe1c9a6[{side}{i}];")
def export(parts,title):
 params=[];graph=[];sec=0;details=[]
 for i,(k,start,m,y,note) in enumerate(parts):
  if not complete(k):raise ValueError(('尚未终检',k))
  seek=max(start//60-1,0);point=start-seek*60
  for path in (SHOW[k]['dest'],movie(k)):params+=['-threads','2','-ss',str(seek),'-t',str((point+m+6)/60),'-i',str(path)]
  graph.append(draw(2*i,'原版',f"《{SHOW[k]['title']}》  {i+1:02d} / {len(parts):02d}",'0xf1e4cf','a',point,m,y,i))
  graph.append(draw(2*i+1,'动作精修',note,'0xffcc78','b',point,m,y,i))
  graph.append(f"[a{i}][b{i}]vstack=inputs=2:shortest=1,format=yuv420p,settb=1/60,setpts=N[v{i}];")
  graph.append(f"[{2*i}:a:0]aresample=48000,atrim=start_sample={point*800}:end_sample={(point+m)*800},asetpts=N/SR/TB,afade=t=in:st=0:d=.034,afade=t=out:st={m/60-.049}:d=.049[aud{i}];".replace('d=.0','d=0.0'))
  details.append(dict(key=k,title=SHOW[k]['title'],start=start,count=m,offset=sec,crop=y))
  sec+=m
 graph.append(''.join(f'[v{i}][aud{i}]'for i in range(len(parts)))+f'concat=n={len(parts)}:v=1:a=1[vp][a];[vp]settb=1/60,setpts=N[v]')
 dest=HIGHLIGHTS/(title+'.mp4');tmp=TEMP/(title+'-剪辑.mp4')
 args=[ff,'-nostdin','-v','error','-y',*params,'-filter_complex_threads','3','-filter_complex',''.join(graph),'-map','[v]','-map','[a]','-r','60','-c:a','aac','-b:a','224k','-ar','48000','-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','17','-b:v','16M','-maxrate','33M','-bufsize','41M','-pix_fmt','yuv420p','-g','60','-bf','3','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-metadata','title='+title,'-movflags','+faststart',str(tmp)]
 subprocess.run(args,check=True,creationflags=FLAG)
 with av.open(str(tmp)) as r:
  v=r.streams.video[0];a=r.streams.audio[0]
  assert v.frames==sec and abs(float(a.duration*a.time_base)-sec/60)<.045,(v.frames,sec,float(a.duration*a.time_base))
  assert v.average_rate==60
  stamps=sorted([p.pts for p in r.demux(v) if p.pts is not None]);assert len(np.unique(np.diff(stamps)))==1
 audit=decode(tmp,sec)
 os.replace(tmp,dest)
 storejson(LOG/(title+'.json'),dict(segments=details,reel=dest,seconds=sec/60,**audit))
 print(dest,sec,sec/60,'sec',audit['repeat_count'],audit['single_frame_changes'])
if __name__=='__main__':
 reduced()
 if sys.argv[1]=='first':export(segments[:2],'转脸与衔接·原速对照')
 if sys.argv[1]=='full':export(segments,'六个镜头·原速对照')
