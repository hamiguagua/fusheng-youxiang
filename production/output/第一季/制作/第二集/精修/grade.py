import moderngl as gl,numpy as np
class Finish:
 def __init__(self,w,h):
  g=self.g=gl.create_standalone_context()
  self.t=g.texture((w,h),4);self.t.repeat_x=self.t.repeat_y=False
  self.f=g.simple_framebuffer((w,h),components=4)
  self.p=g.program(vertex_shader="""#version 330
out vec2 uv;
void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}
""",fragment_shader="""#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D img;
uniform float tm,fade,scale;
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float noise(vec2 p){vec2 f=fract(p);p=floor(p);f=f*f*(3.-2.*f);return mix(mix(hash(p),hash(p+vec2(1,0)),f.x),mix(hash(p+vec2(0,1)),hash(p+1.),f.x),f.y);}
vec3 sampleAt(vec2 p,float n){return textureLod(img,p,max(0.,n+scale)).bgr;}
void main(){
vec2 p=uv*vec2(540.,960.);
vec2 tex=uv+vec2(noise(p*.56),noise(p*.59+21.))*.0005-.00025;

vec3 x=sampleAt(tex,-1.);
vec3 a=sampleAt(tex,2.),b=sampleAt(tex,4.),d=sampleAt(tex,6.);
x=mix(x,a,.028)+(.175*a*a+.142*b*b+.11*d*d)*(1.-.70*x);
x=min(x,.88)+.12*(1.-exp(-max(x-.88,0.)*8.1));x=1.-(1.-min(x,1.))*(1.-.048*d);
x=pow(max(x,vec3(.0001)),vec3(1.027));float film=hash(gl_FragCoord.xy+floor(tm*12.)*3.17)-.5;
float textr=noise(p*.48)-.5+(noise(p*.14)-.5)*.46+(noise(p*.06)-.5)*.32;
x+= (film*.022+textr*.038)*(.51+sqrt(x.g));
vec2 off=uv-.5;x*=1.024-.595*dot(off,off);
color=vec4(x*fade,1.);
}""")
  self.v=g.vertex_array(self.p,[])
  self.p['scale'].value=np.log2(w/1080.)
 def render(self,im,t,fade):
  self.t.write(im);self.t.build_mipmaps();self.t.use();self.f.use()
  self.p['tm'].value=t;self.p['fade'].value=fade
  self.v.render(vertices=3)
  return self.f.read(components=3)
