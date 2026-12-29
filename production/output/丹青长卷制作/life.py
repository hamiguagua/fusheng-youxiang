# 角色的选择在同一件旧物上留下痕迹。
def longSeat(x,y,k,theta=0):
 push(x,y,k,theta)
 for d in [-1,1]:
  boxX(d*109,27,24,118,'813420')
  boxX(d*108,17,37,14,'dfa444')
  boxX(d*109,79,32,12,'b95530')
 boxX(0,-21,317,44,'93411e','602220',5)
 boxX(0,-34,319,27,'d88336','532225',5)
 for r in range(3):ln(-141,-43+r*9,138-19*r,-42+r*9,'984525',.73,1.4)
 pop()
def ledgerX(x,y,k,n=0,food=False,blank=False,q=0):
 push(x,y,k)
 boxX(0,0,347,392,'952021','72341b',7)
 boxX(0,0,319,372,'ffe0a0','f6b654')
 ln(-47,-117,-47,164,'ad4429',.84,2)
 writeX('礼 簿',0,-136,36,'ad2b1e',True)
 for r in range(6):
  ln(-149,r*47-116,151,r*47-116,'d07944',.79,2)
  if (blank and r>0) or (r>n and food):continue
  b=r*47-83
  writeX(['张伯','齐嫂','小樊','周婶','老徐','冬冬'][(n+r)%6] if not blank else '家',-97,b,26)
  writeX((['不放葱','爱吃辣','不要蒜','少放盐','要热茶','不吃辣'][(n+r)%6] if food else str(300+200*((n+13*r)%8))) if not blank else '5323176',44,b,24,'96251d',True)
 if q:
  push(147,-6);c.scale(q,1);boxX(-149,0,301,362,'ffedbb','ceb769');pop()
 pop()
def bowlX(x,y,k,angle=0,dinner=False):
 push(x,y,k,angle)
 inked('M-118 -35 Q-91 81 0 71 Q106 76 118 -35Z','f1e8c3','76332a')
 ov(0,-36,118,33,'fff6d6');ov(0,-32,112,25,'c28042' if dinner else '6ea6a6')
 ov(0,-37,117,32,'20485c',1,5)
 for r in range(7):petal61((r-3)*24,23-1.89*(r-3)**2,.81,r*30,'207080')
 ov(0,66,46,9,'1f5867')
 ln(-62,-34,-33,-41,'f4f9de',.9,4)
 if dinner:
  for r in range(5):ov(-31+r*14,-36,38,10,'f8d798',.93,2)
  for r in range(2):
   x=-37+69*r
   for a in range(5):ov(x+11*sin(2*T0+r+a),-81-(((T0*.33+a/5)%1)*95),12,23,'fff7d9',.26-a*.029)
 pop()
def orangeX(x,y,k):
 push(x,y,k)
 ov(0,0,53,47,'a34822');ov(1,-4,52,46,'eb8c13');ov(-7,-11,42,35,'ffb71e')
 path('M-1 -37 Q-43 -37 -47 -67 Q-16 -70 -1 -37Z','2d6740')
 ln(-3,-38,4,-63,'41442d',1,5);ov(-22,-19,8,4,'ffdf85')
 pop()
def tapeX(x,y,k):
 push(x,y,k);boxX(0,0,241,172,'2e3943','cd7d33',14,5)
 boxX(0,-13,206,101,'cb9761','672c28')
 for d in [-1,1]:
  ov(d*58,-12,36,36,ink);ov(d*58,-12,19,19,'885632')
  for r in range(3):
   q=T0*2+2*r
   ln(58*d,-11,58*d+19*cos(q),-11+19*sin(q),'ffe491',1,5)
 for r in range(5):boxX(-87+43*r,62,39,26,'ba281c' if r==1 else 'edd5af')
 pop()
def bottleX(x,y,k,theta=0):
 push(x,y,k,theta)
 inked('M-29 -128 L30 -128 L30 -64 Q88 -27 74 33 L55 108 L-54 108 Q-116 -15 -29 -64Z','f3dec0')
 boxX(0,-121,74,29,'aa1821','5e1b20',5)
 ov(0,20,56,57,'b81f1f');writeX('酒',0,41,64,'ffd686',True);pop()
