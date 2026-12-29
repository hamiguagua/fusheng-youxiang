# 岁月转入另一个房间。纸、玻璃、录音和旧物分别承托过去。
def paperHouse(x,y,k):
 push(x,y,k)
 boxX(0,24,178,121,'f3e4c1','846551')
 for d in [-1,1]:
  boxX(65*d,21,30,54,'567178','998062')
  for r in range(3):ln(65*d-12,6+14*r,65*d+12,6+14*r,'dfcd9e',1,2)
  ln(65*d,-6,65*d,47,'dfcd9e',1,3)
 boxX(0,38,63,94,'725751','3d2e32')
 inked('M-119 -76 Q-23 -57 0 -129 Q32 -57 119 -76 L88 -21 L-91 -21Z','cbd5b9')
 for r in range(-6,7):ln(13*r,-27,11*r,-65-23*cos(r*.31),'566b69',1,2)
 boxX(0,-18,73,32,'293242')
 writeX('宅',0,-9,24,'fdf3cb',True)
 for d in [-1,1]:
  ov(93*d,7,14,24,'ebe5bc');ln(93*d,21,93*d,48,'dddfac',1,3)
 pop()
def bulbX(x,y,k,on=0):
 push(x,y,k)
 if on:glow(0,0,232,'ffcd57',on)
 ov(0,0,57,63,'fbdda3' if on else '4d6367')
 path('M-57 -13 Q-33 -39 -27 -87 L27 -87 Q34 -42 55 -17','fbdda3' if on else '4d6367')
 path('M-18 -66 L-32 9 L-12 18 L5 3 M18 -69 L22 6 L17 19','42343a',1,5)
 path('M-7 53 Q27 54 42 26','fff1af',.7,6)
 for r in range(4):boxX(0,-117+r*12,62,11,'ac7a49')
 pop()
def qrDrawing(x,y,k):
 push(x,y,k)
 boxX(0,0,238,238,'f9e4bc')
 for a in range(18):
  for b in range(18):
   if (a<6 and b<6) or (a<6 and b>11) or (a>11 and b<6):continue
   if (19*a+13*b+a*b*a+17)%41<20:rect(-99+11*a,-99+11*b,11.25,11.25,'1e2230')
 for a,b in [(-71,-71),(-71,71),(71,-71)]:
  boxX(a,b,54,54,'111927');boxX(a,b,34,34,'f5e6b9');boxX(a,b,23,23,'182634')
 pop()
def propLate(a,v):
 if a=='素宅':paperHouse(0,27,1.1)
 elif a=='工牌':
  path('M-37 -33 L-73 -155 M37 -33 L73 -155','d42a20',1,13)
  boxX(0,21,164,213,'efdbad','70412b',9)
  boxX(0,-61,52,12,'293133')
  push(0,-4,.37);agedHead(T0,True,6,.25,.5,0,0,1,0,1,0);pop()
  writeX('梁 衡',0,77,27)
 elif a=='体检单':medpage(0,0,.71,0)
 elif a=='方码':qrDrawing(0,0,.91)
 elif a=='灯泡':bulbX(0,27,1.12,.83)
 else:propEnd(a,v)
def screenBorder(x,y,k):
 push(x,y,k)
 boxX(0,0,486,391,'793e2d','331c2a',27,8)
 boxX(0,-12,453,335,'102036','efa54a',22,5)
 ov(197,173,6,6,'fc4221')
 pop()
def railRide(j,u):
 layerX('hills',False)
 for r in range(5):
  x=(t12(T0)*214+r*196)%973
  rect(x-32,0,17,979,'273239')
 rect(-4,628,550,423,'24435a')
 starPlayer(T0,lead,267,453,1.48,.52,-.57,-3,-6,'heart',u)
