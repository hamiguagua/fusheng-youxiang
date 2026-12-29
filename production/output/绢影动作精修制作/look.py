from project import *
from PIL import ImageDraw,ImageFont
def grab(path,t):
 with av.open(str(path)) as r:
  v=r.streams.video[0]
  v.cctx.thread_type='AUTO';v.cctx.thread_count=6
  r.seek(int(float(t)/v.time_base),stream=v)
  for f in r.decode(v):
   if f.time>=float(t)-.006:return f.to_image()
 raise ValueError((path,t))
def tile(imgs,labels,w,cols,file,ratio=16/9):
 h=round(w*ratio);im=Image.new('RGB',(w*cols,(h+22)*math.ceil(len(imgs)/cols)),(23,20,19))
 pen=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',14)
 for i,(src,label) in enumerate(zip(imgs,labels)):
  x=i%cols*w;y=i//cols*(h+22);im.paste(src.resize((w,h),Image.Resampling.LANCZOS),(x,y))
  pen.text((x+5,y+h+1),label,font=font,fill=(234,219,186))
 im.save(PROOF/file,quality=97,subsampling=0)
def proof(seq,which='src',w=230,c=5,file='初查.jpg'):
 if which=='new' or which=='pair':
  from engine import Feature
  sf=Feature(1080)
 if which=='basis':sf=Basis(1080)
 imgs=[];txt=[]
 for k,t in seq:
  if which in ('src','mp4','pair'):
   imgs.append(grab(srcmovie(k) if which!='mp4' else movie(k),t));txt.append('%d %s %.2f'%(k,SHOW[k]['title'],t))
  if which in ('basis','new','pair'):
   if not sf.ns or sf.i!=k:sf.bind(SHOW[k])
   imgs.append(sf.draw(t));txt.append('%s %d %s %.2f'%(which,k,SHOW[k]['title'],t))
 tile(imgs,txt,w,c,file)
if __name__=='__main__':
 import ast
 proof(ast.literal_eval(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]+'.jpg')