def propSocial(a,v):
 if a=='酒壶':bottleX(0,12,1)
 elif a=='长凳':longSeat(0,0,.89,6)
 elif a=='录音机':tapeX(0,0,.94)
 elif a=='礼簿':ledgerX(0,0,.67,1,N==492)
 elif a=='碗':bowlX(0,0,1.05,0,N==600)
 elif a=='橘子':orangeX(0,0,1.87)
 elif a=='围栏':fenceX(0,26,.67,1)
 elif a=='奖杯':
  for d in (-1,1):ov(65*d,-43,51,59,'ffb739',1,13)
  boxX(0,64,31,89,'c97923')
  inked('M-79 -108 L83 -108 Q78 21 0 41 Q-88 17 -79 -108Z','ffc140')
  boxX(0,115,157,35,'992d1c');starpaper(0,-41,34,0);ln(-49,-83,-42,-42,'fff1b4',1,10)
 elif a=='小鹿':deerX(14,26,.89,0,0,True)
 elif a=='山门':templeX(0,47,.68,1)
 elif a=='鸟笼':cage(0,36,.72,.25,0)
 elif a=='印章':sealX(0,0,1)
 elif a=='井':wellX(0,0,.89)
 else:propLate(a,v)
def palmMeet(t,x=270,y=521,k=1,q=1,redness=0):
 push(x,y,k)
 for d in (1,-1):
  a=119-96*q
  push(a*d,78+d*8,1.47,-d*(8-7*q))
  c.scale(d,1)
  co=6 if I==0 else 5
  inked('M-18 3 Q-21 77 8 419 L158 441 Q81 91 21 0Z',clothMain[co])
  path('M-12 19 L37 19 M-12 28 L42 28','e9b463',1,4)
  for k in (3,2,1,0):
   b=k*5.7;h=153-(16,5,0,19)[k]
   inked(f'M{b-13} -44 L{b-10} {-h+18} Q{b-9} {-h} {b} {-h} Q{b+8} {-h} {b+8} {-h+14} L{b+8} -49Z','ffc782','ab582e',1.43)
  inked('M-16 7 Q-22 -42 -12 -85 Q6 -72 21 -86 Q37 -39 18 7Z','ffce8e','9e4727',1.56)
  inked('M16 -21 Q-9 -35 -11 -78 Q-11 -94 1 -88 L11 -66 Q31 -58 22 -38','ffd99c','a54327',1.71)
  if redness:ov(-5,-42,13,37,'e52e1d',.41*redness)
  pop()
 pop()
