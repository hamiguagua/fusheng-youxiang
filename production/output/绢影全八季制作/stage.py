from library import *
s=sk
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
 float lum=dot(x,vec3(.299,.587,.114));
 float vib=clamp((max(max(x.r,x.g),x.b)-min(min(x.r,x.g),x.b))*1.65,0.,1.);
 float plain=smoothstep(.0,.049,length(near-med))*0.15+smoothstep(.98,.998,1.-length(x-near));
 float cold=smoothstep(.05,.20,x.b-x.r);
 x=mix(x,vec3(lum)*vec3(1.109,.956,.82),(.089+.21*plain+.18*cold)*vib);
 x=mix(x,x*vec3(.963,.921,.947),plain*vib);
 x=pow(max(x,vec3(.00001)),vec3(1.025,1.041,1.062));
 x+=vec3(.016,.011,.007)*lights;
 x+=.062*(x-near);
 x*=1.+.056*rough+.026*ink;
 float wrp=.013*sin(m.x*3.07)*sin(m.y*3.09);
 float dots=smoothstep(.388,.488,speck);
 x*=v+wrp+(n*.127+pap*.083)*(.72+1.78*(1.-x.g));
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
  self.surface=s.Surface.MakeFromBackendTexture(self.ctx,self.bt,s.GrSurfaceOrigin.kTopLeft_GrSurfaceOrigin,2,s.kRGBA_8888_ColorType,None)
  self.c=self.surface.getCanvas()
  self.ctx.setResourceCacheLimit(960*1024**2)
  self.tape=[g.buffer(reserve=w*h*3//2,dynamic=True) for _ in range(4)]
  self.timestamp=0
  self.ns=None;self.core=None;self.layers={};self.saved=None
 def bind(self,d):
  i=d['key'];ch=d['who']
  self.info=d;self.i=i;self.len=d['length']
  if i<60 or self.core is None:
   ns=readFirst(i) if i<60 else readLater()
   ns['c']=ns['m'].c=ns['M'].c=self.c
   ns.update(silkGPU=self.ctx,silkHome=base,silkMemo=self.layers)
   for name in ['portraits','garment','palms','scenes','jacket']:
    file=base/(name+'.py')
    if file.exists():exec(compile(file.read_text('utf-8'),str(file),'exec'),ns)
   if i>=60:self.core=ns
  else:ns=self.core
  self.ns=ns
  if i<60:
   assert ns['dur'][ch]==self.len
   ns.update(Dct=d,N=i,I=ch,Y=1,U=i//10,Tfilm=self.len,T0=.01,J=0,V=0,Z=0,stillX=False,lead='h' if ch==1 else 'z',setting='room')
   self.visit=ns['visit'+'ABC'[ch]]
   self.samples=ns['shots'][ch]
  else:
   ns['setFilm'](d);assert ns['Tfilm']==self.len
   self.visit=ns['showFilm'];self.samples=ns['prooftimes']
  ns.update(silkFilm=d)
  if 'prepareSilk' in ns:ns['prepareSilk']()
 def native(self,t):
  c=self.c;g=self.g;z=self.shader
  c.clear(0xff100e12);c.save();c.scale(self.w/540,self.w/540)
  ns=self.ns
  if t<0:
   ns.update(T0=4.11,J=0,V=.79,Z=3,stillX=True)
   ns['cover'](self.info['who'])
  else:
   if self.i<60:ns.update(T0=t,stillX=False,V=t%5/5,J=int(t/5))
   self.visit(t)
   if self.i<60 and 'sealEnd' in ns:ns['sealEnd'](t,self.info['who'])
   if 'shineSilk' in ns:ns['shineSilk'](t)
  c.restore();assert c.getSaveCount()==1,(t,c.getSaveCount())
  self.surface.flushAndSubmit();g.enable_only(0);g.scissor=None;g.clear_samplers(0,8)
 def draw(self,t,raw=False):
  g=self.g;z=self.shader
  # 摄影机快门张角约 180 度。两个独立的子样本均取自各自动画时刻。
  dual=False
  if dual:
   self.native(t+.0004)
   g.copy_framebuffer(self.safe,self.before)
   self.ctx.resetContext()
  self.native(t+.0069 if dual else t+.00365 if raw else t)
  self.t.build_mipmaps();self.t.use(0);self.early.use(1);self.shade.use()
  z['expose']=.49 if dual else 0
  z['fg']=1 if t<0 else self.ns['E'](-.11,.59,t)*self.ns['E'](self.len-.004,self.len-.79,t)
  z['t']=t
  self.va.render(vertices=3)
  if raw:
   self.color.use(0);self.yuv.use();self.yuvV.render(vertices=3)
   if raw==2:
    j=self.timestamp%4
    self.yuv.read_into(self.tape[j],components=4,alignment=1)
    self.timestamp+=1
    data=self.tape[(j-3)%4] if self.timestamp>3 else None
   else:data=self.yuv.read(components=4,alignment=1)
  else:data=Image.frombytes('RGB',(self.w,self.h),self.shade.read(components=3))
  self.ctx.resetContext();return data

def proof(f,keys,label,w=180,cols=5,points=[]):
 h=w*16//9
 rows=[]
 for key in keys:
  f.bind(SHOW[key]);t0=time.perf_counter()
  pp=points or [-1]+list(f.samples)
  runs=[f.draw(float(t)).resize((w,h),Image.Resampling.LANCZOS) for t in pp]
  rows.extend(runs)
  print(key,len(runs),round(time.perf_counter()-t0,2),flush=True)
 page=Image.new('RGB',(w*cols,h*math.ceil(len(rows)/cols)))
 for i,im in enumerate(rows):page.paste(im,(i%cols*w,i//cols*h))
 page.save(base/'校样'/(label+'.jpg'),quality=97,subsampling=0)
if __name__=='__main__':
 mode,label,keys=sys.argv[1:4];keys=list(map(int,keys.split(',')))
 pts=list(map(float,sys.argv[4:]))
 if mode=='proof':proof(Frame(540),keys,label,173,5,pts)
 if mode=='look':proof(Frame(1080),keys,label,324,3,pts)
 if mode=='speed':
  f=Frame(1080)
  for key in keys:
   f.bind(SHOW[key]);f.draw(-1);total=0
   for t in f.samples[:10]:
    f.draw(t,True);start=time.perf_counter()
    for j in range(25):f.draw(t+j/60.,True)
    dt=(time.perf_counter()-start)/25.
    total+=dt
    print(key,round(t,1),round(dt*1000,2),flush=True)
   print('avg fps',round(10/total,1),flush=True)
