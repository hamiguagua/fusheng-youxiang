# 电影镜头的局部坐标为原画像素。每层以自己的关节为原点。
from scipy.ndimage import gaussian_filter
linearSample=s.SamplingOptions(s.FilterMode.kLinear)
def source(name,alpha=1):
 im=still(name+'.png')
 c.drawImage(im,0,0,linearSample,paint('ffffff',alpha))
def layout(name,X=470.5,Y=836,scale=1,r=0):
 im=still(name+'.png');U(270,480,scale*max(540/im.width(),960/im.height()),r);c.translate(-X,-Y)
def pivot(x,y,r):
 U(x,y,1,r);c.translate(-x,-y)
def veil(a):c.saveLayer(None,paint('ffffff',a))
def shade(x,y,w,h,color,alpha):
 rect(x,y,w,h,lin(x,y,x+w,y,(color,0),color,(color,0)),alpha)
def patch(name,shape,dx,dy,a=1):
 clip(shape);U(dx,dy);source(name,a);V();V()
def screen(x,y,w,h,color,a):
 U(x,y,w,0,h);light(0,0,1,color,a);V()
def flecks(t,n=92,k=.45):
 for j in range(n):
  a=(j*.793+t*(.029+.012*(j%8)))%1
  v=t*.72+j*3.77;u=cos(v)
  x=(j*67.047+21*sin(j*.979)+48*sin(.24*t+j*.841)+10*sin(v))%581-19
  y=995-1048*a
  w=(j%4+1)*.29
  if j%9==0:light(x,y,8+5*u,'ffcc79',k*.76*(sin(a*pi)**2))
  o(x,y,w*(.64+.24*u),w*(1.17-.25*u),'ffdc8c',k*(.53+sin(v)*.36)*min(1,sin(pi*a)*5))
def closeLid(t,*listT):
 g=1
 for at,ms in listT:
  v=(t-at)/ms
  g*=1-E(-.41,-.025,v)*E(.62,.103,v)
 return g
def gleam(x,y,v,area=17):
 light(x,y,area*2,'ffca62',.7*v)
 screen(x,y,area*1.83,area*.37,'ffdf97',.67*v)
 o(x,y,1.46,1.19,'fff4bf',v)
