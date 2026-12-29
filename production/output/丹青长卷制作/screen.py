from catalog import *
import skia as sk,moderngl as gl, numpy as np, subprocess,time,random
from PIL import Image
sys.dont_write_bytecode=True
def load_lib():
 saved=sys.argv[:];sys.argv=['five.py','1','cover']
 p=master/'第五集'/'five.py'
 g={'__name__':'stream','__file__':str(p)}
 os.chdir(p.parent);exec(compile(p.read_text('utf8').split('\nS.master(')[0],str(p),'exec'),g)
 ns=g['ns'];take=g['take']
 trial=master/'第五集'/'美术试镜·丹青'
 ns.update(trial=trial,folio=studio61,setId=50,book=SHOW,box=home,rollout=out)
 take(trial,'actors drawing')
 ns.update(stagedActors=ns['face61'],originalRibbon=ns['ribbon4'],originalCuff=ns['cuff4'])
 take(studio61,'style young adults scene montage design')
 os.chdir(home)
 sys.argv=saved
 for name in ['cast','location','items','hands','child','school','young','work','home','life','timeflow','finale','scenario','slate']:
  if (home/(name+'.py')).is_file():take(home,name)
 return ns
# The same pigment shader as the first fifteen films, rendered directly into a GPU surface.
class Stage:
 def __init__(self,w):
  self.w=w;self.h=h=w*16//9
  mod={}
  src=(master/'第二集'/'精修'/'grade.py').read_text('utf8').replace(')).bgr;',')).rgb;')
  exec(src,mod)
  fs=self.fs=mod['Finish'](w,h);g=fs.g
  ctx=self.ctx=sk.GrDirectContext.MakeGL()
  self.btex=sk.GrBackendTexture(w,h,sk.GrMipmapped.kNo,sk.GrGLTextureInfo(3553,fs.t.glo,32856))
  self.surf=sk.Surface.MakeFromBackendTexture(ctx,self.btex,sk.GrSurfaceOrigin.kTopLeft_GrSurfaceOrigin,4,sk.kRGBA_8888_ColorType,None)
  assert self.surf
  self.ns=ns=load_lib()
  cache=ns['c']=ns['m'].c=ns['M'].c=self.c=self.surf.getCanvas()
  self.color=g.texture((w,h),4)
  self.shade=g.framebuffer([self.color])
  self.yuv=g.simple_framebuffer((w//4,h*3//2),components=4)
  self.yuvP=g.program(vertex_shader="""#version 330
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0.,1.);}""",fragment_shader="""#version 330
out vec4 color;
uniform sampler2D frame;
uniform int H;
vec3 p(int x,int y){return texelFetch(frame,ivec2(x,y),0).rgb;}
vec2 chroma(int x,int y){
 vec3 s=.25*(p(x,y)+p(x+1,y)+p(x,y+1)+p(x+1,y+1));
 return vec2(dot(s,vec3(-.100644,-.338572,.439216)),dot(s,vec3(.439216,-.398942,-.040274)))+128./255.;
}
void main(){
 int x=int(gl_FragCoord.x)*4,y=int(gl_FragCoord.y);
 if(y<H){
 vec3 m=vec3(.182586,.614231,.062007);
 color=vec4(dot(p(x,y),m),dot(p(x+1,y),m),dot(p(x+2,y),m),dot(p(x+3,y),m))+16./255.;
 }else{
 y=(y-H)*2;
 color=vec4(chroma(x,y),chroma(x+2,y));
 }
}""")
  self.yuvP['H'].value=h
  self.yuvV=g.vertex_array(self.yuvP,[])
 def draw(self,t,still=False,raw=False):
  c=self.c;fs=self.fs;g=fs.g
  c.clear(0xff0d1928);c.save();c.scale(self.w/540,self.w/540)
  if 'showFilm' in self.ns:
   self.ns['showFilm'](t,still)
  else:
   self.ns['sceneryD'](0)
   self.ns['sleevePortrait'](t,272,476,2.06,0,joy=.4,angle=6*np.cos(t))
   self.ns['title']('浮生有相',270,158,72)
  c.restore();assert c.getSaveCount()==1,(t,c.getSaveCount())
  self.surf.flushAndSubmit()
  g.enable_only(0);g.scissor=None
  fs.t.build_mipmaps();fs.t.use(0);self.shade.use()
  fs.p['tm'].value=float(t)
  E=self.ns['E'];D=self.ns.get('Tfilm',60)
  fs.p['fade'].value=1. if still else float(E(-.13,.51,t)*E(D-.02,D-.67,t))
  fs.v.render(vertices=3)
  if raw:
   self.color.use(0);self.yuv.use();self.yuvV.render(vertices=3)
   data=self.yuv.read(components=4,alignment=1)
  else:
   data=Image.frombytes('RGB',(self.w,self.h),self.shade.read(components=3))
  self.ctx.resetContext()
  return data
 def process(self,d,what='film',times=[]):
  st=time.time();n=d['key']
  if 'setFilm' in self.ns:self.ns['setFilm'](d)
  T=self.ns.get('Tfilm',60)
  if what=='proof':
   pts=times or self.ns.get('prooftimes',[.9,7.3,16.5,21.7,26,30,33.1,35.7,38.9,40.8,43.75,46.4,50.6,T-2])
   page=Image.new('RGB',(5*162,288*((len(pts)+5)//5)))
   for j,t in enumerate([-1]+pts):
    im=self.draw(max(0,t),t<0)
    page.paste(im.resize((162,288),Image.Resampling.LANCZOS),(162*(j%5),288*(j//5)))
   page.save(home/f'镜头{n}.jpg',quality=94)
   return
  if what=='single':
   for t in times:self.draw(max(0,t),t<0).save(home/f'{n}-{t:g}.jpg',quality=97,subsampling=0)
   return
  test=what=='test'
  if test:
   self.draw(3,True).save('版样.jpg',quality=95)
   dst=home/f'样测{n}.mp4';wav=None
  else:
   d['path'].mkdir(parents=True,exist_ok=True)
   self.draw(0,True).save(d['poster'],quality=97,subsampling=0)
   if what=='cover':return
   dst=d['mp4']
   from audio import soundtrack
   wav=soundtrack(d,T,self.ns['cueList'])
  temp=home/f'中间{n}.mp4' if not test else dst
  args=[self.ns['ff'],'-y','-loglevel','error','-nostdin','-f','rawvideo','-pixel_format','nv12','-video_size',f'{self.w}x{self.h}','-framerate','12','-i','-']
  if wav:args+=['-i',str(wav),'-map','0:v','-map','1:a','-c:a','aac','-b:a','224k','-ar','48000']
  args+=['-vf','fps=24,setsar=1','-c:v','h264_nvenc','-preset','p4','-tune','hq','-rc','vbr','-b:v','6800k','-maxrate:v','15500k','-bufsize:v','29M','-cq','17','-g','48','-bf','3','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-metadata','title='+d['series']+' · '+d['cat']+'《'+d['title']+'》','-metadata','album=浮生有相','-movflags','+faststart',str(temp)]
  proc=subprocess.Popen(args,stdin=subprocess.PIPE,bufsize=0)
  k=144 if test else T*12
  try:
   for j in range(k):
    blob=self.draw(j/12,False,True)
    assert proc.stdin.write(blob)==len(blob)
  finally:proc.stdin.close();proc.wait()
  assert proc.returncode==0
  if not test:
   os.replace(temp,dst)
   if wav.is_relative_to(home) and wav.name==f'轨{n}.wav':wav.unlink()
  print('done',n,dst.name,round(time.time()-st,2),dst.stat().st_size,flush=True)
if __name__=='__main__':
 what=sys.argv[1];args=files(sys.argv[2].split(','));stage=Stage(270 if what=='proof' else 540 if what=='single' else 1080)
 for n in args:stage.process(SHOW[n],what,list(map(float,sys.argv[3:])))
