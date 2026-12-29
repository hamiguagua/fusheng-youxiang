# 舞台单位与旧分镜相同。头模按两眼、唇峰、耳与下颌定位。
from functools import lru_cache
from math import pi,cos,sin,sqrt,atan2,degrees,exp
lintex=s.SamplingOptions(s.FilterMode.kLinear,s.MipmapMode.kLinear)
@lru_cache(50)
def texSilk(name):
 f=silkHome/'原画'/(name+'.png')
 img=s.Image.MakeFromEncoded(s.Data.MakeWithCopy(f.read_bytes()))
 return img.makeTextureImage(silkGPU,s.GrMipmapped.kYes)
@lru_cache(50)
def buildSilk(name,skin=0):
 mat=texSilk(name)
 return mat.makeShader(s.TileMode.kClamp,s.TileMode.kClamp,s.SamplingOptions(s.FilterMode.kLinear) if skin else lintex)
blackSilk="""uniform shader art;
half4 main(float2 pos){
 half4 col=art.eval(pos);half b=max(max(col.r,col.g),col.b);
 half o=smoothstep(0.003,0.039,b);
 return half4(col.rgb*o,o);
}"""
@lru_cache(90)
def keyedSilk(name):
 rt=s.RuntimeShaderBuilder(s.RuntimeEffect.MakeForShader(blackSilk))
 rt.setChild('art',buildSilk(name))
 p=s.Paint(AntiAlias=True);p.setShader(rt.makeShader());return p
def layerSilk(name,bounds,x,y,w,h,alpha=1):
 l,t,r,b=bounds
 push(x,y);c.scale(w/(r-l),h/(b-t));c.translate(-l,-t)
 pn=keyedSilk(name)
 if alpha<1:pn=s.Paint(pn);pn.setAlphaf(alpha)
 c.drawRect(s.Rect.MakeLTRB(l,t,r,b),pn);pop()
