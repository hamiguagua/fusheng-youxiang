# -*- coding: utf-8 -*-
# 从背影到纸面。采用原画底色和纸纹，头部是逐圈解析剔除背面的三维曲面。
from scipy.interpolate import PchipInterpolator
from contextlib import contextmanager
# 原画内颈根以上的中心、发髻宽和纵向半高，发式、起身时刻、时长、停住的朝向、倾斜、编号
L_SEATS=[
(216,784,24,25,'man',21.828,1.52,33, 8,7),
(135,817,35.0,35.0,'girl',21.285,1.44,36,6,4),
(244.5,828.4,39.8,40.4,'man',20.896,1.545,29,6.1,1),
( 96.6,881.5,65.2,65.5,'bun',21.630,1.655,31,8.6,0),
(210.0,980.4,66.6,66.9,'man',21.982,1.555,26,5.7,2)]
R_SEATS=[
(704,774,24,25,'man',23.770,1.36,34,5,18),
(767,794.8,29.3,30.8,'girl',23.938,1.48,31,4,15),
(627.5,816,33,35.7,'man',23.276,1.40,31,8.1,17),
(838.3,841,48.2,47.7,'hat',23.746,1.50,28,8.8,12),
(703.2,864.4,54.5,54.0,'man',23.349,1.623,30,8.4,11),
(854,1019.5,81.3,83.0,'bun',24.103,1.683,28,7.5,13)]

def progress(t,a,d):
 # Smooth velocity through profile with a long braking arc, constant angular speed in the middle.
 x=sat((t-a)/d)
 if x==0 or x==1:return x
 b=.254
 def ramp(v):return b*((v/b)**3-.5*(v/b)**4)/(1-b)
 if x<b:return ramp(x)
 if x>1-b:return 1-ramp(1-x)
 return (x-b*.5)/(1-b)
def darkhair():
 return lin(-65,-85,55,61,'352013','211712','100e0e','201510')
@contextmanager
def xy(x=0,y=0,sx=1,ang=0,sy=None):
 U(x,y,sx,ang,sy)
 try:yield
 finally:V()
def arcmoon(pathdata,dry=.6):
 p(pathdata,'291710',.94,2.6)
 p(pathdata,'d4883a',dry,1.)
def stroke(points,col,a,width):
 if a<.002:return
 p(s.Path.Polygon([(float(x),float(y)) for x,y in points],False),col,a,width)
def finehair():
 return pinShader(still('面向戏台.png').makeShader(s.TileMode.kMirror,s.TileMode.kMirror,linearSample))
