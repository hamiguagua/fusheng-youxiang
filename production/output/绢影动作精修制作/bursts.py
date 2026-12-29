"""挑出连续性复检中被标记的局部，按原时间顺序对照相邻两格。"""
from passage import *
from look import tile
CROPS=PROOF/'逐帧对照';CROPS.mkdir(exist_ok=True)
def framepair(k,i,x,y):
 img=CROPS/f'{k}-{i}.jpg'
 if img.exists() and img.stat().st_mtime_ns>movie(k).stat().st_mtime_ns:return Image.open(img)
 out=Image.new('RGB',(396,184))
 with av.open(str(movie(k))) as q:
  v=q.streams.video[0];v.cctx.thread_count=3;v.cctx.thread_type='FRAME'
  q.seek(int((i-1)/60/v.time_base),stream=v)
  a=max(0,min(1080-540,x-270));b=max(0,min(1920-502,y-251))
  for frame in q.decode(v):
   z=round(frame.time*60)
   if z<i-1:continue
   if z>i:break
   src=frame.to_image().crop((a,b,a+540,b+502)).resize((198,184),Image.Resampling.LANCZOS)
   out.paste(src,((z+1-i)*198,0))
  out.save(img,quality=96,subsampling=0)
 return out
def collect(rows,name):
 for j in range(0,len(rows),15):
  images=[];txt=[]
  for k,i,peak,sc,x,y,cut in rows[j:j+15]:
   images.append(framepair(k,i,x,y));txt.append('%d %s　%.3f s　差值 %.1f'%(k,SHOW[k]['title'],i/60,sc))
  tile(images,txt,362,3,name+str(j//15)+'.jpg',184/396)
 print('局部复看',len(rows),flush=True)
if __name__=='__main__':
 reduced();r=collate()
 if len(sys.argv)>2:r=[z for z in r if z[0] in set(map(int,sys.argv[2:]))]
 collect(sorted(r,key=lambda x:(x[0],x[1])),sys.argv[1])
