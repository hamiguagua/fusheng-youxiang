from brush import *
import brush as b
F_RATE=60
LEN=55
count=LEN*F_RATE
vtx="""#version 330
out vec2 uv;
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}
"""
frag="""#version 330
out vec4 color;
in vec2 uv;
uniform sampler2D art, early;
uniform float t,fg,expose;
float h(vec2 a){vec3 p=fract(a.xyx*vec3(0.1031,.103,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float grit(vec2 p){
 vec2 u=fract(p);p=floor(p);u=u*u*(3.-2.*u);
 return mix(mix(h(p),h(p+vec2(1,0)),u.x),mix(h(p+vec2(0,1)),h(p+vec2(1,1)),u.x),u.y)-.5;
}
void main(){
 vec2 xy=uv*vec2(1080.,1920.);
 vec2 m=xy+vec2(.3,-.3)*t;
 vec2 z=uv+vec2(grit(m*.37),grit(m*.28+51.))*vec2(.00064,.00038);
 vec3 x=mix(textureLod(art,z,0.).rgb,textureLod(early,z,0.).rgb,expose);
 vec3 near=textureLod(art,z,1.57).rgb;
 vec3 med=textureLod(art,z,3.71).rgb;
 vec3 far=textureLod(art,z,5.48).rgb;
 x=mix(x,near,.034);
 vec3 halo=(med*med*.107+.126*far*far+.066*near*near)*(1.-x);
 x+=halo;
 vec2 off=uv-vec2(.51,.485);
 float v=1.013-.68*dot(off,off);
 float n=grit(m*.65)+.76*grit(m*.23)+.51*grit(m*.14)+.49*grit(m*.058)+.28*grit(m*.016);
 float pap=grit(m*vec2(.068,.72))+.43*grit(m*vec2(.81,.149));
 float speck=grit(m*.47+4.55);
 float f=h(xy+floor(t*30.)*11.23)-.5;
 float ink=grit(m*vec2(.034,.21))+.48*grit(m*vec2(.13,.025));
 float rough=grit(m*.08+ink)+.68*grit(m*.32+pap*.7);
 float open=step(5.50,t)*step(t,34.5)+step(46.49,t);
 float lights=smoothstep(.14,.56,x.r);
 x=pow(max(x,vec3(.00001)),vec3(1.014,1.022,1.044));
 x+=vec3(.016,.011,.007)*lights;
 x+=.062*(x-near);
 x*=1.+.056*rough+.026*ink;
 float wrp=.013*sin(m.x*3.07)*sin(m.y*3.09);
 float dots=smoothstep(.388,.488,speck);
 x*=v+wrp+(n*.076+pap*.053)*(.72+1.78*(1.-x.g));
 x+=(.015*f+.011*n+.026*dots)*vec3(1.,.86,.73);
 x=mix(vec3(.019,.022,.032),x,.991);
 x*=vec3(1.024,1.,.995);
 color=vec4(x*fg,1.);
}
"""
class Frame:
 def __init__(self,w):
  self.w=w;self.h=h=w*16//9
  g=self.g=gl.create_standalone_context()
  self.t=g.texture((w,h),4);self.t.repeat_x=self.t.repeat_y=False
  self.early=g.texture((w,h),4);self.early.repeat_x=self.early.repeat_y=False
  self.safe=g.framebuffer([self.early]);self.before=g.framebuffer([self.t])
  self.color=g.texture((w,h),4)
  self.shade=g.framebuffer([self.color])
  self.yuv=g.simple_framebuffer((w//4,h*3//2),components=4)
  self.shader=g.program(vertex_shader=vtx,fragment_shader=frag)
  self.shader['art'].value=0;self.shader['early'].value=1
  self.va=g.vertex_array(self.shader,[])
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
  self.ctx=s.GrDirectContext.MakeGL()
  self.bt=s.GrBackendTexture(w,h,s.GrMipmapped.kNo,s.GrGLTextureInfo(3553,self.t.glo,32856))
  self.surface=s.Surface.MakeFromBackendTexture(self.ctx,self.bt,s.GrSurfaceOrigin.kTopLeft_GrSurfaceOrigin,4,s.kRGBA_8888_ColorType,None)
  self.c=b.c=self.surface.getCanvas()
  b.gctx=self.ctx;self.ctx.setResourceCacheLimit(640*1024**2)
  b.load_scene()
 def native(self,t):
  c=self.c;g=self.g;z=self.shader
  c.clear(0xff100e12);c.save();c.scale(self.w/540,self.w/540)
  b.drawfilm(t)
  c.restore();assert c.getSaveCount()==1,(t,c.getSaveCount())
  self.surface.flushAndSubmit();g.enable_only(0);g.scissor=None
 def draw(self,t,raw=False):
  g=self.g;z=self.shader
  # 摄影机快门张角约 180 度。两个独立的子样本均取自各自动画时刻。
  dual=raw and (t<5.5 or 10.95<t<26 or t>34.49)
  if dual:
   self.native(t+.0004)
   g.copy_framebuffer(self.safe,self.before)
   self.ctx.resetContext()
  self.native(t+.0069 if dual else t+.00365 if raw else t)
  self.t.build_mipmaps();self.t.use(0);self.early.use(1);self.shade.use()
  z['expose']=.49 if dual else 0
  z['fg']=1 if t<0 else E(-.11,.59,t)*E(54.996,54.21,t)
  z['t']=t
  self.va.render(vertices=3)
  if raw:
   self.color.use(0);self.yuv.use();self.yuvV.render(vertices=3)
   data=self.yuv.read(components=4,alignment=1)
  else:data=Image.frombytes('RGB',(self.w,self.h),self.shade.read(components=3))
  self.ctx.resetContext();return data
def sheet(f,parts,cols,w,name):
 h=w*16//9
 page=Image.new('RGB',(cols*w,ceil(len(parts)/cols)*h),'#192229')
 for j,t in enumerate(parts):
  a=f.draw(t);a=a.resize((w,h),Image.Resampling.LANCZOS)
  page.paste(a,(w*(j%cols),h*(j//cols)))
 page.save(name+'.jpg',quality=96,subsampling=0)
def encode(f,final):
 dest=here/'校片.mp4' if not final else out/'光·回眸修订版.mp4'
 temp=here/('回眸生成中'+str(f.w)+'.mp4')
 ff=Path(os.environ.get("FFMPEG","ffmpeg"))
 if not ff.exists():ff=shutil.which('ffmpeg')
 qa=['-i','../制作/声场.wav','-map','0:v','-map','1:a','-ar','48000','-c:a','aac','-b:a','256k'] if Path('../制作/声场.wav').exists() else []
 if final:assert qa
 cmd=[str(ff),'-y','-nostdin','-loglevel','error','-f','rawvideo','-pixel_format','nv12','-video_size',str(f.w)+'x'+str(f.h),'-framerate',str(F_RATE),'-i','-']+qa+['-vf','setsar=1','-c:v','h264_nvenc','-preset','p6','-rc','vbr','-cq','19','-b:v','16M' if final else '4400k','-maxrate','30M','-bufsize','48M','-profile:v','high','-g','120','-bf','3','-movflags','+faststart','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-metadata','title=光 · 浮生有相 · 纸上身','-metadata','artist=浮生有相',str(temp)]
 q=subprocess.Popen(cmd,stdin=subprocess.PIPE,bufsize=0)
 t=time.perf_counter()
 try:
  for n in range(count):
   frame=f.draw(n/F_RATE,True)
   assert q.stdin.write(frame)==len(frame)
   if not n%300:print(n,round(time.perf_counter()-t,2),flush=True)
 finally:q.stdin.close();q.wait()
 assert q.returncode==0
 os.replace(temp,dest);print(dest.name,dest.stat().st_size,'time',round(time.perf_counter()-t,2))
if __name__=='__main__':
 kind=sys.argv[1]
 if kind=='proof':sheet(Frame(540),list(map(float,sys.argv[5:])),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
 elif kind=='still':
  z=Frame(1080)
  for sec in sys.argv[2:]:z.draw(float(sec)).save(sec+'秒.png')
 elif kind in ('render','test'):encode(Frame(1080 if kind=='render' else 540),kind=='render')