@cache(8)
def globe_art(kind,variant):
 # The atlas runs over a complete turn and continues past the seam behind the head.
 global c
 save=c
 K=3;X=518;Y=120
 W=2*X*K;H=2*Y*K
 info=s.ImageInfo.Make(W,H,s.ColorType.kRGBA_8888_ColorType,s.AlphaType.kPremul_AlphaType)
 surf=s.Surface.MakeRenderTarget(gctx,s.Budgeted.kYes,info,4)
 c=surf.getCanvas()
 c.clear(0xff1d120f)
 U(X*K,Y*K,K)
 # index x=100*longitude, y=100*height
 rng=random.Random(277+variant)
 rect(-X,-Y,2*X,2*Y,lin(0,-115,0,120,'3d2518','150f0f','14100f','281b12','170e0d'))
 for j in range(-3,4):
  with xy(j*175-88,-120,(-1 if j%2 else 1),0,1):
   if j%2:c.translate(-175,0)
   c.drawImageRect(still('面向戏台.png'),s.Rect.MakeLTRB(361,874,555,1164),s.Rect.MakeLTRB(-.6,0,175.6,240),linearSample,paint('ffffff',.83))
 # Crown, parting, swept locks. Strokes are bound to the moving hair.
 rect(-X,-Y,2*X,2*Y,lin(0,-117,0,104,'cb7f33','55331b','1d150e','140f0e','0d0909'),.21)
 for j in range(620):
  target=mix(-X,X,rng.random())
  start=target*.83+15
  shade=['ac723a','090708','dda761','1a0c09','030202','eaa556','150f0f'][j%7]
  start+=8*sin(17*j)
  a=rng.uniform(.056,.218)
  k=rng.uniform(.29,1.33)
  onset=-119+rng.random()*19
  yend=88+rng.uniform(-9,27)
  dx=39.5*sin(target*pi/284)+19*cos(target*pi/200)
  bez(start,onset,start+13,-61,target+dx,-3,target,yend,shade,a,k)
 for i in range(90):
  x=rng.uniform(-410,500)
  y=rng.uniform(-95,100)
  bez(x,y,x+7,y+16,x+11,y+19,x+10,y+26,'cf8949',rng.uniform(.07,.21),rng.uniform(.3,.97))
 # The temples leave room for the rotating ear. Jaw narrows dynamically in the 3D section.
 contour='M-120 10 Q-113 -11 -100 -20 C-87 -41 -52 -48 -22 -54 Q8 -58 43 -54 C84 -48 102 -40 113 -11 L121 2 L130 46 Q127 82 117 108 L-115 112 Q-127 69 -125 35Z'
 if kind in ['bun','girl']:
  contour='M-124 6 C-109 -31 -44 -34 2 -64 Q29 -56 66 -43 Q107 -33 116 4 L130 31 L117 108 L-126 112 L-129 36Z'
 if kind=='hat':
  contour='M-125 -6 C-109 -39 -69 -49 -2 -54 Q102 -53 120 -10 L129 49 L118 112 L-134 112Z'
 p(contour,'33170f',1,6)
 p(contour,lin(-135,20,133,18,'5f2f18','a65a2d','c48141','814122','5c2a17'))
 clip(contour)
 rect(-140,34,284,89,lin(0,42,0,110,('622c15',0),'532615'),.93)
 for sd in [-1,1]:
  with xy(0,0,sd,0,1):
   bez(104,50,100,29,104,11,116,-14,'32170c',.75,3.4)
   for j in range(9):
    bez(70-j,-43,116-j,-19,104+j*.2,-5,115+j*1.15,15+10*sin(8.4*j),'29140c',.55,1+.47*sin(j))
 # Human-size fibre, vermilion blush, slightly arched black ink. This material is fixed to the skull.
 mask='M-111 23 C-102 0 -104 -28 -81 -36 Q-49 -46 -14 -51 Q35 -60 88 -38 Q108 -16 108 23 C110 44 124 61 143 111 L-145 111 C-112 70 -112 55 -111 23Z'
 if kind in ['bun','girl']:
  mask='M-112 28 Q-104 1 -92 -15 C-73 -35 -14 -40 1 -62 Q27 -48 61 -39 C94 -31 100 -8 101 22 L144 108 L-143 110Z'
 p(mask,'391811',1,2.83)
 p(mask,paperPaint(.266))
 clip(mask)
 rect(-139,-63,286,194,lin(-120,0,117,0,'81401d','c8783d','edbc7b','d08c49','8f461c'),.28)
 rect(-138,-66,278,180,lin(0,-60,0,95,('3f200e',.48),('331a0c',.085),('16130c',.01),('a6330e',.097)))
 fog(-9,34,84,84,'ffd696',.092)
 for sd in [-1,1]:
  with xy(0,0,sd,0,1):
   ex=40.8+variant*1.5
   o(ex,11.5,6.88,10.8,'271613',.994)
   o(ex-.5,11.5,5.6,10.3,'1b100d',.83)
   bez(17,-9,30,-23,55,-24,65,-12,'3b2011',1,2.14)
   bez(19,-10,32,-22,52,-23,65,-12,'4a2310',.85,1.27)
   o(55.6,38.4,17.2+variant*.8,13.9,'a43319',.94)
   o(55.6,38.4,17.6+variant*.6,14.3,'873011',.85,.91)
   for j in range(50):
    a=j*2.399;x=55.6+sin(a)*rng.random()*16;y=38.4+cos(a)*rng.random()*14
    l(x,y,x+rng.random()*2,y+1.2,'ffc275' if j%3==0 else '581a0b',.3,.6)
   for j in range(3):
    bez(65,-36+j*2,102,-19+j*3,93,1,105,14+j*5,'31150b',.39,1.5)
 with xy(0,56,.61+variant*.009,0,.47):
  inkSmile(0,0,1)
 V();V()
 if kind=='man':
  for i in range(34):
   start= -104+i*3.63+variant*21
   span=19+13*sin(i*.18+variant)
   way=-1 if variant==0 else 1
   end=start+way*span
   yy=-51+abs(end)*.18+4*sin(.46*i+.13*variant)+rng.uniform(-2,2)
   bez(start,-65,start+16*way,-57,end+4*way,-49,end,yy,'130d0b' if i%3 else '402111',.89,1.4)
   bez(start,-61,start+13*way,-56,end+6*way,-46,end+1,yy+4,'af6e34',.43,.51)
 for sd in [-1,1]:
  with xy(0,0,sd,0,1):
   for j in range(13):
    z=4.3*sin(j*9.3)
    bez(32+z,-55+z,85+z,-48,97+j,-12,106+j+2*sin(j),8+11*cos(j*5.7),'26150e',.65,.56+abs(cos(j)))
   for j in range(14):
    bez(14+j*-3,-85+j*.33,38+j*3,-58+j*.3,114+j,-29,148+j,2+j,'9f6434' if j%2 else 'e5a660',.164,1.1)
 V()
 assert c.getSaveCount()==1
 im=surf.makeImageSnapshot()
 c=save
 sh=pinShader(im.makeShader(s.TileMode.kClamp,s.TileMode.kClamp,linearSample))
 return sh,X,Y,K


