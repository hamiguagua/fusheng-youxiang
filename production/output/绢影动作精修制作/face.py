# 连续的颅面投影。每个头有自己的视线、眨眼、口型、头发惯性与颈根支点。
import math as motionMath
from math import tanh
from functools import lru_cache
livePortrait="""
uniform shader art;
uniform float4 eyes;
uniform float4 lips;
uniform float4 measure;
uniform float4 jawShape;
uniform float4 live;
uniform float4 sight;
uniform float4 occ;
float sq(float a){return a*a;}
float fall(float2 p){return exp(-dot(p,p));}
float soften(float q) {return sqrt(.5*(q+sqrt(q*q+.0035))+.001)-.028;}
half4 main(float2 inputPt){
 float2 ip=inputPt+float2(measure.x,0.);
 float a=live.x;
 float emo=live.y;
 float lid=live.z;
 float say=live.w;
 float look=sight.y;
 float2 eye0=eyes.xy;
 float2 size=measure.zw;
 float2 q=(ip-eye0)/size;
 float az=a*.446;
 float sy=sin(az),cy=cos(az);
 float pitch=sight.z;
 // 同一经线在近颊、鼻尖、远颊和枕部的投影尺度各异。
 float H=1.-sq((q.y+.136)*.91);
 float neck=1.-smoothstep(.792,1.075,q.y);
 float rx=.941,rz=.715;
 float radius=sqrt(sq(rx*cy)+sq(rz*sy));
 float u=q.x/radius;
 float v=soften(H-u*u);
 float shell=rx*(u*rx*cy-v*rz*sy)/radius;
 float scalp=smoothstep(.51,1.06,abs(q.x))+.23*smoothstep(.75,1.08,-q.y);
 float2 local=q;
 float depth=rz*v;
 local.x=mix(shell,q.x-.165*sy*clamp(H,0.,1.),clamp(scalp*.71,0.,.93));
 local.y-=pitch*depth;
 float2 base=local;
 float3 norm=normalize(float3(q.x,.88*(q.y+.126),max(.08,v)));
 for(int j=0;j<3;j++){
   float nose=.135*fall((local-float2(0,.276))*float2(9.3,7.1))+.057*fall((local-float2(.0,.175))*float2(10.,4.5));
   float cheek=.027*fall((abs(local)-float2(.285,.21))*float2(5.,5.));
   float cavity=.039*fall((abs(local)-float2(.298,.004))*float2(5.4,8.));
   float plane=nose+cheek-cavity+.079*fall((local-float2(0,.491))*float2(3.9,4.))+.078*fall((local-float2(0,.69))*float2(4.,6.));
   local.x=base.x-plane*sy;
   local.y=base.y-pitch*plane;
 }
 local.x=mix(q.x,local.x,neck);
 local.y=mix(q.y,local.y,neck);
 // 发梢的惯性独立于面部。咬合时下颌只在嘴以下活动。
 float wind=smoothstep(.49,.83,abs(q.x))*smoothstep(-.5,.66,q.y);
 local.x+=wind*sight.w;
 local.y-=say*.018*smoothstep(.394,.632,local.y)*(1.-smoothstep(.746,.96,local.y))*exp(-sq(local.x*2.9));
 float2 p=eye0+local*size;
 float signX=p.x<eye0.x?-1.:1.;
 float2 eyeCenter=eye0+float2(eyes.z*signX,0.);
 float2 ep=(p-eyeCenter);
 float2 e=ep/float2(eyes.w,measure.y);
 float brow=fall((ep+float2(0.,49.))*float2(.015,.039));
 p.y+=(emo*(1.05+11.4*e.x*signX)+occ.y)*brow;
 float lipX=(p.x-lips.x)/lips.z;
 float lipY=p.y-lips.y;
 float lip=fall(float2(lipX*.84,lipY/41.));
 float smile=emo*26.*lipX*lipX*lip;
 float al=clamp(say*1.05,0.,1.)*11.6*max(0.,1.-lipX*lipX);
 p.y+=smile;
 float dm=lipY+smile;
 p.y-=al*smoothstep(-3.,2.1,dm)*exp(-sq(dm/46.));
 float upper=1.-smoothstep(.83,1.31,abs(e.x));
 float op=clamp(lid-(.084*max(emo,0.)+.039*max(look,0.))*lid+occ.x*signX,0.,1.);
 float fold=(1.-op)*upper;
 float eH=1.-min(1.,e.x*e.x);
 float edge=measure.y*(.53*eH-.203*e.x*signX);
 float blinkY=edge-(op*(measure.y*1.73+3.3))*eH;
 // 瞳孔转动从角膜中心向眼角衰减。上下睑保留原来的墨线。
 float track=fall(e*float2(1.31,.842))*upper;
 p.x-=track*eyes.w*.253*sight.x;
 p.y-=track*measure.y*.46*look;
 half4 pix=art.eval(p);
 if(abs(e.x)<1.34&&abs(e.y)<2.05){
  float top=ep.y-blinkY;
  float eyeA=upper*(1.-smoothstep(1.31,2.02,abs(e.y)))*(1.-smoothstep(-2.,1.,top));
  float lidA=max(eyeA*min(1.,fold*6.),(1.-smoothstep(1.14,1.79,abs(e.y)))*upper*(1.-smoothstep(.08,.30,op)));
  float2 q0=float2(eyeCenter.x+ep.x,eyeCenter.y-measure.y*1.33-8.-ep.y*.163);
  half3 flesh=art.eval(q0).rgb;
  float shade=.838+.147*clamp(-top/18.,0.,1.);
  pix.rgb=mix(pix.rgb,flesh*shade,lidA);
  float lash=(1.-smoothstep(.87,3.2,abs(top)))*upper*min(1.,fold*3.);
  pix.rgb=mix(pix.rgb,half3(.124,.065,.048),lash*.933);
  float cre=upper*fold*exp(-sq((top+10.)/3.5));
  pix.rgb*=1.-.185*cre;
 }
 if(abs(dm)<16.&&abs(lipX)<1.){
  float lipspace=smoothstep(-1.8,1.,dm)*(1.-smoothstep(al-.65,al+1.7,dm))*min(1.,al/3.);
  pix.rgb=mix(pix.rgb,half3(.214,.068,.053)+.029*dm/max(1.,al),lipspace);
 }
 // 眼湿与泪珠随眼眶运动，首尾渐隐。
 if(occ.z>.002&&local.y>-.021&&local.y<.519){
  float z=fract(occ.w+.19*signX);
  float x=signX*(eyes.z+19.+2.*sin(z*8.));
  float y=measure.y+z*z*161.;
  float alpha=occ.z*smoothstep(0.,.124,z)*(1.-smoothstep(.76,1.,z));
  float2 drop=(p-eye0-float2(x,y))/float2(5.8,8.4);
  float trail=exp(-sq((p.x-eye0.x-x)/1.85))*smoothstep(.5,5.,ep.y-measure.y)*(1.-smoothstep(y-6.,y+2.,ep.y));
  pix.rgb=mix(pix.rgb,half3(.78,.852,.832),alpha*(.38*fall(drop)+.28*trail));
  pix.rgb+=half3(.444,.398,.273)*alpha*fall((drop+float2(.31,.32))*2.1);
 }
 float rim=1.-.172*max(norm.x,0.)-.122*max(0.,a*norm.x)-.051*abs(q.y);
 pix.rgb*=rim*(1.+.055*emo);
 float b=max(max(pix.r,pix.g),pix.b);
 float mask=smoothstep(.005,.041,b);
 float core=1.-smoothstep(.63,.88,length((local+float2(0.,.075))*float2(1.43,1.12)));
 mask=max(mask,core);
 mask*=smoothstep(0.,8.,p.x-measure.x)*(1.-smoothstep(758.,768.,p.x-measure.x));
 // 下颌与衣领之间由独立的颈部承接，去除原画中会随脸转动的第二条颈线。
 float sx=abs(p.x-eye0.x);
 float below=p.y-lips.w+jawShape.x*(sqrt(sx*sx+jawShape.y*jawShape.y)-jawShape.y);
 float skin=1.-smoothstep(jawShape.z,jawShape.z+27.,sx);
 mask*=1.-smoothstep(1.,17.,below)*skin*jawShape.w;
 mask*=1.-smoothstep(lips.w+14.,lips.w+39.,p.y);
 return half4(pix.rgb*mask,mask);
}
"""
@lru_cache(1)
def expressionEffect():return s.RuntimeEffect.MakeForShader(livePortrait)
@lru_cache(32)
def continuousHead(stage,boy):
 x,y,half,e,openy,mx,my,w,jaw,_=modelsSilk[stage][boy]
 mat=s.RuntimeShaderBuilder(expressionEffect())
 mat.setChild('art',buildSilk({9:'父母',10:'祖辈',11:'同伴'}.get(stage,'头部'+str(stage)),1))
 mat.setUniform('eyes',list(map(float,[x,y,half,e])))
 mat.setUniform('lips',list(map(float,[mx,my,w,jaw])))
 shapeA={0:(.635,71.,118.),1:(.693,65.,114.),3:(.878,36.,137. if boy else 112.),4:(.929,38.,147. if boy else 118.),6:(.899,52.,158. if boy else 128.),8:(.824,71.,141.),9:(.862,53.,163. if boy else 143.),10:(.725,67.,151.),11:(.698,67.,136.),12:(.937,53.,166. if boy else 125.)}[stage]
 mat.setUniform('jawShape',[*shapeA,.0 if stage==10 and boy else 1.])
 mat.setUniform('measure',list(map(float,[boy*768,openy,316+(half-93)*1.7,max(354,min(460,(jaw-y)*1.202))])))
 return mat