def socialShot(j,u):
 t=T0;f=j+u;i=N
 if i in (460,471):
  if j==0:
   doubleX(lead,'r' if i==460 else 'j',.48,.22,'palm','heart',.92)
   tableX(659);trayX(259,748,.93,t*.35,True)
  elif i==460:
   if j in (1,2):dinnerX(3,u)
   else:
    tableX(682);jarCup(135,624,1.47)
    q=E(3.42,5.11,f)
    bottleX(381-79*q,539-136*q,1.12,-39*q)
    foreX(607-202*q,591-163*q,1.17,-83,-1,.68,.08,'z')
    if j==5:ov(167,427+131*u,5,11,'ffce65')
  else:
   q=E(1.4,3.65,f)
   a=456+116*q
   jarCup(129,493,1.12)
   jarCup(384,a,1.27)
   foreX(479,a+29,1.27,-81,-1,.49,.04,'j')
   foreX(283,a-119,1.48,99,1,.09,.03,'h',watch=True)
   z=E(3.28,6.9,f)
   if z:
    for r in range(9):
     x=144+95*z;y=a-131+r*7
     stroke(266,y,293,y+17*cos(r),x+63,y-14*sin(r),280+105*z,y+6,'783420',.93*z,2.5)
    for a0 in [8,15,22]:ov(353,a-95,a0*z,.61*a0*z,'632321',z,2)
 elif i==461:
  q=E(0,6.23,f);a=610-283*q
  boxX(266,a+209,42,401+399*q,'7b3923','ad5926')
  obj('椅',270,a,1.17)
  starPlayer(t,'h',271,a-122,.69,.52-.84*q,-.13,4,7,'watch',u)
  for r in range(6):
   if f>r:
    d=(-1)**r;x=271+d*(266-49*E(r,r+.61,f)-19*r)
    silhouette(x,619+33*r+71*q,.89-.054*r,d*12,True,'1d3144')
 elif i==462:
  q=E(1.6,4.4,f)
  if j>2:starPlayer(t,'r',258,442-63*u,.56+.21*q,.61,-.62,4,2,'wave',u)
  obj('椅',264-251*q,495+65*q,1.11,-11*q)
  for d in [-1,1]:starPlayer(t,'z' if d<0 else 'h',266+d*(143+39*q),443,.72,.62,-d*.49,3,-d*7,'palm',u)
  tableX(695);trayX(274,761,1.09,t*.21,True)
 elif i in (470,482):
  q=.5+.5*cos(9*t)
  if j==0:
   starPlayer(t,'j',260,328,.69,.71,.32,3,12*sin(t*4))
   crowdX(11,683,.94,6*sin(t*3))
  elif j<=2 or i==470:
   if j==1:
    for r in range(5):silhouette(95*r+61,341+87*(r%2),.84,4*sin(r+t))
   palmMeet(t,266,559,1.13,q if i==470 else q*(1-u*(j==2)),E(3.1,6,f))
  else:
   q=E(3,4.81,f)
   starPlayer(t,'h',245,342,1.08,.29,.48,4,14,'hold',q)
   push(364-56*q,500+26*q,.79,18+29*q)
   starPlayer(t,'g',0,0,1,.25,-.62,1,6,closed=1-.89*E(6,7.91,f))
   pop()
   push(132,613,1,74)
   inked('M-24 4 Q-52 64 -83 49 L-116 5 L-82 -22 L-47 -4 L-16 -32Z',clothMain[5])
   hand4(t,0,0,.69,0,1,.27,.1,0,True)
   piping(0,0,.69,0,5);timepiece(0,14,.384,90,t/53);pop()
 elif i==472:
  if j<2:
   obj('椅',274,523,1.53,-12*u)
   gearX(249,677,.68,t*216)
  else:
   v=E(2,4.31,f)
   longSeat(269,650,1.39)
   if j<=4:
    for r in (-1,1):
     boxX(272+121*r,341+271*v,28,234,'994423')
    push(272+127*(-1)**j,517+81*abs(sin(5*t)),1,28*sin(t*6))
    boxX(0,42,21,179,'bc5f27');boxX(0,-44,118,58,'294754');pop()
   else:
    for r in range(3):starPlayer(t,['j','h','r'][r],120+146*r,387,.67,.59,-.2*r,2,3*cos(t+r),'heart',u)
    longSeat(268,690,1.43)
 elif i==480:
  if j in (0,1):
   starPlayer(t,'r',343-129*u,369,.81,.37,-.59,4,-5,'heart',u,age=4)
   return
  if j==3:
   obj('椅',259,548,1.86);ln(159,527,298,499,'fff7b2',1,5);pointX(237+61*u,518-24*u,1.21,-43)
  else:
   q=E(2,5.32,f)
   obj('椅',282,517,2.04)
   starPlayer(t,'f' if j==2 else 'z',270,401,1.46,.46-q,.38,4*q,3,'rest',u)
   tableX(658);timepiece(399,584,1.73,-11,t/51,True)
 elif i==481:
  if j<=1:
   starPlayer(t,'h',266,362,1.03,.04,.55-.86*u,-1,4,'both',u,voiceX())
   crowdX(5,721)
  else:
   tableX(439);tapeX(283,593,1.5)
   if j==4:pointX(325-113*u,773-97*u,1.21,-28)
   for r in range(min(4,j-1)):
    x=77+r*127;y=347+11*sin(r+t)
    push(x,y,.58);agedHead(t,True,6,.11,.06,.12,1,0,2,1,.79*abs(sin(12*t)));pop()
    for z in range(6):ln(x+10*z-25,440,x+10*z-25,455+16*cos(11*t+z),'ffe2a0',1,4)
 elif i in (490,492):
  positive=i==492
  if j in (2,5) and not positive:
   phoneX(282,489,2.14,'通讯录');pointX(453,632-96*u,1.19,-42)
  elif j==6 and positive:
   forPeopleX(t);tableX(581);trayX(271,674,1.14,t*.5)
  else:
   tableX(117);ledgerX(264,476,1.23,j,positive,j==6 and not positive,0 if j%2==0 else sin(pi*u))
   if j in (0,2,4):penX(297+69*u,366+54*min(4,j)+6*sin(41*u),.86)
 elif i==491:
  q=E(1.46,4.67,f)
  if j<=2:
   scaleX(273,476,1.24,18*q,1)
   boxX(197+74*q,394,52,62,'48332d')
   pointX(212+67*q,372,1.19,234,1,.31,'h')
  else:
   for r in [-1,0,1]:
    b=799+131*q*(r==0)
    boxX(269+187*r,b,183,242,'7a4732','ed9d47')
   starPlayer(t,'h',270,291+131*q,.58,-.73,.74,4,16*q,'both',u)
   if j==6:scaleX(263,775,1.05,27,0)
 else:socialB(j,u)
