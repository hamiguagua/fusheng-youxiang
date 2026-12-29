"""酒桌特写。将杯、握杯的手、表和衣袖作为同一骨架，独立计算水平液面、碰杯与接触位置。"""
oldDinnerPlate=dinnerX
oldCrowdTable=socialShot
oldSipCup=jarCup
def porcelain(t,k=0,rot=0):
 # 0 陶瓷酒杯，1 白水，2 木匠的搪瓷缸
 tea=k==2
 if tea:
  for w,colr in [(15,'291916'),(13,'356965'),(7.7,'a7b9a0'),(4,'ece3b7')]:
   stroke(41,-43,91,-45,84,24,43,26,colr,1,w)
 body='M-55 -67 Q-52 -28 -43 55 Q-41 70 0 69 Q42 70 43 55 Q51 -5 55 -67Z'
 inked(body,rainbow(-54,0,55,0,'764733','bd8854','e5c78b','f8e7bc','edd3a0','a06e42','795642','d2b882'),'321a18',1.3)
 c.save();c.clipPath(shape(body),doAntiAlias=True)
 path('M-54 -55 C-27 -40 36 -47 55 -63 L52 -50 C27 -33 -37 -35 -54 -48Z','733c23',.26)
 for y in [43,47,55]:
  stroke(-45,y,-39,y+8,37,y+9,45,y,'7c452b',.89,1 if y==47 else .7)
 seam=('163732','305a54','48847d','32594f','193739','3b5748') if tea else ('441515','7f281a','ba4325','a3351d','632118','391b16')
 path('M-54 -37 Q-5 -17 53 -37 L52 22 Q0 41 -53 22Z',rainbow(-51,0,53,0,*seam))
 for y in [-38,-34,18,23]:
  stroke(-55,y,-29,y+12,20,y+14,53,y,'eabb5d',.86,1.14)
 for i in (-1,1):
  push(0,0,1,0);c.scale(i,1)
  stroke(2,0,25,14,24,-16,57,-11,'f4c062',.87,.84)
  for x,h in [(16,6),(23,3),(29,-2),(34,-8),(41,-7),(48,-10)]:
   push(x,h,.63,34*(x%3));path('M0 0 Q-11 1 -13 -6 Q-7 -8 0 0Z','e1a64b',.72);pop()
  pop()
 petal61(-2,1,1.14,3,'f2c773','ad4622')
 path('M-31 -64 L-19 -63 L-19 54 L-24 54Z','fff3b3',.13)
 stroke(-34,-51,-32,-22,-32,22,-26,54,'fff7d3',.44,1.23)
 c.restore()
 ov(0,-67,55.9,16.5,'301517');ov(0,-67.4,55.3,15.6,'2c5554' if tea else 'd79445')
 ov(0,-67.6,53.9,14.95,rainbow(-45,0,43,0,'db9550','fcf5d5','dfb779','fff6cd','ad905b'))
 ov(0,-67,50.6,12.6,rainbow(-45,0,43,0,'974d21','562a17','a77342','c39353'))
 c.save();c.clipPath(s.Path().addOval(s.Rect.MakeXYWH(-50.4,-79.6,100.8,25.3)),doAntiAlias=True)
 push(0,-64.4+.49*sin(t*6.11),1,-rot*.61+.58*sin(t*3.5))
 water=('4f6c64','899780','beab70','aeae8c') if k else ('522616','8c4421','bd6a26','d68436')
 ov(0,1.6,53,11.95,rainbow(-49,0,48,0,*water))
 for u in [0,18]:
  q=sin(3.9*t+.16*u)
  stroke(-37+u,-4,-30+u,-7+q,-19+u,-6+q,-9+u,-6,'fff1b4',.7,.65+.23*q)
 ov(24,4,7,1,'fff1bd',.61);ov(33,2,1.3,.86,'fff5d7')
 pop();c.restore()
 stroke(-48,-62,-32,-53,-1,-51,14,-53.5,'fff4c9',.86,1.2)
def sleeveTo(w,x,y,tilt,d,watch=False):
 push(x,y,w,tilt)
 flatArm((4,719),(9,212),(0,6),82,32,d)
 piping(0,-.9,.88,0,d)
 if watch:
  c.save();c.clipRect(s.Rect.MakeXYWH(-36,23,72,72))
  timepiece(0,58,.551,90,T0/48)
  rect(-36,22,72,5,'150d0a',.29,1)
  c.restore()
 pop()
