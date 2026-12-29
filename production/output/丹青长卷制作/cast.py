# 延续丹青版线色。z、h 是余照与梁衡，g、b 是更年幼的孩子。肩、肘、腕与手掌共用挂点。
from math import pi
def smoothX(u):return E(0,1,u)
def T(x,y,k=1,th=0):push(x,y,k,th)
def back():pop()
def boxX(x,y,w,h,hue,edge=ink,r=2,wd=2):
 rect(x-w/2,y-h/2,w,h,hue,1,r)
 if edge:c.drawRoundRect(s.Rect.MakeXYWH(x-w/2,y-h/2,w,h),r,r,paint(edge,1,wd))
def writeX(q,x,y,n=24,color='45212a',brush=False,a=1):
 if q:label(str(q),x,y,n,color,a,1,'STXINGKA' if brush else 'STKAITI',False)
def stepX(t):return .37*sin(t*1.84)+.18*cos(2.64*t)
def timepiece(x,y,k,a=0,h=0,bare=False):
 push(x,y,k,a)
 if not bare:
  for sign in (-1,1):
   push();c.scale(1,sign)
   boxX(0,81,49,119,'74341d','411b23',9)
   rect(-18,38,9,95,'9a4c24')
   for i in range(9):
    ln(-21,50+i*10,-21,56+i*10,'f9be69',.8,1.42);ln(21,50+i*10,21,56+i*10,'f9be69',.8,1.4)
   pop()
 rect(42,-8,14,16,'c9843e',1,3)
 for r,q in [(49,'3d1c20'),(47,'efaf42'),(44,'83421c'),(42,'ffde87'),(39,'f9dea4')]:ov(0,0,r,r,q)
 for j in range(12):
  push(0,0,1,30*j);ln(0,-37,0,-30 if j%3==0 else -34,'752817',1,2.4);pop()
 for i,a0 in enumerate((h*30+60,h*360+12)):
  push(0,0,1,a0);ln(0,4,0,-21-11*i,'15223b',1,3.4-1.4*i);pop()
 ov(0,0,3.7,3.7,'b42b1c');path('M-37 -18 Q-20 -46 20 -35 L12 -32 Q-11 -42 -37 -18Z','fffce4');pop()
def shadeAge(boy,age,turn):
 if age==3 and not boy and not (N==190 and J>=4):
  for x,y in [(-44,23),(-50,19),(-42,17),(38,17),(44,22),(51,18)]:
   ov(x+9*turn,y,1.55,1.35,'c34930')
 if age>=4:
  for d in (-1,1):
   push(turn*6);c.scale(d,1)
   path('M68 30 Q67 52 41 66 L50 66 Q70 54 77 27Z','ca572b',.23)
   if age>=5:
    path('M35 23 Q46 29 58 21 M58 13 L66 15','a85439',.61,1.22)
    path('M20 36 Q29 39 31 51','bf5224',.61,1.16)
   pop()
 if age<5:return
 if age>=6:
  for d in (-1,1):
   push();c.scale(d,1)
   path('M75 -34 Q86 -13 85 4 Q98 -27 91 -54 Q94 -24 88 -19 Q88 -51 64 -62 L79 -43 L69 -47Z','678794' if age==6 else 'a8c4bf')
   if age>=7:
    path('M90 -46 Q75 -81 37 -92 Q50 -98 62 -88 L51 -94 Q84 -86 95 -63 L83 -70Z','a6bcb3')
    path('M87 -55 Q84 -74 53 -88 M81 -43 L83 -21','ffefba',.76,1.62)
    path('M33 33 Q51 36 60 29 M57 12 L71 16 M29 52 Q38 59 36 66','9b421f',.75,1.22)
   pop()
 if age>=7:
  path('M-32 -23 Q-8 -19 18 -24 M-14 -18 Q8 -16 23 -19','a45032',.74,1.13)
  if boy:
   for d in [-1,1]:
    push(9*turn,0);c.scale(d,1)
    path('M0 36 Q11 30 30 42 Q15 39 9 44 L12 40 L1 42Z','787772')
    path('M3 37 L11 36 L21 39','fffac9',.71,1.42);pop()
    ov(36*d+11*turn,6,28,21,'fff6cd',.066)
    ov(36*d+11*turn,6,28,21,'463038',1,2)
   ln(-9+11*turn,3,9+11*turn,3,'463038',1,2)
 if age>=8:
  path('M-70 -78 Q-36 -111 18 -93 L-2 -92 Q20 -88 31 -66 Q6 -89 -28 -83 L-19 -89 L-52 -83Z M-24 -58 Q-60 -50 -79 -28 Q-68 -56 -24 -58Z','dce1c2')
  for d in (-1,1):
   push();c.scale(d,1)
   path('M78 -54 Q83 -59 77 -77 Q97 -65 88 5 L80 -15Z','e6e5be')
   path('M20 36 Q37 44 39 62 M64 2 L77 2 M57 19 L66 21','8f462c',.71,1.34)
   pop()
