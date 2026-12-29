"""核对连续输出帧中的日期和金额，避免计数换位时出现两个字叠在同一位置。"""
from take import *
from shelfplus import SHORT
from look import tile
def strip(path,first,count,crop,name,width,cols):
 imgs=[];labels=[];coords=[]
 with av.open(str(path)) as src:
  v=src.streams.video[0];v.cctx.thread_count=4
  src.seek(int((first-1)/60/v.time_base),stream=v)
  for p in src.decode(v):
   i=round(p.time*60)
   if i<first:continue
   if i>=first+count:break
   imgs.append(p.to_image().crop(crop));labels.append(str(i)+'   %.3f s'%(i/60))
   coords.append(i)
 assert list(range(first,first+count))==coords
 tile(imgs,labels,width,cols,name+'.jpg',(crop[3]-crop[1])/(crop[2]-crop[0]))
 print(name,first,count,flush=True)
if __name__=='__main__':
 reduced()
 strip(movie(410),1089,12,(320,480,720,820),'挂历清晰度',166,6)
 strip(movie(620),752,12,(320,1305,842,1468),'存折清晰度',226,4)
 strip(movie(580),958,12,(400,1340,695,1497),'数量清晰度',155,6)
 strip(SHORT,1753,12,(320,480,720,820),'先导日历清晰度',166,6)