def willow(t,x0,y0,x1,y1,H,d,op,gx,gy,iris=21.9,lit=.1,warm=0,tense=0,arch=0):
 # 内眼角到外眼角的局部坐标，虹膜随上下眼睑的交叠顺序运动
 L=hypot(x1-x0,y1-y0)
 theta=degrees(atan2((y1-y0)*d,abs(x1-x0)))
 U(x0,y0,d*L/110,theta,H)
 op=sat(op)
 # 浓淡两重的眼窝和下睑
 skin=lin(15,-32,23,19,'a56133','bd7945','d68d51','e8a062','a8643d') if not warm else lin(16,-28,40,24,'a15a2b','c2814e','d29457','eba761','af6737')
 fog(57,-6,82,50,'572815',.29)
 mask='M-2 1 Q7 -30 43 -35 Q85 -41 118 -6 Q118 4 105 8 Q63 31 20 13 L-1 5Z'
 p(mask,skin,.94)
 clip(mask)
 for i in range(37):
  x=(79.505*i)%109;y=(81.29*i)%54-34
  bez(x,y,x+3,y+1,x+6,y-1,x+9,y+1,'ffd694' if i%2 else '8a4521',.11,1.1)
 V()
 h0=14+tense*1.2
 h1=19-arch*3
 A=h0-op*(46+tense*2);B=h1-op*(51+tense*3)
 bot=s.Path().moveTo(0,0).cubicTo(31,h0,81,h1,110,0)
 scl=s.Path().moveTo(0,0).cubicTo(26,A,76,B,110,0).cubicTo(81,h1,31,h0,0,0).close()
 if op>.009:
  p(scl,lin(7,-27,2,17,'572a1b','b8783e','ebba79','e5ae72','b47745'))
  clip(scl)
  x=56+gx*d;y=-5+gy
  o(x,y,iris+1.1,iris*1.06,'351813')
  o(x,y,iris,iris*1.024,lin(x,y-14,x,y+21,'120c0a','29150f','3d2115','6c391c'))
  for m in range(47):
   a=m*tau/47
   l(x+cos(a)*iris*.59,y+sin(a)*iris*.6,x+cos(a)*(iris-1.4),y+sin(a)*iris*.91,'b5803f',.13+.065*cos(m),.91)
  o(x,y,iris*.63,iris*.69,'160e0d')
  p(s.Path().moveTo(-12,-48).lineTo(126,-42).lineTo(126,6).cubicTo(65,B+11,28,A+12,-7,11).close(),'341a12',.48)
  fog(x,y+11,17,8,'dc7c25',lit*.49)
  o(x-2.8*d,y-3.8,2.14,1.53,'ffdaad',.68)
  o(x-3.2*d,y-4.2,.9,.88,'fff5c9',.96)
  if lit>.08:
   u=x+6.5*d;v=y+7.1
   ginkgo(u,v,.055,21,'ffce77',lit)
   light(u,v,10,'ffbe4d',.64*lit)
  V()
 p(bot,'773619',.95,1.11)
 p('M-1 0 L6 -4 L2 4Z','672919')
 bez(8,8,23,22,82,26,103,8,'6c321c',.63,.97)
 for j in range(13):
  f=.39+j*.045
  u=110*f;v=4*f*(1-f)*12.8+1
  bez(u,v,u+1,v+2,u+2.4,v+4,u+4.3,v+4+sin(j*7)*1.69,'462419',.61,.91)
 # 上眼睑的弧度和眼线厚度独立，闭眼时眼尾略低
 v=5*(1-op)
 lid=s.Path().moveTo(-1,.5).cubicTo(26,A,76,B,110,0).quadTo(123,5+v,138,-6+v).quadTo(128,0+v,112,-6.1).cubicTo(74,B-9,23,A-3,-1,.5).close()
 p(lid,'231310')
 bez(0,0,25,A-1,76,B-2,112,-2,'1b100d',1,2.02)
 for i in range(8):
  f=(i+1)/9;u=88+f*26
  a=u/110
  y=3*(1-a)**2*a*A+3*a*a*(1-a)*B-1
  bez(u,y,u+6,y-1,u+12,y+1,u+14+4*sin(i*2),y-4+3*sin(i),'32160e',.92,1.17)
 bez(2,-6,26,A-10-op*2,81,B-14-op*2,114,-7,'652f17',.81,1.41)
 bez(11,-13,42,A-13,72,B-12,101,-15,'efb977',.31,1.13)
 bez(4,3,36,16,77,23,101,4,'e8a965',.33,.84)
 if tense>.1:
  bez(7,4,22,10,43,13,67,12,'ffd490',.55*tense,1.39)
  o(25,8,2.62,1.1,'fbe7bc',.74*tense)
 V()
def tinyhair(t,lines,wind=1):
 for j,points in enumerate(lines):
  x,y,a,b,h,k,X,Y=points
  for i in range(5):
   m=sin(2.2*t+.21*i+j*1.45);v=.7*m+.3*sin(4.7*t+.6*i+2*j)
   bez(x+i*.89,y,a+i*.64,b,h+1.7*i+v*5*wind,k,X+3*i+v*7*wind,Y+11*cos(7*i+j),'28130e',.55+.26*cos(i),.9+.42*sin(i*.55))
   if i%2==0:bez(x+i*.89+1,y,a+i*.64+1,b,h+1.7*i+v*5*wind+1,k,X+3*i+v*7*wind+1,Y+11*cos(7*i+j),'df9f4c',.35,.56)
