# 丹青试镜。面部按眼神、眉锋、颊线、发片和耳饰落笔。
ink='141530';hue='10122b';bk='0c1226';reed='065969'
black='170f23';flesh='ffce8d';red='e63323';gold='ffc840';cream='fff2b6'
def inked(a,fill=None,border=ink,w=1.8):
 if fill:path(a,fill)
 if border:path(a,border,1,w)
def petal61(x,y,k,th,q='e73522',center='ffce37'):
 push(x,y,k,th)
 for j in range(5):
  push(0,0,1,j*72)
  path('M0 0 C-12 -3 -8 -15 -2 -11 Q3 -17 6 -11 Q12 -5 0 0Z',q)
  ln(0,-1,1,-6,'ffe69a',.68,1.14);pop()
 ov(0,0,3.6,3.6,center)
 for j in range(5):
  u=1.25663*j
  ov(4.15*cos(u),4.15*sin(u),.97,.95,'fff5bc')
 pop()
def yan61(d,boy,turn,eye,dx,dy,glad,pain,tear):
 # 眼仁在上下睑内移动，笔锋末端轻轻挑出。
 push((36*d+turn*12),4+2*abs(turn),1,(-2-.6*glad-1.4*turn*d)*d)
 c.scale(d*(1-.105*turn*d),1)
 push(1,-21-pain*3.1-glad,1,26*pain+9*glad+1.72*d*turn)
 if boy:
  path('M-21 2 Q-21 -3 -15 -5 C-2 -10 13 -6 29 -13 Q23 -6 15 -5 L23 -4 Q-3 -4 -14 1 Q-18 3 -21 2',black)
 else:
  path('M-19 1 Q-19 -2 -15 -3 C-5 -9 10 -10 28 -6 Q5 -8 -10 -1 Q-17 4 -19 1',black)
 pop()
 eye=max(0,min(1,eye*(1-.23*glad)))
 x=-1.21+d*dx+turn*1.42*d
 y=.55+dy
 # 红眼线，青黑上睑，暗朱眼尾。闭眼使用独立笔势。
 if eye>.068:
  push(0,3.24*(1-eye));c.scale(1,eye)
  arc='M-21 6 C-13 -15 11 -17 23 -5 Q20 8 3 11 Q-9 13 -21 6Z'
  path('M-21 4 Q-10 -29 29 -9 Q19 0 4 2Z','f87655',.67)
  path(arc,'fffad5')
  c.save();c.clipPath(shape(arc),doAntiAlias=True)
  ov(x,y,10.93,13.31,'492025')
  ov(x-.5,y-1.65,9.5,11.8,'121123')
  path0=x+3*d
  ov(path0,y-4,2.48,2.72,'fffceb')
  ov(x-4*d,y+6.23,1.21,.99,'e8c88f')
  pop()
  path('M-22 8 C-19 -8 -4 -19 14 -12 Q26 -7 30 -14 Q28 -6 22 -5 C10 -12 -11 -14 -22 8Z',black)
  if not boy:path('M13 -10 Q25 -5 31 -9 Q27 -4 23 -4 L29 -4 Q21 2 14 -8Z',black)
  path('M-22 5 Q-4 19 18 4 Q-3 21 -22 5Z','952e29')
  pop()
 else:
  push(0,3);c.scale(1,(-1 if glad>.56 else 1))
  path('M-22 -1 Q0 12 19 1 L28 -6 Q26 1 19 4 Q-5 17 -22 -1Z',ink)
  pop()
 if tear>.001:
  v=2.9+eye*3.5
  path('M-18 7 Q-1 15 19 5 Q7 15 0 14 Q-11 13 -18 7Z','e5fcf6',tear)
  ov(12,10,5,2.26,'eafff5',tear)
 pop()