def agedHead(t,boy,age,turn,joy,pain,look,dx,angle,eye,mouth,wet=0):
 global hue,flesh,ageTagX
 ageTagX=age
 h0=hue;f0=flesh
 hue=['10122b','10122b','10122b','10122b','10152d','15203b','1d2d42','39465c','64737b'][age]
 if age>=6:flesh='fac587'
 push(0,0,1,angle)
 if age>=3:c.scale(1-.023*min(5,age-2),1.058+.032*min(4,age-3))
 face61(t,boy,turn,dx,look,joy,pain,eye,mouth,wet,gl(t%4,.05,3,.64)*.87,.22*sin(t*1.8),0,0)
 push(turn*5.2,-5.7+.48*sin(t*2.21))
 shadeAge(boy,age,turn);pop()
 if not boy and age>=6:
  for sign in (-1,1):
   ov(sign*86+turn*5,24,4.7,5.4,'ffc133');ov(sign*86+turn*5,31,3.71,6.4,'36bc99')
 pop()
 hue=h0;flesh=f0;ageTagX=1
def grownCoat(t,boy,age):
 d=5 if boy else 6
 co=clothMain[d];edge=clothDeep[d]
 inked('M-114 130 Q-113 92 -43 75 L-32 53 L35 57 L47 74 Q108 91 114 128 L98 215 L119 357 Q30 375 -118 357 L-97 214Z',co)
 path('M-108 122 Q-102 203 -26 180 Q-73 202 -77 192 L-72 297 L-62 278 L-57 341 L-110 353 L-92 217Z M96 154 Q75 197 79 269 L90 252 L111 350 L90 351 L67 256Z',edge)
 path('M-97 105 Q-75 80 -40 80 Q-77 93 -86 107 L-77 107 Q-89 112 -99 125Z',clothLit[d])
 inked('M-23 47 L-30 86 L-6 143 L33 90 L25 49Z','ed914c')
 if age==3:
  inked('M-56 66 L-20 85 L0 122 L25 86 L48 65 L79 87 L40 183 L-3 149 L-48 178 L-85 95Z','f5e5b4')
  path('M-63 88 L-41 149 L1 130 L43 152 L63 93 M-70 92 L-45 157 L1 136 L48 160 L70 93',edge,1,3.77)
  if boy:
   inked('M-19 131 L17 129 L7 154 L17 217 L0 236 L-19 215 L-8 153Z','c14326')
   path('M-43 243 L26 238 L23 285 L-16 299 L-41 285Z',edge)
   ln(-42,249,24,244,'cfe5c1',1,2.2)
   return
 if boy:
  inked('M-41 83 L-27 69 L-1 94 L28 65 L49 83 L2 171Z','f7d48f')
  inked('M-42 77 L-6 161 L-16 188 L-73 104 L-49 101 L-59 93Z',edge)
  inked('M42 72 L70 91 L48 98 L72 108 L-22 222 L-18 178Z',edge)
  path('M-54 90 L-39 100 L-61 105 L-14 181 M50 85 L59 91 L36 96 L59 108 L-17 209 L-16 355','f5d796',.92,1.95)
  if age in (5,6):inked('M-11 100 L0 90 L13 104 L6 118 L8 151 L0 166 L-9 145 L-5 117Z','a64324')
  for j in range(4):ov(-4,220+j*36,5,5,'e6a243');ov(-3,218+j*36,2,2,'ffe9aa')
  path('M30 175 L84 172 L79 223 L59 232 L31 224Z',edge)
  ln(33,179,79,177,'f5bb55',1,3)
  if age>=7:
   for x in (29,44,55):ln(x,271,x+9,306,'73948b',.5,1.5)
 else:
  inked('M-45 81 L15 151 L56 98 L57 348 L50 348 L48 128 L14 167 L-55 94Z',edge)
  if age in (4,5):path('M-118 346 Q-20 363 108 345 L108 354 Q-10 373 -114 355Z','c89240')
  for i in range(4):frog4(51,186+i*43,.89,False)
  for x,y,z0 in [(-72,297,.43),(-62,269,.57),(-38,305,.45),(-19,289,.76),(-40,249,.4)]:
   petal61(x,y,z0,17+x,'43a895','e6c473')
  inked('M-58 78 Q-22 94 54 74 L62 103 Q41 123 -13 124 Q-43 124 -60 100Z','bc2720' if age<7 else '95312b')
  push(-21,109,1,4*sin(t*2.39))
  inked('M1 0 Q-50 21 -35 114 L-54 142 Q-24 138 -7 116 L-16 140 Q10 102 -1 83 Q-8 46 17 7Z','e63a22' if age<7 else 'b84939')
  path('M-4 11 Q-25 33 -24 84 Q-34 46 -4 11 M-41 128 L-24 124 L-15 116','862028');pop()
  petal61(-22,108,.84,1,'ff981f')