def lateShot(j,u):
 t=T0;f=j+u;i=N
 if i==550:
  tableX(133)
  for r in range(min(6,j)+1):
   a=1 if r==0 else E(r,r+.67,f)
   wallPage(262-704*(1-a),451,1.65,7+r if r<6 else 1,0)
  for r in range(min(6,j)+1):
   ov(158+33*cos(6*r),491+23*sin(14*r),43,31,'b12020',max(.27,1-.11*(j-r)),4)
  if j in (0,3):penX(191+43*cos(u*2*pi),491+31*sin(u*2*pi),.98,u)
 elif i==551:
  if j==1:
   boxX(270,446,266,381,'202a43','e99941',21,7)
   ln(185,363,359,363,'ea3025',1,14)
   obj('工牌',167+107*u,777-296*u,1.31,-13+24*u)
   return
  q=E(.22,5.5,f)
  a=2*pi*q;xx=265+164*sin(a)
  ov(271,822,232,58,'c89854',1,5);ov(271,221,224,56,'c89854',1,5)
  starPlayer(t,'h',xx,358+28*cos(a),.66+.043*cos(a),.2-.7*q,.51*cos(a),4,8*sin(a),step=.74)
  for r in range(3):
   x=270+209*cos(a+2.095*r)
   poly([(270,228),(x,243),(x,813),(270,819)],'b9dcca',.25)
   ln(x,238,x,812,'693327',1,12)
  ln(271,228,271,819,'ffc45c',1,10)
  if j==5:
   for r in range(2):ov(246+r*59,831,19,32,'20192a',.59)
 elif i==552:
  if j<=2:
   tableX(125);boxX(267,426,401,312,'ffe59d','ba7531',5);writeX('等 忙 完',262,446,62,'6a2523',True)
   if j==2:goldTrace([(88,479),(446,391)],u,'b4211d',7,1.12)
  elif j==3:embraceX(267,569,1.42,lambda:obj('票',0,0),7)
  else:railRide(j,u)
 elif i==560:
  if j<3:
   for r in range(8):
    q=E(.36*r,.36*r+.41,f)
    paperHouse(58+138*(r%4),433+241*(r//4)-412*(1-q),.79)
   for r in range(11):leaf((r*264+54*u)%573,(118*r+251*u)%1012,.65,13*r+91*u,t)
  else:
   ln(263,0,263,325,ink,1,7)
   bulbX(263,468,1.64,.4*flash(u,.37,.049) if j==4 else 0)
   tint('09162a',.27+.39*E(5,7,f))
   if j==4:pointX(390,677-101*u,1.29,-31,1,u,'z')
 elif i==561:
  tableX(273);boxX(269,463,431,277,'ffe2b4','823a28',8)
  for r,w in enumerate(('照 城 机 械 厂','总 经 理','协会副会长')):
   b=376+r*47
   writeX(w,239,b,31)
   if j>=2+r:
    goldTrace([(93,b+6),(381,b-23)],E(r+2,r+3,f),'8b2624',5,.84,j==2+r)
  writeX('梁  衡',414,556,23)
  if j>=5:pointX(374+32*u,607-38*u,1.08,-23)
 elif i==562:
  if j==0:starPlayer(t,'h',265,374,1.22,.57,.31,4,6,'hold',1);obj('工具箱',261,628,1.41)
  elif j<=3:
   layerX('class',True)
   for r in range(3):starPlayer(t,'amf'[r],93+r*182,419+24*sin(r),.73,.73,-.19,1,3)
   tableX(633);obj('钟',152,648,.69);gearX(384,605,.81,73*t)
  else:
   tableX(223);timepiece(292,492,3.27,0,t/31,True);pointX(287+114*cos(u*pi),487+113*sin(u*pi),1.29,-38,1,.18,'h')
 elif i in (570,572):
  if j==0:
   starPlayer(t,'r',222+358*u,352,.72,.51,-.71,-1,-3,'wave',u,age=4,step=.83);parcel(311+358*u,658,.75,'bd4521')
  elif i==570:
   if j in (1,2,3):
    starPlayer(t,'z',251,434,1.39,.28-.57*u,.73,-3,1,'wave' if j==1 else 'palm',u,voiceX())
    if j==2:tableX(646);bowlX(267,654,1.1)
   else:
    obj('课桌',268,677,1.67)
    obj('灯',238,488,.89,0,1-E(5.72,6.87,f))
    tint('09172b',.63*E(5.72,6.87,f))
  else:
   if j<4:obj('课桌',267-538*E(1,3.1,f),681,1.61)
   if j>1:easelX(271+482*(1-E(2,3.67,f)),586,1.36,False)
   if j>=4:
    boxX(270,491,321,275,'ffe7a1','8a3726',3,6)
    push(267,492,.84)
    agedHead(t,False,4,.23,.46,.03,1,0,0,1,.08);pop()
    if j in (4,5):penX(281+93*cos(u*pi),494+105*sin(pi*u),.89)
 elif i==571:
  if j in (0,5):
   phoneX(270,516,1.96,'老同学')
   pointX(512-204*u,677-63*u,1.17,-56)
  else:
   starPlayer(t,'h',263,440,1.54,.79-.97*E(2.1,4.71,f),.66-.92*u,-2,8,'heart',u,voiceX())
   phoneX(417,483,.73,'通话中',1,13)
 elif i==580:
  if j==6:
   tableX(132);boxX(268,451,419,401,'ffdfb1');penX(389-78*u,512-67*u,1.14);return
  q=E(2.77,5.31,f);screenBorder(269,436,1.04)
  c.save();c.clipRect(s.Rect.MakeXYWH(44,260,450,325));rect(41,253,465,338,'fae9bb')
  push(266,411,.275+3.49*q)
  a=int(1+47*E(.31,2.2,f))
  for r in range(48):
   if r<a:brushBird(234*(r%8-4),174*(r//8-3),.9,1)
  pop()
  if j>=4:
   for r in range(10):
    for b in range(8):
     rect(r*51+31,b*51+239,50,50,('265b6b' if sin(.38*r-1.22*b)<.1 or j==5 else 'fadba2'),E(4,5.34,f))
  pop();writeX(str(1+int(999*E(0,2.22,f))),260,721,53,'ffdca6',True)
 elif i in (581,592,600):memoryTV(j,u)
 elif i==582:
  if j<=2:
   for r in range(7):gearX(38+r*85,439+68*(r%2),1.01,(-1)**r*171*min(f,2.71))
   for r in range(5):boxX(113*r+108*((min(f,2.76)*2)%1)-75,661,106,91,'cf7b31','69252a')
  else:
   wallPage(259,438,1.67,5,0);b=E(3.67,5.62,f)
   boxX(271,655-141*b,93,109,'a52021','ffcf79',11);writeX('休',271,675-141*b,59,'ffe69b',True)
   if j==6:sparrow(203+63*u,196,.65,9,False)
 else:lateB(j,u)
def memoryTV(j,u):
 t=T0;i=N;f=j+u
 if j==0:
  starPlayer(t,lead,267,382,1.2,.48,.54,3,4,'heart',u,voiceX())
  tableX(642);tapeX(238,696,1.19) if i!=600 else bowlX(271,654,1.06,0,True)
  return
 if i==592 and j in (3,4,5):
  doubleX('z','a',.68,.79,'heart','palm',.97)
  for r in range(8):petal61((130*r+47*u)%548,(t*54+63*r)%918,.8,61*r,'fff6ce')
  return
 screenBorder(271,435,1.06)
 c.save();c.clipRect(s.Rect.MakeXYWH(36,247,467,346))
 rect(34,244,473,361,'285861' if i!=592 else 'c99043')
 if i==581:
  starPlayer(t,'b' if j<3 else 'j',235,386,.95,.67,.45,1,4,'wave',u,age=1 if j<3 else 3 if j<5 else 4)
  phoneX(428,499,.58,'爸')
 elif i==592:
  starPlayer(t,'a',247,394,1.19,.77,.31,-1,4,'rest',u,voiceX())
 else:
  starPlayer(t,'a',242,367,.86,.64,.51,4,4,'rest',u,voiceX())
  tableX(534);bowlX(258,568,.93,0,True)
 for r in range(59):rect(31,251+r*6,491,.76,'162b3c',.46)
 pop()
 if i==600:
  for r in range(3):ov(233+r*24+11*sin(9*u+r),501-84*u,10,23,'fffae4',.47)
  writeX('20  15',267,727,45,'ffdf96')
 else:
  for r in range(37):
   h=3 if i==592 and j==2 else 7+49*abs(sin(12*t+11*r))
   ln(71+r*11,738-h,71+r*11,738+h,'ffe19c',1,4)
def medpage(x,y,k,q):
 push(x,y,k)
 boxX(0,0,289,363,'ffe6be','cb703e')
 writeX('体检单',0,-115,34,'9a1719',True)
 for r in range(5):
  b=-61+r*49
  writeX(['心','肺','腰','膝','眼'][r],-91,b,25)
  ln(-127,b+9,126,b+9,'9a4a31',1,1.4)
  if q:
   writeX(['发条','风箱','转轴','弹簧','镜片'][r],-13,b,25,'573333',True,q)
   writeX(str([300,520,180,67,249][r]),86,b,25,'a21a24',True,q)
 pop()
def clocksRow(j,u):
 t=T0;f=j+u
 if j<=2:
  for r in range(9):
   x=87+181*(r%3);y=229+201*(r//3)
   a=E(.22*r,1+.22*r,f)
   timepiece(x,y,1.61,0,(1-a)*(r*2+t*.39)+a*4.27,True)
   if a<.92:gearX(x+62,y+53,.49,176*t)
 else:
  tableX(611)
  timepiece(274,464,2.88,0,t*.027,True)
  for d in [-1,1]:
   q=E(4,6,f)
   push(274+d*89,355-107*(1-q)+7*sin(t*19)*q,1,d*25)
   inked('M-61 16 Q-37 -68 33 -39 Q56 -26 58 16Z','b32622');pop()
  if j==5:pointX(432-61*u,379,1.21,-64)
def lateB(j,u):
 i=N;t=T0;f=j+u
 if i==590:
  q=E(1,2.57,f);a=E(3,5.81,f)
  if j<=2:
   push(286,719,2.02,-89*q)
   seedTree(0,-16,1.07,3*sin(t));pop()
   for r in range(11):leaf(53+39*r+59*u,625+144*u,.73,139*r+221*u,t)
  else:
   boxX(267,694,43,259,'354249')
   screenBorder(271,453,1.01)
   if a:
    c.save();c.clipRect(s.Rect.MakeXYWH(47,277,447,322));rect(47,277,447,322,'ffdf8d',a)
    for r in range(9):seedTree(67+63*r,563+44*sin(r),1.2*a,0)
    pop()
   if j==7:starPlayer(t,'z',140,636,.74,-.43,.71,-3,6)
 elif i==591:
  if j in (1,4):
   tableX(183);cardX(248,441,1.82,'','志愿表')
   pointX(351-152*u,591-168*u,1.25,-41,1,.41,'h')
  else:
   old=j in (2,3)
   starPlayer(t,'f' if old else 'h',126,368,.81,.26-.65*E(4,6,f),.6,2,5,'point',u,voiceX())
   starPlayer(t,'h' if old else 'j',397,423,.89,-.34,-.64,-2,-7,'heart',u,age=3)
   tableX(646);obj('志愿',342,723,.91,12)
 elif i==601:
  tableX(47)
  q=E(.53,2.3,f)
  timepiece(265,493,3.5,-4,t/88)
  ov(265,493,155,155,'874021');ov(265,493,151,151,'ffcd73');ov(265,493,136,136,'c8894a',1,6)
  if j>=2:
   for r in [0,1]:writeX(('三月初九','八月十七')[r],269,478+r*71,41,'903927',True,E(1.98+r*.43,2.48+r*.48,f))
   if j==3:pointX(410-98*u,597-45*u,1.21,-48)
  push(113,493);c.scale(1-1.83*q,1)
  ov(154,0,154,154,'e4a04d');ov(154,0,141,141,'fbd582',1,4);crest(154,0,2.54);pop()
 elif i==602:
  if j<=1:
   phoneX(261,456,2.1,'请取号')
   pointX(465-193*u,589-44*u,1.51,-57,1,.41,'a')
  else:
   q=E(2,4.23,f)
   obj('椅',391,561,.94,23*(1-q))
   starPlayer(t,'a',163,402,.86,.16+.42*q,.43,3,6)
   starPlayer(t,'z',379,314+91*q,.86,.68,-.51,3,-9*q,'palm',q)
   tableX(691);obj('纸',234,721,.92,-6)
   if j==5:penX(209+59*u,684+9*sin(22*u),.88)
 elif i==610:
  if j<=1:
   starPlayer(t,'z',266,406,1.23,.13,.54,4,7,'hold',1)
   medpage(271,673,.89,0)
  else:
   layerX('clock',False)
   q=E(1.99,3.73,f)
   push(270,482,1,-9*(1-q))
   if j==5:c.scale(1-2*u,1)
   medpage(0,0,1.41,q)
   for d in [-1,1]:sheetHand(t,197*d,126,1.26,d,True,.97,True,True)
   pop()
   if j==6:gearX(271,525,.91,126*t)
 elif i==611:clocksRow(j,u)
 elif i==612:
  q=E(2.79,5.29,f)
  for d in [-1,1]:
   x=251+d*(119+31*(1-q))+65*(u-.5)
   starPlayer(t if d<0 else t+.5*(1-q),'h' if d<0 else 'j',x,352,.71,.47,-.52*d,2 if d<0 else 4-6*q,5*d,'rest' if d<0 else 'palm',1-q,age=7 if d<0 else 4,step=.71)
   if d>0 and q<1:phoneX(x-53,462+153*q,.45*(1-q*.84),'晴',u)
  if j>=4:
   for d in [-1,1]:sparrow(410-264*u+87*d,247+21*sin(3*t)+18*d,.46,5,False,.76,-1)
 elif i==620:
  tableX(516)
  q=E(1,5.79,f)
  for r in range(11-int(q*10)):boxX(262,377-r*5,291,299,'ffe3a2','9c4b2d')
  wallPage(260,372-45*(1-q),1.2,1+int(11*q),11+int(17*q))
  boxX(264,666,371,179,'f8d79e','b6241e',4,8)
  writeX('余 额',177,633,28,'bb2421',True)
  writeX(str(13750+int(38*q)*1147)+'.00',304,707,41)
  if j in (1,4):penX(249+165*u,707,.81)
  if j==6:wallPage(172+77*u,471+285*u,.91,12,28)
 elif i==621:
  if j in (0,1):
   boxX(274,485,398,523,'fff0b9','6d382f',5);writeX('使用说明',268,327,52,'8c1822',True)
   qrDrawing(270,519,1.21)
  else:
   phoneX(271,471,2.31,' ')
   qrDrawing(272,465,1.02)
   ln(115,357+221*u,423,357+221*u,'d94523',1,5)
   writeX('请扫码',271,273,41,'ffe5a7',True)
   if j==5:pointX(402,587-131*u,1.29,-44)
   if j==6:
    k=1.12+4.91*u
    qrDrawing(271,457,k);qrDrawing(271,457,.71*k)
 elif i==622:
  q=E(.21,3.71,f)
  seedTree(274,572,2.02,4*sin(t))
  for r in range(17):
   if q:petal61(287+165*cos(r*18),349+111*sin(4*r),(.91+.37*sin(r))*q,r*19+4*t,'d73226')
  d=E(1.9,4.85,f)
  if j>=5:
   for a in [-1,1]:starPlayer(t,'h' if a<0 else 'a',266+a*107,498,.62,.69,.21*a,-4,4,'heart',u)
  push(267,748);c.scale(cos(pi*d),1);longSeat(0,0,1.31);pop()
 elif i==630:
  if j<=1:
   obj('盒',274,578,1.71)
   keyX(221,619,1.24,61+117*f)
  else:
   tableX(172)
   boxX(270,464,492,521,'8b4028','e7a55a',9,15)
   boxX(265,491,411,409,'ffe7af','b26831')
   brushBird(282,489,1.62,.01)
   if j in (3,4):pointX(111+126*u,544-91*u,1.32,27,-1,.12)
   if j>=6:penX(217+133*(1-u),483+39*cos(3*u),1.09)
 elif i==631:
  if j in (0,3,6):
   timepiece(259,445,3.31,0,4.0-12/360)
   if j==6:pointX(397-41*u,619-93*u,1.17,-39,1,.22,'h')
  else:
   layerX('room',j>3)
   starPlayer(t,'h',268,365,1.51,-.11,.29,3,2,'watch',u,closed=(1-u) if j==1 else 0)
   if j==7:obj('工牌',311,605,.67,7)
 elif i==632:
  if j in (0,1):
   cycleX(235,642,1.53,161*t)
   if j==1:pointX(358,466,1.13,-41,1,.46,'j')
  else:
   q=E(2,4.56,f)
   starPlayer(t,'j',363,413,.65,.76,-.36,1,-8,'wave',u)
   starPlayer(t,'h',136-(1-q)*384,397,.69,.71,.41,-1,5,'wave',u,step=.7)
   cycleX(286+91*E(5,7,f),712,1.28,214*t)