# 手背各自的指关节环绕杯壁，有独立的宽度、收束角和指尖阴影
def knuckle(t,x,y,h,length,a,m,index,pressing=False):
 push(x,y,1,a)
 c.scale(length/66.,h/16.)
 line='M0 -8 C-7 -9 -12 -9 -16 -8 Q-24 -10 -34 -7 Q-40 -6 -44 -7 Q-50 -8 -59 -6 C-68 -5 -68 5 -60 7 Q-50 8 -44 8 Q-31 9 -17 9 L0 10Z'
 push(-.6,2+m*.45)
 path(line,'22100b',.46)
 pop()
 path(line,rainbow(0,-8,0,9,'874321','d4925a','efb77e','ce8750','bd7040','6c2e1e'))
 path('M-18 -8 Q-23 -8 -19 9 L5 12 L8 -4Z',rainbow(-20,0,6,0,('c88248',0),('d5925c',.55),('dc9b63',.86)))
 stroke(-6,-8,-14,-9,-21,-8,-34,-7,'642c1c',.88,.82)
 stroke(-46,-6.4,-71,-11,-71,10,-55,7.3,'562218',.84,.91)
 stroke(-58,6.9,-44,7.3,-16,10,-2,9,'49211a',.76,.84)
 path('M-63 -1 Q-60 -6 -52 -5 Q-47 -5 -48 1 Q-49 4 -55 5 Q-63 5 -63 -1Z',rainbow(-59,-6,-54,5,'f7c58d','ca7751','e3a176','c17b5c'),.98)
 stroke(-62,-2,-64,3,-57,5,-53,4.5,'913e2c',.68,.8)
 stroke(-62,-2,-61,-4,-57,-5,-53,-4.7,'ffe7b9',.76,.86)
 stroke(-49,-3,-48,-2,-48,2,-51,3,'f2c08f',.69,.67)
 for z in [-42,-21]:
  for j in range(3):
   o=z+j*1.72
   stroke(o,-5+j,o+1,-4,o+2,0,o-1,4-j,'783821',.51,.53)
  stroke(z+7,-4,z+10,-6,z+14,-6,z+16,-5,'ffe3a1',.53,.93)
 if index==0:stroke(-40,-6,-27,-9,-17,-9,-5,-8,'ffe3a7',.66,.88)
 pop()
def holdAtRim(t,x,y,tilt,side,china=False,water=False,bottle=False):
 # 杯的轮廓和手在同一局部坐标系内，掌心朝杯，拇指藏在后方
 push(x,y,1.21,tilt);c.scale(side,1)
 if bottle:
  c.scale(1.14,1.14)
 grip=.47+.23*sin(t*2.3)+.1*cos(t*3.2)
 cloth=6 if bottle else 5
 angle=-91-(tilt*.42 if bottle else 0)
 sleeveTo(1.,88,14,angle,cloth,side<0)
 base0='M92 -11 Q65 -25 52 -32 Q32 -49 6 -39 Q-1 -33 12 -30 Q37 -29 34 -8 L39 32 Q54 54 87 38Z'
 inked(base0,rainbow(44,-35,50,44,'5e2918','e4a26d','a85b33','613523'),'40221b',1.2)
 if bottle:potteryBottle()
 else:porcelain(t,2 if china else int(water),tilt*side)
 palm='M92 -11 C72 -19 63 -27 50 -28 L35 -27 Q25 -14 29 0 L36 34 Q44 47 63 47 L92 40Z'
 path(palm,rainbow(45,-29,60,48,'6b331c','d08b56','e6a167','b87440','9d552e','623220'))
 stroke(93,-9,79,-15,66,-28,48,-28,'4b2319',.91,1.3)
 stroke(43,42,51,52,65,48,89,40,'452014',.85,1.2)
 for i,(x0,y0,w,ln0,a) in enumerate([(52,-19.8,18.1,57,1.9),(54,-1.9,18.9,66,-.24),(54,15.1,17.5,62,-2.28),(53,30,14.7,51,-4.74)]):
  knuckle(t,x0,y0,w,ln0+1.28*grip,a+.49*sin(2*t+i),grip,i)
  stroke(x0+1,y0-6,x0+6,y0-9,x0+18,y0-1,x0+30,7+i*6,'722c1b',.36,.84)
  stroke(x0-2,y0-4,x0+5,y0-6,x0+13,y0-2,x0+28,6+i*6,'fed28f',.42,1.44)
 push(88,14,1,angle);piping(0,-.02,.91,0,cloth);pop()
 pop()