# Each row is a horizontal section of the skull. Height, left/right radius,
# front/back radius, and distance from the cervical axis. Positive Z points to camera.
@cache(6)
def skull(kind):
 curves=np.array([
 [-104,.4,1,-11],[-103,13,15,-11],[-101,25,28,-10],[-96,40,49,-10],
 [-86,60,71,-9],[-67,81,91,-8],[-45,94,101,-6],[-17,100,105,-5],
 [3,99,104,-3],[14,97,101,-2],[28,94,96,1],[42,88,90,4],[58,79,83,9],
 [70,69,72,19],[79,57,59,28],[86,45,41,44],[94,31,24,59],
 [100,21,14,67],[103,12,8,70],[104,.3,.8,73]],float)
 if kind in ('girl','bun'):
  curves[:,1]*=1+.057*np.exp(-((curves[:,0]+21)/57)**2)
 if kind=='hat':curves[:,1]*=.974
 levels=np.concatenate([np.linspace(-104,-94,7,endpoint=False),np.linspace(-94,80,37,endpoint=False),np.linspace(80,105,14)])
 RX,RZ,Z=PchipInterpolator(curves[:,0],curves[:,1:])(levels).T
 th=np.linspace(-pi/2,pi/2,54)[None,:]
 return levels[:,None],RX[:,None],RZ[:,None],Z[:,None],th
def mkcolor(lum,warmer=0):
 h=np.clip(lum,0,1)
 r=np.uint32(h*254.99);g=np.uint32(h*254.99*(1-.084*warmer));b=np.uint32(h*254.99*(1-.157*warmer))
 return (0xff000000+r*65536+g*256+b).flatten().tolist()