def blip(t,*marks):
 # 闭睑快，张眼慢，停留一帧。群像中各角色错时。
 dt=liveTrack.offset if N>=60 else .0
 best=1.
 for m in marks:
  t0=t-m-dt
  if -.105<t0<.157:
   v=sat((-t0-.013)/.092 if t0<0 else (t0-.014)/.143)
   best=min(best,v*v*(3.-2.*v))
 return best
def hSilk(t,boy,age,turn,joy,pain,look,dx,angle,eye,mouth,wet=0):
 boy=int(bool(boy))
 ag={0:0,1:0,2:1,3:3,4:4,5:4,6:6,7:6,8:8,9:9,10:10,11:11,12:12}.get(int(age),4)
 x,y,half,e,ey,mx,my,w,jaw,crown=modelsSilk[ag][boy]
 yaw,angle,v,vy,phase=liveTrack.preview(boy,age,turn,look,dx,angle,J)
 v+=getattr(liveTrack,'turnExtra',0.);vy+=getattr(liveTrack,'lookExtra',0.)
 eye=1. if stillX else sat(eye)
 A=yaw+.025*sin(t*1.53+.27*phase)+.008*sin(t*2.78+phase)
 # 接近极限时减速，避免夹到正负一之后突然停住。
 if abs(A)>.829:A=motionMath.copysign(.829+.194*tanh((abs(A)-.829)/.194),A)
 look0=tanh(.281*look+.085*sin(t*1.49+phase)+.252*vy)
 gaze=tanh(A*.885+.062*dx+2.56*v+.084*sin(t*1.87+phase)+.046*sin(.53*t+phase))
 pitch=.083*tanh(look*.28)+.008*cos(t*1.66+.29*phase)+.008*vy
 drift=.006*sin(t*2.17+phase)-.034*v-.001*angle
 k=(219 if age<=1 else 216 if age==2 else 213 if age==3 else 211)/(jaw-crown)
 if boy:k*=.958
 if age==9 or age==10:k*=1.065
 if age==11:k*=1.012
 tilt=angle+.25*sin(1.533*t+phase)-.97*v
 bx=A*6.5+v*1.6
 by=-6.8+1.52*cos(t*1.74+.3*phase)+pitch*11.+1.12*A*A
 # 颈根固定于衣领，颅底向头的方向转动。
 path('M%.2f 28 L%.2f 28 Q26 62 32 84 Q-3 101 -32 84 Q-25 60 %.2f 28Z'%(-27+bx,27+bx,-27+bx),grad(-30,67,32,88,'98512f','bb7847','70402b'))
 ov(bx*.51,69.,24.4,12.8,'592d21',.173)
 push(bx,by+61,1,tilt);c.translate(0,-61)
 push(0,0,k);c.translate(-x+boy*768,-y)
 m=continuousHead(ag,boy)
 m.setUniform('live',list(map(float,[A,arSilk(joy-pain),eye,sat(mouth)])))
 m.setUniform('sight',list(map(float,[gaze,look0,pitch,drift])))
 m.setUniform('occ',list(map(float,[.012*sin(phase)*(1-eye)*eye,.69*sin(phase+t*1.91)+1.17*abs(v),sat(wet),.81*t])))
 material=s.Paint(AntiAlias=True,Shader=m.makeShader())
 c.drawRect(s.Rect.MakeLTRB(-22.,0.,790.,989.),material)
 pop();pop()
agedHead=hSilk