def sealRim(t,x,y,k,arrive=1,tree=0,man=False):
 push(x-121*(1-arrive),y-(1-arrive)*57,k,(-15+sin(t*2)*1.3)*(1-arrive))
 c.scale(-1,1)
 # 按下时在瓷面留下窄窄一道阴影
 ov(1,-60,52,9,'341c14',.41*arrive)
 sleeveTo(.91,71,-81,-91,5 if man else 6,man)
 palm='M74 -98 C46 -100 26 -111 7 -110 Q-13 -110 -19 -103 L-5 -70 Q-3 -60 19 -57 Q34 -56 47 -65 L72 -64Z'
 inked(palm,rainbow(22,-109,18,-55,'d18b53','e8ae74','cf8653','c57840','8f4227','674026'),'491f17',1)
 # 远指比近指短，整个手掌压在杯沿上
 for n,(x0,y0,L,H,ang) in enumerate([(9,-102,50,13,1.8),(16,-92,74,14,.2),(12,-81,73,14,-.91),(13,-70.2,67,13,-1.4)]):
  knuckle(t,x0,y0,H,L,ang-.87*(1-arrive),0,n,True)
  stroke(x0-3,y0-5,x0+9,y0-4,29,y0-1,55,-82+(n-2)*5,'834025',.48,.89)
  stroke(x0,y0-1,x0+7,y0-1,29,y0+1,55,-82+(n-2)*5,'fcd298',.39,1.2)
 push(40,-64,.9,-12)
 knuckle(t,0,0,17,47,0,1,3)
 pop()
 path('M60 -77 Q50 -56 32 -57 Q21 -57 8 -61 L18 -77Z',rainbow(24,-76,20,-57,('cd8950',0),('d98d54',.89),('c88047',.94),('8e4927',.86)))
 stroke(45,-70,30,-72,29,-67,18,-65,'f5be7b',.41,1.1)
 if tree:
  c.save();c.clipPath(shape(palm),doAntiAlias=True)
  for n in range(15):
   b=-111+n*4.2
   stroke(80,b,50,b-8*sin(n),42,b+11*sin(n*.4),81-119*tree,b-2,'652b14',.85*tree,.68+n%4*.1)
  for r in [7,12,16,20]:ov(18,-84,r,r*.41,'542414',tree,.81)
  c.restore()
 push(70,-81,.91,-91);piping(0,-1,.88,0,5 if man else 6);pop()
 pop()
def jarCup(x,y,k,rot=0,full=1,china=False):
 if N not in (321,342,350,352,460,471):
  return oldSipCup(x,y,k,rot,full,china)
 push(x,y,k,rot);porcelain(T0,2 if china else 0,rot);pop()
def potClose(t,z,pour):
 # 壶身在画右，壶嘴口是液线的起点。
 q=E(.31,.9,z)
 m=346+257*q+3.1*sin(2.6*t);n=298-129*q+1.1*cos(2.8*t)
 if not pour:m=596;n=185
 if pour and z<.65:
  cut=E(.24,.65,z)
  xp=301+.44*sin(t*8)
  h=466-n
  # 从壶嘴退回时，末段的一滴顺着重力落下
  if cut<.56:
   stroke(m,n,m-33,n+28,xp,n+69,xp,463,'e18a2a',.84*(1-cut),5.6)
   stroke(m-1,n,m-32,n+28,xp-1,n+69,xp-1,462,'ffec92',.8*(1-cut),1.73)
   ov(xp,463,8+sin(t*9),2.5,'ffe8b1',.68,1.4)
  if cut>.12:
   u=sat((cut-.12)/.88);ov(xp+4*(1-u),362+103*u*u,2.5,5.2,'ffe0a1',sin(pi*u))
 push(m,n,1.,13*q)
 sp='M-8 -10 C60 -82 107 -25 149 -64 L202 -17 L172 35 C109 56 75 -32 10 10Z'
 inked(sp,rainbow(16,-42,15,21,'122d2c','31645c','5d8c7c','285957','153634','28201c'),'241914',2)
 stroke(7,-13,44,-41,94,-25,141,-43,'e4d4a6',.57,3.2)
 stroke(4,-9,50,-37,109,-18,144,-33,'9bbaa3',.61,1.5)
 push(0,0,1,41)
 ov(0,0,16,6,'ae8157');ov(0,0,13,4,'142425');ov(-3,2,6,1,'e3c185');pop()
 push(247,-57,1.32,-31)
 ov(0,-56,69,68,'391c11',1,11);ov(0,-56,69,68,'a86a31',1,6)
 ov(0,0,96,86,'162421');ov(0,-2,94,83,rainbow(-97,0,66,15,'142c2c','296b65','688d71','306a63','162f2e'))
 ov(0,-65,64,14,'c59e5c');ov(0,-67,60,11,'335150');ov(0,-81,15,13,'396663')
 petal61(-22,0,2.21,3,'e0bc74','964622')
 stroke(-71,-34,-53,-61,-34,-49,-17,-45,'d9d5ac',.34,3.21)
 pop();pop()