def bob61(t,boy,turn,wind):
 if boy:
  st='M-85 23 Q-109 -26 -95 -52 L-108 -43 Q-95 -78 -63 -84 L-82 -96 Q-52 -114 -17 -108 Q10 -145 43 -123 Q23 -124 18 -105 C53 -110 89 -82 108 -91 Q103 -80 92 -76 Q106 -52 97 -18 L84 21 L71 -28 Q38 -23 24 -57 Q20 -38 -6 -28 Q2 -39 1 -46 C-13 -19 -53 -13 -78 -30Z'
  inked(st,hue,bk,1.85)
  path('M-104 -48 Q-81 -85 -29 -79 L-55 -88 C-28 -90 12 -95 28 -114 C5 -75 -43 -74 -78 -62Z M21 -87 Q53 -90 88 -71 Q54 -84 48 -77 Q66 -75 81 -61 Q50 -78 24 -75Z','274467')
  path('M-67 -33 Q-26 -30 -3 -57 Q-25 -25 -67 -33 M28 -74 Q48 -41 78 -35 Q40 -35 28 -74','173754')
  path('M-81 -66 Q-51 -81 -22 -77 M59 -83 Q81 -78 91 -64','528398',.95,1)
  path('M-105 -47 Q-91 -72 -65 -82 M-74 -96 Q-52 -106 -39 -104 M48 -99 Q86 -82 106 -91','477f8e',.87,1.5)
  push(-7,-95,1,10*wind+3*sin(4*t))
  path('M-9 -1 Q-14 -32 5 -42 Q-2 -31 0 -19 Q12 -49 43 -38 Q15 -35 12 -8Z',hue)
  path('M4 -17 Q12 -40 32 -39 Q12 -35 4 -17','356e87')
  pop()
 else:
  st='M-92 19 Q-110 -41 -92 -79 Q-73 -122 -22 -122 C11 -132 61 -120 83 -91 Q106 -71 100 -9 L88 41 L76 -38 Q55 -29 32 -36 L24 -52 L24 -34 Q8 -29 -13 -32 L-16 -47 L-23 -30 Q-51 -24 -69 -35 L-71 -44 L-81 -29 L-85 24Z'
  inked(st,hue,bk,1.53)
  path('M-85 -75 Q-56 -121 -8 -110 Q-39 -106 -49 -91 Q-6 -109 28 -98 Q-3 -98 -21 -88 Q-12 -90 -5 -86 Q-47 -84 -76 -64 L-66 -77Z M42 -102 Q80 -96 90 -55 L75 -71 L76 -60 Q65 -94 42 -102Z','223f61')
  path('M-65 -83 Q-51 -101 -30 -106 M73 -82 Q83 -71 86 -50','5d8490',.79,1.21)
  path('M-18 -34 Q-13 -59 -16 -79 M24 -50 Q21 -74 15 -86 M-68 -43 Q-66 -61 -59 -69','345271',.88,1.04)
  for j in (0,1):
   push(-72+turn*7+j*3,-57+j*12,1,-25)
   path('M-19 -2 Q-26 1 -19 4 L18 3 Q28 0 19 -3Z',ink)
   path('M-20 -1 L18 -2 Q24 0 18 2 L-19 3 Q-23 0 -20 -1Z',gold)
   ln(-16,-.1,16,-1,'fff6ad',.96,1.09)
   ov(-19,1,3.54,3.54,'e77626');ov(-19,0,2.37,2.13,cream);pop()
def rouge(x,y,sx,sy,r,k=1):
 push(x,y,1,r);c.scale(sx,sy)
 g=s.GradientShader.MakeRadial((0,0),1,[col('f1543f',v*k) for v in (.86,.69,.54,.21,0)],[0,.16,.45,.79,1.])
 ov(0,0,1,1,g);pop()