# (面部轴心、眼睛中心线、眼睛半间距、半睑宽度、睑高、嘴心、嘴高、唇宽半径、下颌线、颅顶)
modelsSilk={
 11:[(419,487,88,50,17,423,651,52,761,111),(1154,476,96,48,17,1159,650,58,764,105)],
 9:[(407,478,102,51,17,416,694,69,823,75),(1152,451,102,52,15,1154,689,75,822,49)],
 10:[(402,488,92,50,13,405,695,75,827,58),(1157,445,101,48,13,1159,684,78,893,25)],
 0:[(425,529,89,49,20,431,702,52,808,119),(1151,531,88,48,20,1155,702,54,813,121)],
 1:[(429,526,88,51,18,434,687,48,787,129),(1142,521,88,50,17,1148,686,49,788,106)],
 3:[(427,513,94,50,15,429,695,53,802,121),(1171,487,90,51,12,1170,679,60,795,94)],
 4:[(422,526,95,53,18,426,709,55,822,118),(1157,502,90,51,13,1160,702,60,822,103)],
 6:[(431,508,97,52,14,436,704,61,821,97),(1175,484,94,54,14,1178,692,68,823,72)],
 8:[(421,487,90,49,12,430,682,68,792,126),(1154,464,92,52,11,1154,669,78,794,100)]
}
# 每个顶点的纹理坐标带着关节角度。投射到椭球颅骨上，包括鼻梁、眼眶、下颌和发际的深度。
portraitSilk="""
uniform shader art;
uniform float4 eyes;
uniform float4 lips;
uniform float4 measure;
float sq(float a){return a*a;}
float fall(float2 p){return exp(-dot(p,p));}
half4 main(float2 inputPt){
 float2 state=floor(inputPt/1024.);
 float2 ip=inputPt-state*1024.+float2(measure.x,0.);
 float a=(floor(state.x/45.)-48.)/48.;
 float emo=(mod(state.x,45.)-22.)/22.;
 float lid=floor(state.y/234.)/14.;
 float say=mod(floor(state.y/18.),13.)/12.;
 float look=(mod(state.y,18.)-8.)/8.;
 float2 eye0=eyes.xy;
 float2 q=(ip-eye0)/float2(320.,383.);
 float az=a*.39;
 float2 p=ip;
 float3 norm=normalize(float3(q.x,.79*q.y,sqrt(max(.003,1.-q.x*q.x-.73*q.y*q.y))));
 float2 local=q;
 for(int j=0;j<2;j++){
   float t=sqrt(max(.0,1.-sq(q.x*.965)-sq((q.y+.138)*.91)));
   float depth=t*(.659+.26*fall((local-float2(0,.25))*float2(6,5))+.079*fall((local-float2(0,.50))*float2(3,4))-.09*fall((abs(local)-float2(.30,0))*float2(5,9)));
   local.x=q.x*cos(az*.55)-depth*sin(az);
   local.y=q.y-.029*look*depth;
 }
 p=eye0+local*float2(320.,383.);
 // 眉弓随情绪提拉；眼球和闭合的上睑分别计算。
 float signX=p.x<eye0.x?-1.:1.;
 float2 eyeCenter=eye0+float2(eyes.z*signX,0);
 float2 e=(p-eyeCenter)/float2(eyes.w,measure.y);
 float2 ep=(p-eyeCenter);
 float brow=fall((ep+float2(0,53))*float2(.016,.043));
 p.y+=emo*(1.+13.*e.x*signX)*brow;
 float lipX=(p.x-lips.x)/lips.z;
 float lipY=(p.y-lips.y);
 float lip=fall(float2(lipX*.85,lipY/41.));
 float smile=emo*27.2*lipX*lipX*lip;
 float al=clamp(say*1.13,0.,1.)*12.*max(0.,1.-lipX*lipX);
 p.y+=smile;
 float dm=lipY+smile;
 p.y-=al*smoothstep(-3.,1.7,dm)*exp(-sq(dm/46.));
 float upper=1.-smoothstep(.81,1.33,abs(e.x));
 float op=clamp(lid-.104*max(emo,0.),0.,1.);
 float fold=(1.-op)*upper;
 float eH=1.-min(1.,e.x*e.x);
 float edge=measure.y*(.58*eH-.21*e.x*signX);
 float blinkY=edge-(op*(measure.y*1.66+3.3))*eH;
 float track=fall(e*float2(1.11,.66));
 p.x-=track*14.*a;p.y-=track*7.5*look;
 half4 pix=art.eval(p);
 if(abs(e.x)<1.34&&abs(e.y)<1.97){
  float top=ep.y-blinkY;
  float eyeA=upper*(1.-smoothstep(1.24,2.,abs(e.y)))*(1.-smoothstep(-2.,1.,top));
  float lidA=max(eyeA*min(1.,fold*6.),(1.-smoothstep(1.12,1.79,abs(e.y)))*upper*(1.-smoothstep(.08,.29,op)));
  float2 q0=float2(p.x,eyeCenter.y-measure.y*1.4-8.-ep.y*.18);
  half3 flesh=art.eval(q0).rgb;
  float shade=.84+.14*clamp(-top/18.,0.,1.);
  pix.rgb=mix(pix.rgb,flesh*shade,lidA);
  float lash=(1.-smoothstep(1.,3.4,abs(top)))*upper*min(1.,fold*3.);
  pix.rgb=mix(pix.rgb,half3(.129,.067,.047),lash*.95);
  float cre=upper*fold*exp(-sq((top+10.)/3.4));
  pix.rgb*=1.-.185*cre;
 }
 if(abs(dm)<15.&&abs(lipX)<1.&&al>.1){
  float lipspace=smoothstep(-2.,1.,dm)*(1.-smoothstep(al-.7,al+2.,dm))*min(1.,al/3.);
  pix.rgb=mix(pix.rgb,half3(.225,.076,.055)+.032*dm/max(1.,al),lipspace);
 }
 float rim=1.-.18*max(norm.x,0.)-.14*max(0.,a*norm.x)-.055*abs(q.y);
 pix.rgb*=rim*(1.+.057*emo);
 float k=max(max(pix.r,pix.g),pix.b);
 float mask=smoothstep(.005,.041,k);
 mask*=smoothstep(0.,9.,p.x-measure.x)*(1.-smoothstep(758.,768.,p.x-measure.x));
 float neck=1.-smoothstep(lips.w+13.,lips.w+43.,p.y);
 mask*=neck;
 return half4(pix.rgb*mask,mask);
}
"""
@lru_cache(24)
def headMatSilk(stage,boy):
 x,y,half,eye,openy,mx,my,w,jaw,_=modelsSilk[stage][boy]
 m=s.RuntimeShaderBuilder(s.RuntimeEffect.MakeForShader(portraitSilk))
 m.setChild('art',buildSilk({9:'父母',10:'祖辈',11:'同伴'}.get(stage,'头部'+str(stage)),1))
 m.setUniform('eyes',list(map(float,[x,y,half,eye])))
 m.setUniform('lips',list(map(float,[mx,my,w,jaw+56 if stage==11 and not boy else jaw])))
 m.setUniform('measure',list(map(float,[boy*768,openy,0,0])))
 p=s.Paint(AntiAlias=True);p.setShader(m.makeShader())
 return p