def sculpt(t,kind,seed,angle,tilt,lamp):
 mat,xc,yc,f=globe_art(kind,int(seed%2))
 y,rx,rz,depth,theta=skull(kind)
 ca=cos(angle);sa=sin(angle)
 # Beneath the ear the back half of the mandible rounds into the nape.
 hide=E(.51,-.68,ca)
 depth=depth-.69*np.maximum(depth,0)*hide
 rz=rz+np.minimum(np.sqrt(np.maximum(0,104-y))*4.25,np.maximum(0,y-65)*.48)*hide
 # Project the visible half of each section. The two tangent points are solved,
 # so the far cheek and the second eye only enter the frame as they come around.
 phi=np.arctan2(rz*sa,rx*ca)
 lng=theta-phi
 tx=rx*np.sin(lng)
 tz=rz*np.cos(lng)+depth
 px=tx*ca+tz*sa
 pz=tz*ca-tx*sa
 # The nape and the ear occlude the far jaw when the head faces away.
 chin=(1-E(-.96,.046,ca))*.878*np.logaddexp(0,(y-72.5)/8)*8
 side=sa*sa*.029*(92-px)*np.clip((y-35)/53,0,1)
 py=y*cos(tilt)+pz*sin(tilt)-chin-side
 temple=sa*sa*3.85*np.exp(-((y-13)/36)**2)*np.maximum(0,np.sin(theta))**3
 px+=temple
 unit_x=np.sin(theta)
 unit_z=np.cos(theta)
 hair=np.clip((-y-49)/36,0,1)
 # A warm stage rim above the audience, a weak lamp on the paper.
 luma=lamp*(.87+.144*unit_z-.046*unit_x-.106*np.maximum(0,(y-57)/52)-.095*hair)
 luma+=.2*abs(unit_x)**5*hair
 col=mkcolor(luma,.62)
 xypos=np.stack((px,py),axis=-1).reshape(-1,2)
 tex=np.stack(((xc+100*lng)*f,(yc+y+0*lng)*f),axis=-1).reshape(-1,2)
 mesh(list(map(tuple,xypos.tolist())),list(map(tuple,tex.tolist())),col,triangles(len(y),theta.shape[1]),mat)
 # Edge in ink, highlights and hand-laid flyaway hairs on the warm side
 points=list(zip(px[:,0],py[:,0]))+list(zip(px[::-1,-1],py[::-1,-1]))
 stroke(points,'0e0a09',.96,2.75)
 stroke(points[1:30],'a46634',.61,1.2)
 stroke(points[-30:],'ffbb53',.72,1.86)
 stroke(points[-22:-6],'fff4af',.42,.84)
 stroke(points[1:17],'fbac4e',.79,1.34)
 # Undercut shadow of the jaw
 j=30
 stroke(list(zip(px[j:,-1],py[j:,-1])),'31170c',.87,1.8)
 for idx in range(5):
  r=idx*1.36
  bez(-75+r,-67,-51+r,-92,11+r+12*sa,-103,42+r,-91,'bb753e',.33,.73)
  bez(8+r,-98,53+r,-98,104+r,-63,100+r,-21,'ffaf53' if idx%2 else '190f0b',.39,.83)
  bez(-16+r,-100,-66+r,-95,-112+r,-45,-97+r,16,'e99e53',.33,.81)
def ear_at(a,pitch,sign):
 v=a+sign*1.344;cn=cos(v)
 if cn<-.30:return
 # thin cartilaginous edge at the silhouette, projected lobe close to lower temple
 x=96*sin(v)-sin(a)*.7
 z=97*cn-cos(a)*3.6
 y=23+z*sin(pitch)
 zscale=.38+.67*max(0,cn)
 width=E(-.30,.095,cn)*zscale
 if width<.025:return
 with xy(x,y,width,5+9*sin(v),.96):
  edge('M-7 -13 C-13 -23 -28 -15 -25 0 C-24 12 -16 26 -8 23 Q-1 23 0 18 Q-6 10 -2 3 Q-4 -4 -7 -13Z',lin(-33,-14,5,11,'ea9b4e','b2753b','734021'),'20100a',2.61)
  p('M-17 9 C-29 -10 -14 -19 -10 -7 Q-6 1 -10 5 L-13 2 Q-21 -1 -14 12Z','633215',.91)
  p('M-22 -6 Q-15 -21 -9 -6','f1b75e',.55,2.03)
  p('M-12 15 Q-8 19 -5 16','692c14',.92,1.73)
  bez(-9,-24,-3,-8,-6,4,1,17,'2e160d',.92,2.8)
  bez(-2,-33,6,-14,-3,-1,10,8,'170e0c',.65,1.11)