def rainwindow(t):
 for j in range(23):
  x=(j*115.86+31*sin(14.134*j))%551-8
  y=(.123*j*t+13*j+17*sin(j*.45+t*.34))*23%1108-71
  if j%3==0:
   m=((t*.17+.188*j)%1)
   y=1130*m-116+33*sin(m*12.14+j)
  x=x+4*sin(y/58+j)
  k=.43+1.03*cos(12.869*j)**4
  U(x,y,k,1.5)
  s1='M0 -29 C0 -13 9 -6 6 0 Q0 8 -5 2 Q-8 -1 0 -29Z'
  p(s1,'182c37',.41);p(s1,lin(-6,1,5,-2,'47828e','314450','cce2d4'),.21)
  p('M-4 -6 Q-7 5 3 2 M4 -1 L5 -4','c1d6ca',.68,.96)
  o(-1,-5,1.97,1.24,'fff3cf',.48)
  if j%3==0:bez(-2,-123,7,-88,-5,-47,0,-14,'c8e8ed',.19,1.6)
  V()
 wetpane(t)
def softcut(x,y,x2,y2,width,height,a=1):
 maskpaint=s.Paint(paint(lin(x,y,x2,y2,('000000',0),('000000',a))))
 maskpaint.setBlendMode(s.BlendMode.kDstIn)
 c.drawRect(s.Rect.MakeXYWH(-177,-160,width,height),maskpaint)
def softEdge(q):
 sh=s.Paint(paint(q))
 sh.setBlendMode(s.BlendMode.kDstIn)
 c.drawRect(s.Rect.MakeXYWH(-400,-300,2500,2950),sh)
def lightspot(x,y,r,a=.78):
 light(x,y,r,'f59e2a',a)
 light(x,y,r*.4,'ffd077',a*.77)
def driftLeaf(t,x,y,w,k,a=1,lighted=False):
 # 银杏叶绕叶柄转，叶脉顺着扇面张开。
 U(x,y,w,k)
 u=.69+.31*cos(t*2.78)
 if lighted:
  lightspot(0,-12,222,a*.85)
 U(0,0,u,0,1)
 p('M2 33 Q-16 10 -62 -1 Q-65 -15 -51 -19 Q-51 -30 -40 -29 Q-32 -41 -19 -36 Q-12 -46 -4 -39 Q0 -34 0 -27 Q3 -42 8 -42 Q24 -43 27 -36 Q42 -39 44 -28 Q54 -26 55 -14 Q63 -8 61 -2 Q22 8 2 33Z',lin(-55,0,71,20,'bc5e19','ffbe48','ffe381','ec9625'),a)
 for i in range(19):
  y=-35+.28*(i-9)**2
  bez(1,31,-1+(i-9)*.83,13,5*(i-9),y+7,6.27*(i-9),y,'fff5b5' if i%2==0 else 'a85111',.63*a,.89)
 p('M-62 -1 Q-53 -3 -39 3 Q-8 12 2 34 M2 32 C13 10 50 3 60 -2 M1 33 Q15 54 12 68','fff4bb',.79*a,1.59)
 V();V()
# 独立纤维纸材质。压痕和细纤维在物体坐标中生成，停镜时纹理不会游动。
@cache(1)
def paperTexture():
 n=896;rng=np.random.default_rng(25348)
 def field(sx,sy):
  a=rng.standard_normal((n,n)).astype('f')
  b=gaussian_filter(a,(sy,sx),mode='wrap')
  return b/max(.0001,b.std())
 y,x=np.mgrid[:n,:n]
 q=field(1.7,2.1)
 z=np.zeros((n,n),np.float32)
 for scale in (7,15,30,65):
  v=field(scale*.95,scale*.69)+.035*q
  z+=np.abs(v)*scale**.65
 dy,dx=np.gradient(z)
 mottled=field(2.6,2.8)*.019+field(11,15)*.015+field(19,27)*.021
 tex=.97+.064*dx+.042*dy+.019*field(1,6)+.023*field(11,.63)+mottled+.04*field(.37,.51)
 tex-=.055*np.exp(-abs(q)*28)
 tex=np.clip(tex,.62,1.245)
 out=np.empty((n,n,4),np.uint8);out[...,3]=255
 for i,v in enumerate([231,185,124]):out[...,i]=np.clip(v*tex,1,255).astype(np.uint8)
 return s.Image.fromarray(out,colorType=s.kRGBA_8888_ColorType,alphaType=s.kOpaque_AlphaType).makeTextureImage(gctx,s.GrMipmapped.kNo)