def fenceX(x,y,k,n):
 push(x,y,k)
 for r in range(n):
  for b in (-1,1):boxX(235*r+b*104,-47,28,172,'b84d21','56242a')
  for b in (-1,1):boxX(235*r,-53+42*b,249,23,'e78a31','75261e')
 pop()
def deerX(x,y,k,d=1,walk=1,antler=False):
 push(x,y,k)
 if d<0:c.scale(-1,1)
 t=T0
 ov(-18,95,97,9,'402028',.18)
 for b in [-1,1]:
  for r in [-1,1]:
   push(-22+b*51+r*8,-5,1,r*b*(3+21*walk*cos(7*t)))
   inked('M-8 -19 L10 -19 L3 35 L6 90 L-5 94 L-11 49Z','9a4423' if r<0 else 'd67634','58272a')
   boxX(1,93,16,11,'2d2632');pop()
 inked('M-79 -19 Q-129 -40 -105 -60 L-76 -40 Q-58 -59 27 -44 Q56 -93 64 -101 L88 -75 L66 -4 Q42 27 -38 13 Q-99 37 -79 -19Z','c85a25')
 path('M-53 11 Q27 19 57 -23 L83 -75 Q76 12 39 17Z','ffe7ad')
 for r in range(12):ov(-64+16*(r%6),-32+19*(r//6)+4*sin(r*7),4,4,'ffe9b8')
 push(73,-91,1,8*sin(t*1.68)-17*walk)
 if antler:
  for d0 in [-1,1]:
   push(0,-11,1,d0*21)
   path('M-8 4 L-18 -36 L-12 -96 M-16 -39 L-43 -63 L-44 -81 M-17 -55 L6 -78','733925',1,6)
   pop()
 inked('M-13 9 Q-63 0 -52 -31 L-13 -18 Q17 -42 34 -12 L60 13 Q59 44 26 32 L1 26Z','e38939')
 ov(18,0,7,9,ink);ov(21,-3,2.51,2.51,'fffccd');ov(57,18,8,6,ink);pop()
 pop()
def templeX(x,y,k,level=1):
 push(x,y,k)
 for r in range(3):boxX(0,82-r*16,393-36*r,22,'aa6351','522936')
 for d in [-1,1]:
  boxX(d*116,-19,31,149,'b21f1e','502325')
  boxX(d*116,39,47,25,'d6a164','72302a')
 if level>.32:
  boxX(0,-92,321,47,'b74822','85321d');inked('M-197 -152 Q-81 -97 0 -217 Q74 -105 198 -151 Q194 -119 145 -103 L-139 -103 Q-186 -116 -197 -152Z','165060')
  for r in range(-8,9):ln(19*r,-112,r*15,-133-41*(1-abs(r)/8)**2,'f5b754',1,3)
  if level>.68:
   boxX(0,-75,139,61,'1e3442','e29c42',3,3)
   writeX('山 神',0,-63,31,'ffcf76',True)
   for d in [-1,1]:ov(147*d,-32,17,31,'d9321b');ln(147*d,-12,147*d,12,'f5ad44',1,3)
 pop()
def sealX(x,y,k):
 push(x,y,k)
 ov(0,-74,51,52,'9a201a');boxX(0,-9,37,71,'98251f')
 boxX(0,38,172,58,'72201f');boxX(0,73,196,27,'b5251b')
 crest(0,-76,.83)
 pop()
def wellX(x,y,k,moon=False):
 push(x,y,k)
 for r in range(3):
  for j in range(5):
   x=-116+58*j
   boxX(x,21+r*34+19*cos(x/75),60,36,['6f7e75','647c80','587574'][(r+j)%3])
 ov(0,0,157,56,'c5b078');ov(0,1,143,46,'57787b');ov(0,3,122,37,'102744')
 if moon:ov(24+7*sin(T0),5,31,22,'ffe3a0')
 for r in range(4):ov(-11+r*12,7+4*sin(T0+r),24+r*14,5+4*r,'9cd3bd',.52,2)
 pop()
def pailX(x,y,k):
 push(x,y,k)
 path('M-66 -49 C-68 -158 55 -171 64 -47','6d4128',1,8)
 inked('M-71 -49 L-56 64 Q0 85 58 64 L73 -49Z','b96c30')
 for d in [-1,1]:
  y=d*33
  stroke(-63,y,-41,y+19,41,y+11,64,y,'502025',1,7)
 ov(0,-49,71,18,'e4b757');ov(0,-47,61,11,'369790');pop()
def hillMap(x,y,k):
 push(x,y,k)
 boxX(0,0,432,491,'ffdf9b','ad5427',6,6)
 for r in range(13):
  x=-170+87*(r%5);y=-195+169*(r//5)+47*cos(r)
  push(x,y,.79)
  inked('M-42 26 L-11 -29 L5 -13 L25 -49 L53 26Z','327055','235850')
  path('M-11 -29 L-13 -9 L-4 -12 L3 3 L6 -13Z','f8efb2');pop()
 stroke(84,-239,-193,-27,227,41,27,240,'399394',1,14)
 pop()
def socialB(j,u):
 t=T0;i=N;f=j+u
 if i==500:
  q=E(2.1,5.44,f)
  for d in [-1,1]:starPlayer(t,'b' if d>0 else 'g',270+138*d,337,.78,.38+.43*d*q,-.37*d,4,4)
  foreX(187,716,1.31,41,1,.18,.08,'z')
  bowlX(270,602,1.39,16*q)
  if j>=3:pointX(146,698-61*q,1.09,31,-1,.2,'z')
  if j>=5:ov(432,587+(t*159)%211,4,9,'a2dfc9')
 elif i==501:
  if j==6:
   for r in range(12):
    x=117+162*(r//6)+35*(-1)**r;y=272+r%6*108
    push(x,y,1 if r<6 else .69,9*(-1)**r)
    ov(0,0,32,48,'3b2a2b',.53);ov(0,59,23,14,'3b2a2b',.53);pop()
   return
  child=j>=3;q=E(.32 if not child else 3.43,2.61 if not child else 5.87,f)
  def fence():fenceX(31,746,.96 if not child else .72,4)
  if q>.52:fence()
  starPlayer(t,'b' if child else 'h',123+305*q,(476 if child else 344)-195*sin(pi*q)+73*q,.61 if not child else .68,.33,.52,-2,11*sin(pi*q),'both',sin(pi*q),step=.94)
  if q<=.52:fence()
 elif i==502:
  if j<=1:
   tableX(642);scaleX(270,538,1.12,7*sin(3*t))
   orangeX(415,431+99*E(0,1.3,f),.79)
  elif j==6:
   for r in range(3):starPlayer(t,'bgr'[r],105+165*r,442-71*(r==2),.74,.83,.29,3,1,'palm',u)
   tableX(684)
   for r in range(6):orangeX(58+86*r,671,.48)
  else:
   tableX(143);a=E(2.17,4.83,f)
   for r in range(6):
    h=r*pi/3+t*.13
    push(270+(47+114*a)*cos(h),517+(47+114*a)*sin(h),1.22,h*180/pi)
    inked('M-13 -49 Q53 0 -13 49 Q-36 0 -13 -49Z','ffb52e','ffefac',4)
    for z in range(5):ln(-13,-37+z*18,12,5,'fff1b4',.73,2)
    pop()
   if j<=3:
    for d in [-1,1]:foreX(270+d*(135+151*a),559,1.16,-77*d,d,.53,.11,'h')
 elif i==510:
  if j<=2:
   tableX(103);cardX(252,437,1.74,'迁 建','照城旧街')
   if j:goldTrace([(211,585),(257,568),(242,606),(291,571),(319,611),(374,579)],E(1,2.38,f),'2a2842',4,.91)
  else:
   layerX('city',False)
   for r in range(24):
    x=33+95*(r%6);y=387+(r//6)*96
    b=f*6.21-19<r or r==3
    boxX(x,y,78,84,'eebe4a' if b else '122334')
    if b:glow(x,y,71,'ffd05a',.51)
   if j==6:silhouette(318,365,.27)
 elif i==511:
  starPlayer(t,'h',265,345,1.1,.89-1.51*E(2,4.71,f),.42,3,4,'hold',.98)
  if j<2:
   obj('奖杯',271,554,.94)
   for r in range(10):petal61((237*r+71*u)%554,(73*r+t*76)%893,.84,91*t)
  else:
   tableX(651)
   ov(249,653,177,71,'dd8e4e',.57)
   cakeX(241,622,1.13,5,.91,True)
   ov(255,728+186*((t*.71)%1),8,13,'ec914e')
 elif i==512:
  if j==0:
   tint('143662',.33);glow(213,421,359,'ffe690',.62*u)
  elif j in (1,3,5):
   starPlayer(t,'f' if j==1 else 'z',293,387,1.07,.63,.39,4,4,'point',u)
   tableX(675);longSeat(267,713,1.09)
   gearX(345,724,.61,174*t)
  else:
   tableX(115);boxX(271,486,441,503,'ffebb2')
   goldTrace([(81,563),(159,451),(204,557),(281,410),(349,490),(433,369)],u if j==2 else 1,'1e5355',5,.87,j==2)
   if j>=4:
    sparrow(277,402,.81,16,True)
    if j==6:longSeat(271,701,1.03)
 elif i in (520,522):
  q=E(0,5.97,f)
  if i==520:
   rect(0,0,540,583,rainbow(0,0,0,582,'65a4ab','ffdb84'))
   ov(391,183,67,67,'fff5b5')
   for r in range(3):
    poly([(-85,628),(66,368+217*q),(155,516+63*q),(288,133+126*r+q*436),(446,446+146*q),(554,594),(554,669)],['89aa92','417e76','296959'][r])
   rect(0,554,543,145,'407365')
   for r in range(3):scrollD(90+183*r+41*u,201+85*r,.81,'fff1ab',.64,r%2)
   templeX(270,628,.38+.86*q,q)
   for r in range(7):
    v=(f*.71+r*.14)%1
    if j<=4:boxX((612*v-96),711+49*sin(17*r),82,48,'745644','54332e')
  elif j<=2:templeX(264,609,1.25,.61)
  else:
   boxX(267,423,596,747,'923522','432328')
   for r in range(8):boxX(45+r*67,434,64,711,'ab4223','5c2225')
   boxX(269,407,269,273,'669897','521d23',0,14)
   ov(317,378,66,65,'ffe19b')
   ov(199,552,96,32,'724128')
   for r in range(18):ln(111+5*r,519+16*sin(r),227+r*3,565-44*sin(8*r),'e89542',1,4)
   for r in range(2):sparrow(173+62*r,506,.41,-5,True)
   if j>=4:sparrow(482-235*E(4.3,6.1,f),312+163*E(4.3,6.15,f),.74,-13,False,.96,-1)
 elif i in (521,532):
  mapview=i==532 and j in (0,3,4)
  if mapview:
   hillMap(266,468,1.08)
   goldTrace([(61,548),(135,553),(207,493),(247,359),(281,337),(319,365),(348,433),(383,459),(481,485)],.28 if j==0 else E(3,4.9,f),'ae2522',6,.83)
  else:
   a=E(0,5.33,f)
   if i==532:
    stroke(-108,823,211,814,127,408,593,463,'efc381',1,77)
   deerX(64+a*277,552+52*sin(2*t)*.14,.89,1,.79)
   deerX(391+13*sin(t),684,.55,-1,.1)
   if i==521 and j in (2,3,4,5):
    q=E(3.67,5.72,f)
    ov(239+116*q,543+101*q,484,482,'0b1d28',.94,572)
    for d in [-1,1]:
     ln(233+116*q+55*d,548+101*q,238+116*q+91*d,548+101*q,'fdf1cc',1,3)
     ln(233+116*q,548+101*q+56*d,233+116*q,548+101*q+87*d,'fdf1cc',1,3)
 elif i==530:
  if j<=1:cage(276,547,1.42,E(.19,1.71,f),0,j==0)
  if j>=1:
   sparrow(207+141*E(1,4.71,f)+54*cos(t),565-162*sin(.63*(f-1)),1.14,4*sin(t*7),False,.91)
  if j>=4:
   y=599*(1-E(4.22,5.64,f))
   for d in [-1,1]:
    for r in range(19):ln(-587+r*94,179-y,-587+r*94+522*d,868-y,'401f27',.87,4)
 elif i==531:
  q=E(1.53,4.6,f)
  rect(0,565,541,400,'b98148',q)
  for r in range(21):
   x=122*r%574;y=585+94*r%357
   ln(x,y,x-48,y+24,'783726',q,2)
  obj('桥',267,428,2.23)
  if j<2:
   ln(-53,436,584,426,'b21e20',1,21);petal61(267,440,4.7,t*9)
  else:
   push(264,642+58*q,1.52,-9*q)
   inked('M-141 -29 Q-4 9 144 -32 L93 31 L-89 31Z','72351e')
   ln(-89,-21,107,51,'c28b47',1,9);ov(92,47,24,14,'ac5b2a');pop()
 elif i in (540,542):
  if j<3:
   wellX(271,579,1.38)
   b=476-142*sin(pi*f/3)+176*E(2,3,f)*(i==542)
   x=272+161*E(1.41,3,f)*(i==542)
   ln(271,26,x,b-93,'703a20',1,8)
   pailX(x,b,1.16)
  elif j==3:starPlayer(t,'z' if i==540 else 'g',273,371,1.63,.42,.12,4,9,'heart',u);wellX(265,792,1.96)
  else:
   tint('041630',.88)
   if i==540:
    starPlayer(t,'g',286,432,1.28,-.42,.24,-3,-3,'both',u);pailX(270,652-130*abs(sin(t*2)),1)
    ln(270,295,270,532-130*abs(sin(t*2)),'bd8f4e',1,5)
   else:
    ov(275,498,117,114,'ffeda7');glow(271,503,229,'ffd64d',.39)
    for r in range(6):ov(271,503,56+((t*34+r*27)%176),15+r*4,'69a991',.62,2)
   ov(270,494,404,409,'485963',1,384);ov(270,494,228,228,'b37c3c',1,24)
 elif i==541:
  tableX(71);hillMap(267,475,1.1)
  if j<3:wellX(240,454,.44)
  if j in (2,3):sealX(242,212+148*sin((j-2+u)*1.57),1.13)
  if j>=3:
   ov(241,453,78,74,'b62421',1,7);starpaper(241,454,34,4)
  if j>=4:pointX(434-116*u,586-77*u,1.24,-38)