def plum(t,x,y,k,fall,seed,side=1):
 # embroidered slide follows the bun, drops with a small delay
 with xy(x,y,k*side,fall,k):
  for j in range(7):
   with xy(ang=360*j/7):
    o(1,-12,7.1,10.7,'29150c')
    o(1,-12,5.65,9.36,lin(-6,-13,7,-9,'653114','cf7830','6a3114'))
    o(-1,-13,2.7,6.5,'8c451a')
    bez(-4,-17,-3,-23,4,-23,5,-16,'ffe191',.77,1.93)
    l(1,-10,2,-15,'e0a152',.75,1.64)
  o(0,0,8,8,'3b1b0c')
  o(0,0,6.4,6.4,rad(-2,-2,9,'ffc659','be6322','52210c'))
  o(-1.8,-2.2,2.56,2.56,'fff0ac',.9)
def bunTie(t,a,turn,pose,seed,back):
 # The bun travels on the far hemisphere when the ear leads the head.
 x=-95*sin(a);z=-98*cos(a);y=43+cos(a)*7+5*turn
 if not back:
  # The rotating bun passes behind the skull progressively. No switch at 90 degrees.
  edge=x+12-107*cos(a)
  clip(s.Path().moveTo(-228,-124).lineTo(edge+18,-124).quadTo(edge-17,y,edge+24,146).lineTo(-228,146).close())
 with xy(x,y,1,-17*sin(a)):
  o(-1,5,51,51,'110c0c',.89)
  o(0,0,50,47,rad(12,12,66,'0b0b0c','181010','26180f','583218'))
  o(0,0,50,47,'120d09',.93,2.8)
  for j in range(22):
   v=-1+j/10.5
   bez(12*v,-42,68*v,-31,56*v,43,6*v,45,'d99952' if j%2 else '070607',.16,.86+.42*sin(j))
  bez(-50,-1,-54,-26,-25,-54,10,-46,'df8b3d',.6,1.53)
  bez(11,-46,34,-42,51,-27,47,-4,'935631',.68,1.67)
  for j in (-1,1):plum(t,j*20,-32+3*abs(j),.54,j*28,seed)
  plum(t,0,-31,.77,-4+8*sin(pose*pi),seed)
 if not back:V()
def hatfelt(t,a,turn):
 # A ring with a down-tilted brim. The crown and band move with the skull.
 with xy(0,-25-27*turn,1-.048*sin(pi*turn),0,1):
  depth=mix(53,20,turn)+3*sin(pi*turn)
  o(0,0,174,depth,'24160e')
  o(0,0,174,depth,'d2883e',.97,3.2)
  o(0,0,167,depth-4,lin(-163,-14,153,7,'492816','20140f','19110e','21150f','512812'))
  bez(-167,2,-138,depth,95,depth+9,162,5,'8f5228',.72,2.21)
  x=13*sin(a)
  z=f'M-103 -6 L{-87+x} -87 C{-76+x} -133 {73+x} -129 {88+x} -90 L104 -9 C98 22 -78 31 -103 -6Z'
  edge(z,lin(-114,-10,100,-47,'9f5927','472716','23150e','1a120e','130c0b','301e12'),'160f0e',2.89)
  clip(z)
  for j in range(49):
   v=j*3.2-82
   l(v+x,-94,v*1.29,-7,'f5ad5e',.07,.89)
  p('M-111 -47 Q-43 -6 109 -33 L114 -4 Q-43 26 -114 -17Z','48291b',.87)
  p('M-108 -44 Q-32 -7 104 -36','cc7632',.57,1.53)
  p('M-108 -27 Q-24 10 104 -19','120d0e',.83,2.41)
  V()
  bez(-102,-12,-91,-83,-94,-117,x+26,-114,'ffbd57',.74,2.12)
  bez(-159,-.36*depth,-151,-.51*depth,-119,-.71*depth,-100,-.76*depth,'ffd586',.84,2.3)
  p(f'M{-72+x} -99 Q{x} -78 {67+x} -99 Q{x} -118 {-72+x} -99Z','180e0d',.83)
  p(f'M{-78+x} -99 Q{x} -78 {72+x} -100','9f5826',.7,1.84)