@cache(10)
def paperPaint(k=1):
 return pinShader(paperTexture().makeShader(s.TileMode.kRepeat,s.TileMode.kRepeat,linearSample,s.Matrix.Scale(k,k)))
def movingRag(t,w,slope=0.54,start=220,stop=780,x0=489,weight=1):
 # 自然粗纤维的毛边
 points=[]
 for i in range(start,stop+2,3):
  n=i*.29
  mul=sin(n*.139-.017*w)*8.2+sin(n*.255+.003*w)*4.25+cos(n*1.748)*5.45+sin(2.9*n+1.23)*3.72+5.27*cos(n*6.667)
  points.append((i,w+slope*(i-x0)+mul*weight))
 points+=[(stop+3,1730),(start,1730)]
 return s.Path.Polygon(points,True)
def tassels(t,x0,w,slope,n,scale=1):
 for i in range(n):
  x=(i*117.887)%536+x0-283
  v=(i*.317+t*.84)%1
  y=w+slope*(x-x0)-scale*(11+41*v+8*sin(i*72))
  u=.39+.34*sin(i*189)
  U(x+7*cos(v+19*i),y,scale*u,47*sin(i+v*2))
  poly([(-7,2),(2,-21-9*cos(i*7)),(10,-14),(3,4),(-4,9)],'f6d597',.84*sin(v*pi))
  l(3,-19,4,3,'805637',.55*sin(v*pi),1.55)
  V()
def inkSmile(x,y,k):
 U(x,y,k)
 p('M-63 -14 Q-17 28 1 21 Q38 16 65 -23 Q41 29 8 31 C-27 37 -52 9 -63 -14Z','8d2d19')
 p('M-60 -9 C-23 32 19 44 63 -19 Q42 29 11 31 Q-25 39 -60 -9Z','a5361d')
 p('M-57 -8 Q0 54 61 -14','641c14',.67,1.29)
 for i in range(30):
  xx=58*sin(i*63.31)
  l(xx,23-(xx/10)**2,xx+4,22-((xx+4)/10)**2,'ffc178',.38,.96)
 V()
def dotFace(t,q):
 for i,d in enumerate([-1,1]):
  x=492+111*d
  U(x,529,d,0,1)
  o(3,1,14.1,26.4,'22150d')
  o(4,2,12,26,'180f0b',.66)
  p('M-72 -41 Q-58 -86 23 -78 Q63 -72 78 -46 Q49 -74 -4 -68 Q-59 -64 -72 -41','2c1810')
  for j in range(6):
   bez(-71+j,-42+2*sin(j),-39,-83+1.3*j,34,-88+j,75,-48+2*sin(j),'342014',.7,.82)
  o(28,125,36,35,'a3371b',.95)
  o(29,125,34,34,rad(35,113,44,'c45124','b63b1e'),.55)
  for j in range(124):
   h=j*47.4;k=33*sqrt(((j*53)%124)/124)
   x=28+cos(h)*k;y=125+sin(h)*k
   l(x,y,x+2+sin(j),y+1.4*cos(j*4),'ee9962' if j%2 else '491f18',.51,.9)
  V()
 inkSmile(495,738,1.16)
def crinkle(t,area=1):
 # 运动的光沿折线掠过
 for i in range(34):
  xx=296+(i*160.51)%365;yy=351+(i*147.73)%499
  g=.13+.19*F(t,30+(i%9)*.46,.69)
  bez(xx,yy,xx+6,yy+17*sin(i),xx+14,yy-12*cos(i),xx+39,yy+11*sin(i*31),'fff7d1',g*area,.84)
  l(xx,yy-2,xx+13,yy+7*cos(i*3),'754838',.22*area,.85)