def arSilk(v,cap=1):return max(-cap,min(cap,v))
def hSilk(t,boy,age,turn,joy,pain,look,dx,angle,eye,mouth,wet=0):
 if stillX:eye=1.
 boy=int(bool(boy)); ag={0:0,1:0,2:1,3:3,4:4,5:4,6:6,7:6,8:8,9:9,10:10,11:11}.get(int(age),4)
 x,y,half,e,ey,mx,my,w,jaw,crown=modelsSilk[ag][boy]
 A=arSilk(turn*.924+.026*dx+.038*sin(t*1.63))
 k=(219 if age<=1 else 216 if age==2 else 213 if age==3 else 211)/(jaw-crown)
 if boy:k*=.958
 if age==9 or age==10:k*=1.065
 if age==11:k*=1.012
 push(A*5,-6.8+1.8*cos(t*1.74),1,angle)
 # 暖色侧颈在衣领内活动，始终与下颌相接。
 path('M-29 34 L30 34 L33 91 Q-5 108 -33 88Z',grad(-32,68,27,87,'8a4729','c48148','70402b'))
 push(0,0,k);c.translate(-x+boy*768,-y)
 d=45*round(48+48*A)+round(22+22*arSilk(joy-pain))
 e0=234*round(14*max(0,min(1,eye)))+18*round(12*max(0,min(mouth,1)))+round(8+arSilk(look*.26+.068*sin(t*1.43))*8)
 P=[(0,24),(767,24),(767,965),(0,965)]
 U0=[(u+1024*d,v+1024*e0) for u,v in P]
 pts=s.Vertices.MakeCopy(s.Vertices.kTriangles_VertexMode,P,U0,[0xffffffff]*4,[0,1,2,0,2,3])
 c.drawVertices(pts,headMatSilk(ag,boy),s.BlendMode.kModulate)
 if wet>.002:
  for side in (-1,1):
   z=(.81*t+side*.19)%1
   xx=x-768*boy+side*(half+19)+76*A;yy=y+ey+z*143
   stroke(xx,y+ey,xx+4,y+ey+12,xx-3,yy-8,xx,yy,'ffeaad',wet*.5,3)
   ov(xx,yy,6,9,'b4e1dd',wet*.47)
   ov(xx-1.51,yy-2.,2.1,3.2,'fff5d1',wet*.92)
 pop();pop()
def face61(t,boy=False,turn=0,dx=0,dy=0,joy=0,pain=0,eye=1,mouth=0,wet=0,trail=0,wind=0,tilt=0,nod=0):
 hSilk(t,boy,1,turn,joy,pain,dy,dx,tilt+nod*1.23+wind*.72,eye,mouth,wet)
agedHead=hSilk
def t12(t):return t