def body(t,x,y,rx,ry,d,kind,seed,u,mid,tilt):
 # A very small twist in the cloth at the clavicle. Keep the ornate designs in register.
 yaw=1.06*u
 off=10*sin(yaw)
 if kind=='hat':off=off+2
 side=1 if d>0 else -1
 low={0:116,1:104,2:114,11:112,12:102,13:116}.get(seed,100)
 aa=E(.03,.99,u)
 sc=1-.068*aa
 # Torso's left and right flanks project to different screen widths
 if seed in (0,1,2,11,12,13):
  mat=handMaterial('面向戏台')
  n,m=9,19
  X=np.linspace(-1.,1.,m)[None,:]
  Y=np.linspace(0,1,n)[:,None]
  a0=(low+17+32*abs(X)**1.63)
  if seed==12:a0+=12
  yy=a0+Y*(193-a0)
  xx=X*(151 if seed==0 else 132)
  xx=xx+yy*0
  dx=-aa*(14+6*mid)*np.cos(pi*X*.5)**2*(1-Y)**2
  dy=aa*(13*X-7)*(.45+.55*np.cos(pi*X*.5))*(1-Y)**2
  pos=np.stack((xx+dx,yy+dy),axis=-1).reshape(-1,2)
  uv=np.stack((x+xx*(rx*d*.01),y+yy*(ry*.01)),axis=-1).reshape(-1,2)
  mesh(list(map(tuple,pos.tolist())),list(map(tuple,uv.tolist())),mkcolor(1-.19*aa*(1-Y)*np.maximum(0,X)),triangles(n,m),mat)
 # Replace the bright outline of the old neck down to the original collar.
 if seed in (0,1,2,11,12,13):
  p(f'M-101 3 Q-106 62 -76 {low+12} Q-10 {low-6} 78 {low+14} Q110 61 99 -4Z',lin(-98,49,83,15,'16110f','110e0b','281911','17110e'))
 with xy(-4*u,0,1,0,(low+2)/100):
  # A separate nape, disappearing into the collar
  edge('M-58 22 Q-39 68 -50 98 Q-21 94 48 101 L54 41Z',lin(-56,103,50,62,'653517','b16e36','7c3d20','391c11'),'20100b',2.1)
  p('M-59 48 Q-47 76 -44 85 Q-9 109 42 98 L55 49Z',lin(-46,78,45,69,'2c170f','371a0d','160f0a'),.57)
  bez(-33+7*aa,62,-24,86,-29,94,-17-9*aa,99,'61301a',.84,2.6)
  bez(-49,54,-44,72,-48,91,-50,96,'d69c5d',.55,1.47)
 # Restrained collar overlapping the neck. Ivory light on the hem closest to stage.
 with xy(-4*aa,low,sc*1.08,4*aa,1.12):
  shp='M-66 27 Q-56 13 -53 -1 Q-46 -10 1 -11 Q39 -11 52 1 L63 28 Q6 8 -66 27Z'
  edge(shp,lin(-53,0,53,10,'784224','372217','27170f','1d130f','30190e'),'140d0a',2.26)
  p('M-56 12 Q-52 -2 -39 -5 Q9 -19 47 0','ee9c4e',.62,1.7)
  bez(-65,27,-41,17,19,8,62,28,'b57235',.84,1.88)
  if kind=='bun':
   for i in range(4):
    with xy(-37+23*i-8*u,3+.0038*(i*23-35)**2,.24):
     for j in range(4):
      with xy(ang=j*90):
       p('M0 -4 Q-19 -12 0 -28 Q18 -12 0 -4Z','ae622a',.83,4.1)
     o(0,0,4,5,'efad55')