def face61(t,boy=False,turn=0,dx=0,dy=0,joy=0,pain=0,eye=1,mouth=0,wet=0,trail=0,wind=0,tilt=0,nod=0):
 push(5.2*turn,-5.7+3*nod+.48*sin(t*2.21),1,tilt)
 if not boy:
  push(0,-3,1,wind*2.4)
  st='M-98 -45 Q-89 -113 -26 -110 Q35 -126 89 -76 Q107 -43 101 -4 Q107 65 128 65 Q110 83 71 80 Q-2 62 -63 79 Q-106 86 -129 71 Q-102 69 -98 -45Z'
  inked(st,hue,bk,2.01)
  for d in [-1,1]:
   push();c.scale(d,1)
   path('M91 -22 Q99 60 120 69 L102 76 Q89 45 91 -22 M90 37 Q95 67 97 75 L87 77Z','264664')
   path('M101 46 Q106 68 118 74','5e8690',.85,.92)
   pop()
  pop()
 for d in [-1,1]:
  push(d*84,14+1.5*turn*d,1,-d*11);c.scale(d,1)
  inked('M-3 -13 C11 -24 23 -5 10 13 Q5 22 -5 13Z','ffb376','6c2022',1.57)
  path('M0 -6 Q13 -15 10 0 Q8 -6 5 -6 Q2 -4 6 5 L1 9Z','bf4330');pop()
 face='M-85 -38 Q-53 -107 37 -89 Q95 -73 86 -4 C83 36 82 40 58 61 Q23 89 -3 87 Q-39 85 -65 54 Q-83 38 -85 -2Z'
 push(6.18*turn,0)
 inked(face,flesh,'5c2022',1.93)
 c.save();c.clipPath(shape(face),doAntiAlias=True)
 path('M-95 -48 L81 -78 L94 -38 L84 17 L70 -21 Q23 -34 -59 -24 L-76 -11 L-87 16Z','ffa760')
 path('M-79 25 C-59 75 -5 87 17 79 Q49 72 81 24 C62 119 -38 115 -79 25Z','fa9558')
 for d in [-1,1]:rouge(d*62+8*turn,29,28,19,-25*d,.91)
 pop()
 for d in [-1,1]:yan61(d,boy,turn,eye,dx,dy,joy,pain,wet)
 push(turn*14,1+nod*1.4);c.scale(-1 if turn<0 else 1,1)
 path('M-2 17 Q4 26 7 26 Q3 30 -3 28 Q2 28 3 26Z','bf3925')
 path('M-6 26 Q-3 25 -4 27 L-7 27Z','cc4431')
 pop()
 if not boy:ov(65+turn*4,26,1.56,1.51,'611526')
 push(turn*11,48+pain*3-joy*3,1,turn*6)
 w=(13+10*joy-3*pain)
 o=2+mouth*10
 p=s.Path().moveTo(-w,0).quadTo(-w*.39,3.5+joy*8-9*pain,-1,joy*5-4*pain).quadTo(6,joy*7-7*pain,w,-joy*2).quadTo(0,10+joy*10-9*pain+o+mouth*6,-w,0)
 if joy<.16:
  f=min(1.,pain*1.46)
  w=11+2*pain
  p=s.Path().moveTo(-w,1).quadTo(-2,-3-7*f-3*mouth,w,2).quadTo(0,5-7*f+15*mouth,-w,1)
 c.drawPath(p,paint('ce261f'))
 if mouth>.13 and joy>.16:
  c.save();c.clipPath(p,doAntiAlias=True)
  ov(0,1,19,4+joy*5+mouth*3,'80172a');ov(0,-2,16,2+joy*5,'fff4c2')
  pop()
 path('M-7 12 Q-2 15 5 11 Q3 15 -7 12','e45331',.24+.41*joy)
 pop()
 if wet>.01:
  u=trail
  px=-48+turn*9+10*u;py=14+57*u
  if u>.002:
   stroke(-48+turn*9,14,-49+turn*9,16+19*u,-48+turn*9,17+43*u,px,py,'4e8c98',.81*wet,4.5*u)
   stroke(-48+turn*9,14,-49+turn*9,16+19*u,-48+turn*9,17+43*u,px,py,'ecfff2',.94*wet,2.61*u)
  if u<.9999:tear61(px,py,.52+.21*u,wet)
  ov(47+turn*10,15,3.04,2.2,'f2fff1',wet*.94)
 pop()
 bob61(t,boy,turn,wind);pop()
def tear61(x,y,k,a=1):
 push(x,y,k)
 p='M0 -12 C-1 -5 -9 -3 -6 6 C-3 13 7 9 6 2 Q5 -2 0 -12Z'
 path(p,'47b8c2',a);path(p,'e7ffdf',a,1.52)
 path('M-3 -1 Q-6 2 -3 6 M-2 7 L0 7','ffffff',a,1.49);pop()
