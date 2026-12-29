# 婴儿的活动局限在襁褓之中。双眼、颊部、口型与头在同一坐标系。
@lru_cache(1)
def bundledFace():
 program=s.RuntimeEffect.MakeForShader("""
 uniform shader cloth;
 uniform float4 features;
 half4 main(float2 p){
  float2 q=(p-float2(471.,341.))/float2(201.,187.);
  float2 u=p;
  float face=1.-smoothstep(.634,1.,length(q*float2(1.,.91)));
  float yaw=features.x;
  float depth=sqrt(max(0.,1.-dot(q,q)*.866));
  u.x-=face*(yaw*depth*(1.+.153*exp(-dot((q-float2(0.,.25)),(q-float2(0.,.25)))*32.)));
  u.y-=face*(features.y*depth);
  u.y-=features.z*exp(-dot(q-float2(0.,.619),q-float2(0.,.619))*14.);
  half4 col=cloth.eval(u);
  float b=max(max(col.r,col.g),col.b);
  float mask=smoothstep(.003,.039,b);
  return half4(col.rgb*mask,mask);
 }
 """)
 m=s.RuntimeShaderBuilder(program);m.setChild('cloth',buildSilk('襁褓'))
 return m
def baby(t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
 a=sin(3.13*t);breath=.71*a+.29*sin(2.556*t+.31)
 push(x,y+breath*1.11,k,twist+.81*sin(t*1.23)+(.94*sin(11*t)*cry))
 ov(0,117,127,244,'1c0e0c',.42)
 push(0,0,.312)
 c.scale(1.+.006*a,1.+.0063*breath);c.translate(-472,-340)
 yaw=tanh(gaze*.221)*13.7+2.63*sin(t*1.627+.39)+.49*twist
 nod=1.31*sin(t*1.94)+cry*1.82*sin(t*9.61)
 voice=(.53+.401*sin(12*t))*sat(cry)
 m=bundledFace()
 m.setUniform('features',list(map(float,[yaw,nod,9.*voice,0.])))
 p=s.Paint(AntiAlias=True,Shader=m.makeShader())
 c.drawRect(s.Rect.MakeWH(941,1672),p)
 for i in [-1,1]:
  push(472+80*i+.906*yaw,340+.93*nod);c.scale(i,1)
  op=sat(blink*(1.-.89*cry))
  if op>.001:
   hi=3.-30.*op
   ph=s.Path().moveTo(-38,1).cubicTo(-19,hi,19,7-32*op,38,-2).cubicTo(16,6+10*op,-12,7+12*op,-38,1).close()
   alpha=E(.001,.156,op)
   c.drawPath(ph,paint(grad(-7,-17,3,15,'4d2719','c09062','dbaa7a','764126'),alpha))
   c.save();c.clipPath(ph,doAntiAlias=True)
   ix=tanh(gaze*.17+.075*sin(2.24*t))*i*12.1;iy=1.2-2.67*a
   ov(ix,iy,19,20,grad(ix,-12,ix,18,'150e0a','261512','67391b'),alpha)
   ov(ix,iy-1,12,14,'100c09',alpha);ov(ix-5*i,iy-5,3.8,3.41,'fff0c5',.84*alpha)
   c.restore();stroke(-38,1,-19,hi,19,7-32*op,38,-2,'391b10',alpha,4.15)
  pop()
 push(.805*yaw,nod*.837+voice*4.25)
 if cry>.001:
  ov(476,441,28+9*cry,3+33*voice,grad(467,419,485,466,'421409','32100b','7d221e','ce6541'),E(.001,.155,cry))
 if emotion>.001:
  stroke(439,440-11*emotion,457,438+10*emotion,485,443+11*emotion,513,440-11*emotion,'731e0c',min(1,emotion),3.45)
 pop();pop();pop()
windowChild=baby