clothMain.extend(['245272','08666b']);clothDeep.extend(['113148','093f50']);clothLit.extend(['488590','25908a']);clothLine.extend(['eabc71','76b88b'])
def starPlayer(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
 if person=='p':person=lead
 if person=='o':person='h' if lead=='z' else 'z'
 if person in ('f','m','a','s'):
  if person=='s':bigSister(t,x,y,k,max(0,emotion),max(0,-emotion),turn,0,tilt);return
  if person!='a' and y+k*363<957:
   push(x,y,k,tilt+1.2*sin(t*2.11))
   if person=='m':
    inked('M-134 286 L125 286 L166 640 Q0 671 -175 637Z','9c2926')
   for d0 in (-1,1):
    push(d0*69,317,1,-tilt*.65)
    boxX(0,179,91,357,'1b354d','12192d',6)
    shoe(0,346,1.2,-6,True);pop()
   pop()
  older4(t,{'f':1,'m':2,'a':0}[person],x,y,k,tilt,talk,person=='f',closed,down,max(0,-emotion),max(0,emotion));return
 if age is None:age=1 if person in 'gb' else Y
 boy=person in ('h','b','j');d=(5 if boy else 6) if age>=3 else int(boy)
 v=.58+.42*sin(2*t);joy=max(0,emotion);pain=max(0,-emotion)
 pace=t*6.86;rise=-abs(sin(pace))*6*step;poseV=motion
 push(x,y+rise+2.38*sin(t*2.21)*k,k)
 h=392 if age==1 else 440 if age==2 else 633 if age==3 else 678
 ov(0,h,116,17,'351824',.23)
 if age<=2:
  push(0,221);c.scale(1,(h-221)/171);c.translate(0,-221)
  kidLegs5(t,boy,pace,step,False);pop()
 else:
  for sign in (-1,1):
   u=sin(pace)*sign*step
   push(51*sign,310,1,-3*sign+4*u)
   c.scale(sign,(h-310-26*max(0,u))/360)
   inked('M-47 0 L45 0 L47 166 L31 322 L-36 325 L-46 147Z','233a52')
   path('M-46 31 L-6 94 L-18 188 L-30 145 L-16 322 L-37 323Z M28 122 L19 250 L10 220Z','14233a')
   inked('M-37 315 L27 315 L40 329 Q84 339 77 359 L-37 359Z','12172a')
   ln(-36,350,73,350,'ffdb96',1,5);pop()
 adult=age>=3
 def forearm(sign):
  v=poseV;n=1 if sign>0 else -1
  sx=n*(86 if adult else 66);sy=124 if adult else 113
  length=1.35 if adult else 1
  elbow=(n*(112 if adult else 103),sy+83*length)
  wrist=(n*(125 if adult else 101),sy+(148+13*step*sin(pace)*n)*length)
  rot=178-6*n;curl=.46;spread=.16
  if pose in ('heart','fear','chin','pin','wave','hand','both','hold','palm','point','watch') and (sign==-1 or pose in ('fear','both','hold')):
   tx,ty,a0={'heart':(-33,185,52),'chin':(-49,126,19),'pin':(-108,5,11),'fear':(n*48,176,-n*26),'wave':(-168,49,-21),'both':(n*146,103,n*22),'hand':(-156,72,-12),'palm':(-66,187,70),'point':(-135,161,-63),'watch':(-25,171,92),'hold':(n*54,195,-n*54)}[pose]
   if adult and ty>100:ty+=24
   wrist=(L(wrist[0],tx,v),L(wrist[1],ty,v))
   elbow=(L(elbow[0],n*max(112,abs(tx)+11),v),L(elbow[1],(sy+ty)/2+(64 if adult else 55),v))
   rot=L(rot,a0 if n<0 else 360+a0,v)
   curl=L(.44,.16 if pose!='hold' else .59,v);spread=L(.16,.42 if pose in ('hand','wave','both') else .09,v)
  wa=.52 if adult else .442
  flatArm((sx,sy),((sx+elbow[0])/2+n*8,sy+15),elbow,33 if adult else 26,27 if adult else 21,d,False)
  flatArm(elbow,((elbow[0]+wrist[0])/2+n*7,(elbow[1]+wrist[1])/2+9),wrist,26 if adult else 21,20 if adult else 17,d,not boy)
  hand4(t,*wrist,wa,rot,-n,curl,spread,pose=='point' and n<0,adult)
  piping(*wrist,wa,rot,d)
  if boy and n==-1 and U>=9 and person!='b':
   push(*wrist,wa,rot);timepiece(0,18,.42,90,t/55);pop()
 if adult:grownCoat(t,boy,age)
 else:coat61(t,boy,.67*sin(1.57*t))
 for sign in (1,-1):
  if not (pose in ('pin','chin') and sign==-1):forearm(sign)
 eye=blip(t%8,.51+I*.16,3.71,4.13,6.74)*(1-closed)
 agedHead(t,boy,age,turn,joy,pain,down,turn*4.06,tilt+.84*sin(t*1.73),eye,talk,tears)
 if person=='j':
  push(0,-6,1,tilt)
  inked('M-103 -45 Q-90 -136 4 -127 Q101 -137 105 -44 L89 -38 L74 -47 Q-43 -62 -103 -45Z','264d54')
  path('M-99 -50 Q-26 -74 110 -50 L138 -33 Q41 -47 -105 -34Z','cf6329')
  starpaper(12,-83,19,5);pop()
 if person=='r':
  push(0,-4,1,tilt)
  ov(-68,-50,31,24,hue)
  petal61(-71,-55,2.1,18,'eee3aa','e4a636')
  for rr in (-1,1):
   ov(rr*98,74,23,55,hue)
   ov(rr*98,26,15,9,'f59835')
  pop()
 if person=='g' and N not in (62,92):
  push(5.2*turn,-5.7,1,tilt+.84*sin(t*1.73));ov(-71+turn*7,-51,28,24,hue);petal61(-70+turn*7,-52,1.75,-9,'e73529','ffd853')
  for j in (-1,1):
   push(96*j,31,1,7*sin(3*t))
   ov(0,38,18,37,hue);ov(0,8,16,9,red);ov(1,7,6,6,gold);pop()
  pop()
 if pose in ('pin','chin'):forearm(-1)
 pop()
baseEyeX=yan61
ageTagX=1
def yan61(d,boy,turn,eye,dx,dy,glad,pain,tear):
 if ageTagX<3:return baseEyeX(d,boy,turn,eye,dx,dy,glad,pain,tear)
 size=max(.79,.97-.05*(ageTagX-3))
 xx=36*d+turn*12
 push(xx,3,1,-d*min(3,ageTagX-2))
 c.scale(.96 if ageTagX<4 else .91,size*(.85 if ageTagX>=5 else 1))
 c.translate(-xx,-4)
 baseEyeX(d,boy,turn,eye,dx,dy,glad,pain,tear)
 pop()