def dinnerX(j,u):
 t=T0;f=j+u
 if N in (321,352):
  eq=N==352
  if j==0 or (j==6 and not eq):return oldDinnerPlate(j,u)
  z=E(.45,2.91,f) if eq else E(1.4,3.66,f)
  tableX(757)
  for d in (-1,1):
   # 两只杯子的对向边缘在中心线处接触
   a=270+d*(198-130.49*z+2.1*(1-cos(t*2))*(j==6))
   b=(529-93*z+3.5*d*sin(t)*(1-z)) if eq else (356+90*(E(1,1.81,f)+E(2.8,3.92,f)+E(4.2,5.46,f))+73*E(1.7,2.7,f)+d*44*cos(pi*(f-1.5)))
   holdAtRim(t,a,b,d*(6-5.8*z),d,eq and d>0,eq)
   if eq and f>3.2 and d>0:
    for r in range(3):
     m=(t*.51+r/3)%1;X=a-14+r*12;Y=b-106-67*m
     stroke(X,Y+21,X+13*cos(t*3+r),Y+11,X-9*sin(t*4),Y-6,X+9*sin(t*2),Y-22,'f3e5ca',.32*sin(pi*m),1.3)
  return
 if N not in (350,342,460) or j in (0,2,4,5,6):return oldDinnerPlate(j,u)
 z=E(.08,.69,u) if j==1 else 1.
 y=618
 tableX(651)
 ov(266,y+149,156,28,'1f0f0b',.55)
 ov(260,y+151,114,18,'1e0d0a',.81)
 jarCup(266,y,2.29)
 if N!=342:potClose(t,z,j==1)
 sealRim(t,266,y,2.29,z)
def potteryBottle():
 p='M-19 -122 L19 -122 L20 -77 C20 -62 54 -69 60 -35 Q68 2 48 71 Q-1 82 -48 71 Q-69 -6 -60 -35 C-54 -69 -20 -62 -20 -77Z'
 inked(p,rainbow(-59,-6,59,0,'6c4534','c8996d','f0d099','f8e7ba','e1c498','b89365','674f37'),'2c1513',1.12)
 for x,y,wd,hue in [(0,-121,54,'561117'),(0,-118,52,'b43c1f'),(0,-112,45,'972e21')]:
  rect(x-wd*.5,y-4,wd,9,hue,1,2)
 ov(0,-123,24,4,'291a14')
 ov(-4,4,46,52,'842418');ov(-4,4,45,50,'e5af4d',1,1.1);ov(-4,4,42,47,'d7a451',1,.51)
 writeX('酒',-5,19,47,'f3ca75',True)
 stroke(-18,-83,-8,-63,-37,-76,-46,-34,'fff6c2',.4,3)
 for r in [0,6]:
  stroke(-49,60+r,-26,68+r,30,68+r,49,60+r,'693920',.96,.84)
def nextTable(t,f):
 # 手和瓶沿同一条缓入曲线上抬起，再绕手掌转动。瓶口落点跟随转角。
 tableX(635)
 ov(136,732,107,23,'140e0a',.67)
 jarCup(136,633,1.47)
 lift=E(3.23,4.6,f);a=-99*E(4.01,5.12,f)
 x=398-84*lift
 y=603-312*lift
 ov(395,709,83,11,'130e0c',.62*(1-lift))
 if f>4.9:
  w=E(4.97,5.36,f)*(1-E(5.88,6.22,f))
  X=x+169.5*sin(a*pi/180.);Y=y-169.5*cos(a*pi/180.)
  if w>0:
   l=E(4.95,5.34,f)
   stroke(X,Y,X-28*l,Y+21*l,139,Y+89*l,136,Y+(540-Y)*l,'d79c47',.84*w,w*6.4)
   stroke(X,Y,X-27*l,Y+21*l,139,Y+89*l,137,Y+(540-Y)*l,'ffe6ae',.94*w,w*1.79)
   if l>.98:ov(136,541,10+cos(17*t),2.85,'ffe0a2',w,.85)
 holdAtRim(t,x,y,a,1,bottle=True)
def socialShot(j,u):
 if N==460 and j>=3:return nextTable(T0,j+u)
 if N!=471 or j==0:return oldCrowdTable(j,u)
 t=T0;f=j+u
 q=E(1.4,3.65,f)
 a=456+116*q
 tableX(669)
 ov(121,749,84,15,'0e0b08',.59)
 jarCup(124,673,1.12)
 holdAtRim(t,381,a,0,1)
 sealRim(t,381,a,1.21,E(.8,1.37,f),E(3.28,6.9,f),True)