def turnone(t,seat,d):
 x,y,rx,ry,kind,a,duration,final,lean,seed=seat
 u=progress(t,a,duration)
 shoulder=progress(t,a-.064,duration*1.097)
 tilt=sin(pi*u)
 # An initial tiny nod and a slower settling motion; no duplicate hold-frames.
 rebound=(1-cos(2*pi*u))*sin((u-.02)*pi*1.64)
 endtime=t-a-duration
 after=0 if endtime<=0 else (endtime*exp(-5.2*endtime)*sin(10.4*endtime)*11.5)
 z=pi-(pi-radians(final))*u
 z+=radians(-1.1*F(u,.933,.075)+.37*after)
 bob=.84*sin(2.8*t+seed*2.619)
 roll=lean*u-2.1*tilt+.38*bob
 pitch=radians(-4.3+3.8*tilt+2.9*rebound-1.55*u+.7*bob)
 with xy(x,y,d*.01*rx,0,.01*ry):
  # A seated silhouette beneath the moving head prevents the old rear outline shining through.
  o(0,-1,103,102,'140e0c')
  p('M-97 21 Q-98 72 -72 82 L-59 110 L61 109 Q86 78 99 23Z','130f0c')
  if kind=='bun':
   p('M-101 18 Q-96 79 -58 91 L-50 105 L50 105 L74 79 L99 26Z','140e0d')
  if seed==12:
   o(0,-24,190,72,'160f0c')
   p('M-175 -46 Q-203 -3 -126 27 Q-59 49 106 25 L182 0 L179 -47 L-153 -50Z','160f0c')
   # Deep shadow behind the brim as the crown tilts up.
   fog(0,-20,194,94,'17100d',.71)
   p('M-113 -20 L-91 -145 Q-9 -171 91 -141 L117 -18Z','170e0c')
  body(t,x,y,rx,ry,d,kind,seed,shoulder,tilt,roll)
  cx=(6.9*shoulder+6.1*tilt+2.0*rebound+1.35*after)
  cy=(-.85+6*tilt-3.5*u+.8*bob+1.1*after)
  if kind=='hat':cy+=1.5
  with xy(cx,cy,1.013,roll,1.018):
   if kind=='bun':bunTie(t,z,u,shoulder,seed,True)
   sculpt(t,kind,seed,z,pitch,.96 if rx>35 else .85)
   ear_at(z,pitch,-1)
   if kind=='bun':
    bunTie(t,z,u,shoulder,seed,False)
    # a second side spray swings around the temple, disappearing behind the hair
    q=z-1.86
    with xy(94*sin(q),-20-13*u+4*tilt,1,0-68*u):
     for j in range(3):plum(t,5+j*8,-14+j*9,.51+.116*cos(2*j),-5+j*29,seed,.35+.65*cos(q))
   if kind=='hat':hatfelt(t,z,u)
def askance(t):
 left=t<23.63
 a=E(21,23.64,t) if left else E(23.61,26.01,t)
 X=220-41*a if left else 741+13*a
 Y=795+69*a if left else 820+28*a
 z=2.41+.29*a if left else 2.66-.081*a
 layout('面向戏台',X,Y,z)
 source('面向戏台')
 settling(t)
 opera(t,469,731,.487)
 for seat in L_SEATS if left else R_SEATS:turnone(t,seat,1 if left else -1)
 clip(BACKBOB);source('面向戏台');V()
 rect(0,390,941,965,lin(300,462,311,1260,'1a1010',('1a0f14',0),'170c14'),.26)
 V()
 flecks(t,49,.53)
