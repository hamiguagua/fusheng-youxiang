# 第八季。把早年出现过的物件一件件交还给孩子。
def wistFlower(x,y,k,rot=0,colr='7768aa'):
 push(x,y,k,rot)
 for r in range(5):
  push(0,0,1,72*r)
  path('M0 3 Q-77 -76 -5 -85 Q53 -81 45 -44Z',colr)
  path('M-3 0 L-8 -63 L6 -19 L26 -36Z','ffedc2',.72)
  pop()
 ov(0,0,17,17,'fceab3');ov(0,0,9,10,'ce5423');pop()
def dishX(x,y,k):
 push(x,y,k)
 ov(0,0,144,76,'edd99f');ov(0,-9,146,74,'fff3c5')
 for r in range(2):ov(0,-11,115+21*r,56+11*r,'316678',1,3)
 for r in range(29):
  push(86*sin(7*r)*sin(9*r),-16+35*cos(r*97),1,67*r)
  inked('M-19 -1 Q-18 -13 -1 -9 C10 -19 29 -4 12 8 Q6 13 -1 8 Q-15 14 -19 -1Z','a34124','693526',1)
  ln(-12,0,-7,-3,'ffc481',.78,2);pop()
 pop()
def seedBag(x,y,k,q=1):
 push(x,y,k)
 boxX(0,0,173,218,'f5cd87','743323',5)
 for r in range(11):ln(-76+r*14,-89,-71+r*14,-89,'933821',1,2)
 if q>0:
  path('M-12 68 Q-2 9 19 -47 M0 49 L41 18 M-1 31 L-41 11','387b4d',q,5)
  wistFlower(9,-24,.5*q,3,'bf342d')
 pop()
def sweetX(x,y,k,rot=0):
 push(x,y,k,rot)
 for d in [-1,1]:
  push();c.scale(d,1)
  inked('M39 -21 L109 -47 L101 -16 L119 16 L102 44 L42 19Z','bb2520')
  path('M59 7 L99 23 M56 -4 L95 -17','f4cc7a',1,3);pop()
 boxX(0,1,127,88,'ffce75','9a271e',23)
 petal61(0,0,2.61,13,'b11b21','f8d983');pop()
def lanternWheel(x,y,k,q=0):
 push(x,y,k)
 ln(0,-288,0,-105,'843927',1,5)
 glow(0,-9,181,'ff9f2e',.62)
 boxX(0,0,237,216,'f8b747','7d1c21',9,6)
 c.save();c.clipRect(s.Rect.MakeXYWH(-113,-96,226,186))
 rect(-118,-99,242,194,'ffda88')
 for r in range(4):
  b=(r*96+q)%376-181
  push(b,14,.37,2)
  if r%2:silhouette(0,-33,1,2,False,'60282a')
  else:brushBird(0,1,.99,.81)
  pop()
 pop()
 for d in [-1,1]:
  boxX(0,102*d,263,24,'992321','582526')
  boxX(0,121*d,229,12,'d66a29')
  for r in [0,1]:
   x=(108-74*r)*d
   boxX(x,0,8,192,'c6311e')
   ln(x,119,x,176,'a62a1b',1,5);ov(x,174,7,24,'d3431e')
 crest(0,116,.7);pop()
def fishingX(x,y,k,a=0):
 push(x,y,k,a)
 stroke(-102,123,-91,58,27,-126,77,-126,'492629',1,12)
 stroke(-102,123,-91,58,27,-126,77,-126,'d09949',1,6)
 stroke(77,-126,126,-142,132,-161,101,82,'e3bb78',1,2)
 ov(101,69,7,26,'faf3c4');ov(101,55,7,13,'e23521');pop()
def propEnd(a,v):
 if a=='话筒':
  ov(0,102,74,16,'131927');boxX(0,17,16,178,'444451')
  ov(0,-78,41,71,'182136');ov(0,-74,36,56,'afaba1')
  for r in range(7):ln(-28,-116+13*r,28,-116+13*r,'27334a',1,5)
 elif a=='牵牛花':
  path('M0 139 Q-66 16 41 -42 Q97 -47 83 -141','488044',1,6)
  path('M-7 66 Q-27 1 -85 31 Q-123 103 -28 109Z','20704d')
  wistFlower(16,-28,.91,11)
 elif a=='花生':dishX(0,0,.91)
 elif a=='欠条':cardX(0,0,.89,'为了你','',True)
 elif a=='木牌':
  boxX(0,0,277,145,'a75326','5c2022',7,4)
  path('M-91 -52 L0 -147 L91 -53','b7783b',1,6)
  writeX('旧物修理',0,19,48,'ffe297',True)
 elif a=='钓竿':fishingX(0,0,.94)
 elif a=='走马灯':lanternWheel(0,0,.79,T0*22)
 elif a=='糖':sweetX(0,0,1.04,-18)
 elif a=='花籽':seedBag(0,0,1.03)
 else:raise KeyError(a)
def drawPairFinal(j,u):
 t=T0;f=j+u;i=N
 if i==672 and j<=2:
  for d in [-1,1]:
   q=E(0,2.41,f)
   starPlayer(t,'z' if d<0 else 'r',162 if d<0 else 699-318*q,411,.85,.74,-d*.51,2,4,'wave' if d<0 else 'heart',u,step=(1-q) if d>0 else 0)
   obj('课桌',270+d*(221-85*q),724,1.13)
  return
 tableX(101)
 if i==652:
  q=min(1,f/7)
  if j<=4:
   for r in range(5):boxX(269+r*3,468+r*4,418,523,'d09954','9a5728')
   boxX(260,462,407,506,'ffefc3')
   b=7+round(63*min(1,f/4.5))
   writeX(str(b)+' 岁',354,659,27,'773226',True)
   push(269,451,1.39,16*sin(j*13));c.scale(1,.91+.16*cos(j*8))
   if j%2:brushBird(1,0,1,.41+.57*sin(t)**2)
   else:sparrow(-11,14,1.11+.19*sin(j),-6,False,.62)
   pop()
   a=E(.61,.97,V)
   if a>.01:
    push(58,462);c.scale(a,1);boxX(202,0,406,499,'f5d291','c27a42');pop()
  else:
   layerX('hills',True)
   for r in range(12):
    x=95*(r%4)-516+321*(j-5+u)
    sparrow(x,266+148*(r//4)+44*sin(t*1.9+r),.63+.069*(r%5),6*cos(r),False,.83)
  return
 if i==672:
  boxX(256,444,514,447,'ffedb6','cc8542')
  q=E(2.68,5.45,f)
  goldTrace([(31,555),(106,411),(164,457),(259,321),(329,378),(397,264),(491,376)],q,'246561',7,.92,q<.99)
  if j>=4:
   a=E(4.4,6.8,f)
   goldTrace([(462,535),(389,502),(287,558),(264,589),(297,605),(349,609)],a,'48918c',9,.84,a<.98,21)
   if j>=6:
    sparrow(145,358,.66,4,False,.93)
    obj('船',281,559,.47)
  return
 if j==0 and i==720:
  doubleX('z','g',.38,.71,'heart','wave',.88);return
 boxX(269,466,463,489,'ffedc0','d4833e',4,4)
 brushBird(285,477,1.37,.89 if i==720 else .01)
 if i==650:
  q=E(1.28,5.25,f)
  a=[(270,471),(216,439),(203,434),(199,446),(186,403),(154,426),(86,415),(113,437),(89,445),(139,469),(195,496),(251,507)]
  goldTrace(a,q,'a8231c',5,.93,j<6,19+6*sin(t*11)*(j==2))
  if j==6:sparrow(242+71*u,473-156*u,1,3,False,.93)
 else:
  q=E(.76,3.64,f)
  pts=[(299,474),(303,426),(339,357),(388,322),(373,359),(402,346),(380,403),(348,452),(329,468)]
  goldTrace(pts,q,'b22521',5.6,.84,j<=2,21)
  if j>=3:
   h=E(3,4.74,f)-E(4.9,6.71,f)
   x=226-126*E(5.22,6.98,f)
   y=753-359*h
   obj('尺',x,y,1.25,-17*h)
   if j<6:pointX(x+113,y+24-31*h,1.03,-36,1,.31,'z')
  if j==7:
   if u>.78:glow(372,341,100,'ffcb4b',.43*(u-.78)*4.5)
   for r in range(7):petal61(47+(r*73)%463,827-(271*u+r*77)%687,.54,t*67+14*r)
def lastShot(j,u):
 t=T0;i=N;f=j+u
 if i in (650,652,672,720):drawPairFinal(j,u);return
 if i==640:
  if j<=1:
   tableX(262);obj('盒',288,604,1.73)
   for r in range(4):
    v=E(.31*r,.51+.34*r,f)
    cardX(87+r*121,301+295*v,.49,['证','奖','聘','章'][r],'',True,(1-v)*r*16)
   if j==1:boxX(262,609,457,204,'a84c2b','5e2d2b',5);lockX(275,653,1.1)
  else:
   starPlayer(t,'z',270,365,1.27,.03+.7*u,.38,3,5,'hold',1)
   for r in range(7):
    x=269+118*sin(r*7);y=532+58*cos(17*r)+352*(1-E(2,4.53,f))
    ln(278,771,x,y,'37623e',1,7)
    wistFlower(x,y,.55,t*9+r*17,['c83222','f7ad27','fff0a3'][r%3])
   path('M159 641 L364 641 L306 861 L229 856Z','d48b43')
   petal61(269,715,2.7,7)
 elif i==641:
  if j<=1:
   starPlayer(t,'j',274,362,.84,.69,.3,-1,2,'heart',u,voiceX(),age=5)
   tableX(606);obj('话筒',231,504,.87)
   crowdX(5,817)
  else:
   tableX(216);ov(269,456,121,63,'4b1b22',.56);ov(271,456,117,62,'c17e43',.71,2)
   if j<5:
    foreX(276,811-241*E(1.9,3.99,f),1.61,2,1,.63*E(2,4,f),.22,'h',watch=True)
   else:
    a=(f-5)*pi;pointX(269+119*cos(a),456+59*sin(a),1.31,-27,1,.48,'h')
 elif i==642:
  if j<=2:
   for r in range(j+1):starPlayer(t,['a','f','j'][r],86+179*r,409,.69,.54,.26,2,3,'wave',u)
  else:
   tableX(190)
   for r in range(4):
    a=r*pi*.5+.71
    q=E(2.93+.39*r,3.59+.37*r,f)
    jarCup(274+164*sin(a),509+177*cos(a)-615*(1-q),.94,0,1,True)
   kettle(282,491,1.11,19*cos(3*t))
   if j>=5:
    for r in range(4):ov(274+164*sin(r*1.57+.71)+9*sin(t*2),378+177*cos(r*1.57+.71)-55*u,9,41,'fbebc4',.34)
 elif i==651:
  if j in (0,2,4):clocksRow(min(j,2),u)
  else:
   starPlayer(t,'h',275,364,1.22,.41-.81*E(1.51,6.8,f),.29,4,8,'watch',u)
   tableX(668);phoneX(258,734,.84,' ',0,71)
   if j==6:tint('07132a',.32*u)
 elif i==660:
  q=f/8
  rect(0,648,545,313,'c58842')
  ov(114+308*q,736,66+23*q,34,'422c34',.37)
  ln(255,637,114+308*q,736,'422c34',.31,7)
  for r in range(5):
   path('M269 668 C255 521 394 406 244 308 Q102 165 163 0','2c6751',1,5)
   if r%2==0:
    push(234+62*cos(5*r),197+98*r,1,24*r);path('M0 5 Q-74 5 -65 -49 Q-48 -88 -11 -42 Q9 -81 39 -51 Q74 -4 0 5Z','27734d');pop()
  wistFlower(255,401,1.41,34+11*sin(t*.61))
  tint('182753',.49*q)
  if j in (3,7):sparrow(407,629,.69,2*cos(t*3))
 elif i in (661,692):
  happy=i==692
  if happy:
   for r in range(min(5,j+1)):starPlayer(t,['z','j','s','m','h'][r],66+109*r,337+73*(r%2),.53,.71,.26,1,4,'wave',u)
  elif j<=2:
   starPlayer(t,'h',265,354,1.06,.28-.37*u,.11,2,6,'palm',u)
  else:obj('椅',269,384,1.44)
  tableX(489);dishX(263,622,1.11)
  if happy:trayX(263,671,.81,t*.2,True)
  for r in range(min(6,1+j) if happy else 2):
   a=pi*r/(3 if happy else 1);x=269+206*sin(a);y=638-137*cos(a)
   jarCup(x+75*cos(a),y,.56)
   push(x,y,.82 if happy else 1,a*57)
   for d in [-1,1]:ln(-111,6*d,76,9*d,'75272a',1,7);ln(-111,6*d,-26,6*d,'fbba61',1,2)
   pop()
  if not happy and j==4:foreX(443+233*u,572,1.17,-69,-1,.24,.17,'h',watch=True)
 elif i==662:
  for r in range(3):
   x=44+227*r;seedTree(x,626,1.76,5*sin(t+r))
   for b in range(8):petal61(x+85*cos(b),351+59*sin(6.6*b+r),1.28,r*45+b*23,['f6957b','fff7db','ecbf32'][r])
  x=124+298*E(0,5.42,f)
  if j>=5:
   for d in [-1,1]:starPlayer(t,'h' if d<0 else 'a',x+66*d-39,549,.49,.52,-d*.59,-3,5)
  longSeat(x-26,761,.83)
 elif i==670:
  if j<=2:
   for r in range(5):cardX(58+98*r,472+69*cos(t+r),.79,'为了你','',True,19*cos(t+r))
  else:
   tableX(356);ov(265,576,254,192,'814021');ov(267,557,242,171,'55908b')
   for r in range(18):
    x=273+144*cos(r*7+t);y=547+73*sin(r*3+t)
    push(x,y,1,63*r+91*t)
    boxX(0,0,72,51,'ffefbd','d28c4a')
    if j<5:writeX('你' if r%2 else '为',0,9,21,'9d2b26',True)
    pop()
   if j>=5:
    q=E(5,7.4,f)
    boxX(273,552-q*86,331,166+252*q,'ffe8b1','b27b36')
    if j==7:embraceX(273,475,1.51,lambda:boxX(0,0,218,289,'ffe8b1','be884c'))
 elif i==671:
  if j<=2:
   push(286,457,1.57)
   a=E(.24,1.61,f);c.scale(abs(1-2*a),1)
   if a<.5:boxX(0,0,255,142,'9a4025');writeX('价目表',0,17,51,'ffe397',True)
   else:obj('木牌',0,0,1)
   pop()
  else:
   starPlayer(t,'h',273,384,1.06,.68,-.41,3,5,'palm',u)
   tableX(654);obj(['钟','盒','木马','自行车','旧表'][j-3],268,656,1.18,-3)
 else:lastB(j,u)
def inLaterYears(j,u):
 t=T0;f=j+u
 if j==0:
  lanternWheel(266,452,1.48,54*t);return
 # 灯笼的亮面在银幕中央打开，六幅回忆在同一根灯骨内转过去。
 rect(19,208,502,521,'8c211a');rect(32,222,476,487,'ffca75')
 c.save();c.clipRect(s.Rect.MakeXYWH(43,239,454,453))
 v=E(.67,.99,V) if j<6 else 0
 for r in range(2 if v else 1):
  a=min(6,r+j)
  push(270+454*(r-v),438)
  rect(-228,-217,456,472,'ffe3a2')
  for d in [-1,1]:rect(222*d-4,-222,8,553,'ce3c1d')
  if a==1:
   starPlayer(t,'z',-71,-30,.63,.47,.62,3,7,'hand',u,age=1);dragon(109,9,.82,12)
  elif a==2:
   starPlayer(t,'z',2,-62,.83,-.26,.14,3,4,'heart',u,age=2);obj('卷',73,146,.55)
  elif a==3:
   starPlayer(t,'z',4,-54,.78,.43,.56,3,8,'pin',u,age=3);obj('相机',1,156,.68)
  elif a==4:
   starPlayer(t,'z',-21,-52,.96,-.18,-.42,-2,-2,'watch',u,age=4);obj('光',63,131,.62)
  elif a==5:
   starPlayer(t,'z',4,-46,.94,.33,-.41,4,7,'hold',1,age=5);obj('钥匙',1,143,.79)
  else:
   starPlayer(t,'r',105,-7,.82,.66,-.62,3,-6,'wave',u,age=2)
   starPlayer(t,'z',-94,0,.83,.64,.29,2,8,'heart',u,age=2)
   obj('课桌',0,237,1.76)
  pop()
 pop()
 for d in [-1,1]:
  ln(270+209*d,171,270+209*d,861,'d35524',1,7)
  ov(270+209*d,847,11,37,'ac2424')
 for b in [222,709]:
  boxX(270,b,548,38,'b7241c','5c2027',5)
  for r in range(10):petal61(19+r*56,b,.88,17*r,'ffce62')
 glow(270,458,282,'ffcc56',.13+.05*sin(4*t))
 if j==7:tint('291837',.25*u)
def boxLast(j,u):
 t=T0;f=j+u
 tableX(86);boxX(272,482,498,616,'733122','d47c31',21,11)
 boxX(272,480,448,570,'481f22','af571e',7)
 boxX(272,482,373,451,'f4db9f','a35a28')
 brushBird(276,455,1.31,1)
 for r in range(2):
  push(161+13*r,643+21*r,1,-23)
  boxX(0,0,126,11,'ffda65','873a23',5)
  ov(-56,0,8,8,'ffe881');pop()
 for r,(a,x,y) in enumerate([('名片',127,429),('书',268,444),('喜',212,387),('巾',334,639),('尺',251,534),('盒',216,484)]):
  q=E(5-r,5.99-r,f)
  if q<1:obj(a,x+((r%2)*2-1)*591*q,y-149*q,1.26,16*cos(42*r)+21*q)
 if j in (1,3,4,5):foreX(458+306*u,715-149*u,1.22,-54,-1,.4,.13,'z')
 if j==6:pointX(231-41*u,716-63*u,1.09,-27)
 if j>=7:
  glow(148,616,69,'ffda69',.57)
  if j==8:
   leaf(463-144*u,185+511*u,.92,247*u,t)
def gramSwing(j,u):
 t=T0;f=j+u
 if j<2:
  scaleX(272,546,1.27,-13+13*E(.7,2,f))
  if j==1:pointX(108-55*u,557-104*u,1.09,-2,-1,.19,'h')
  return
 q=E(1.98,4.32,f)
 boxX(270,493,34,636,'924126','672020')
 boxX(271,331,211+258*q,41,'c77132','501e1a',7,4)
 for d in [-1,1]:
  a=E(2.37,4.89,f)
  x=271+d*(65+81*q)
  ov(x,332,13,13,'ffcf78')
  push(x,346,1,d*13*sin(2.29*t)*E(4.89,7.4,f))
  c.scale(1,max(.01,a))
  for sign in [-1,1]:ln(0,0,sign*67,315,'66362b',1,6)
  boxX(0,326,162,19,'cf672d')
  if j>=5:
   if d>0:sparrow(8,283,.73,7,True)
   else:starPlayer(t,'b',3,132,.51,.84,.47,0,7,'both',.52)
  pop()
 if j==7:
  for r in range(15):leaf(49*r+73*u,((t*42+177*r)%941),.6,r*64+t*36,t)
def riverRoad(j,u,closing=False):
 t=T0;f=j+u
 if closing and j>=3:
  q=E(3,6.38,f)
  tableX(193)
  boxX(270,486,447,514,'ffebae','7c4227',7,5)
  for r in range(4):
   stroke(46,603+r*23,274,531-r*63,294,652-r*51,479,551-73*r,'77a78b',.56,3)
  pony(246,624,1.11,1,6*sin(t))
  if j>=6:
   a=E(6,7.37,f)
   sparrow(541-314*a,247+185*a,.77,6*(1-a),a>.92,.98,-1)
  if q<1:
   push(277-328*q,451-347*q,1,-24+33*q)
   path('M-287 -172 C-81 -309 107 -106 286 -213 L291 153 Q169 207 -83 122 L-301 172Z','b01e23')
   path('M-292 104 Q-92 57 91 101 Q197 133 296 86 L296 141 Q193 192 17 141 Q-121 101 -296 161Z','dc3a22')
   for r in range(11):petal61(-256+r*49,95+31*cos(.41*r),.91,-11+r*16,'ffd46c')
   pop()
  if j==8:
   for r in range(12):leaf((63*r+89*u)%571,129+((t*61+r*111)%695),.41+.093*(r%4),r*17+138*u,t)
   glow(253,456,242,'ffcf4a',.23)
  return
 z=E(.48,3.53,f) if closing else E(2.09,6.89,f)
 if j<2 and not closing:
  for d in [-1,1]:
   starPlayer(t,'z' if d<0 else 'h',266+109*d,414,.79,.47,-d*.34,-3,1,'heart',u)
  longSeat(265,716,1.32)
 else:
  layerX('hills',True)
  path('M-42 981 L332 491 L391 493 L507 966Z','d99c45')
  for d in [-1,1]:
   x=295+(32+96*z)*d;y=526+42*z
   starPlayer(t,'b' if d>0 else 'g',x,y,.31+.61*z,.88,-.35*d,1,5*d,'wave',.7+.26*sin(4*t),step=1)
   if j>=5 and not closing:ov(x+40,783,37,9,'743420',.2)
  if j>=6 and not closing:
   for d in [-1,1]:silhouette(262+257*d,711,.97,-4*d,True,'354851')
 for r in range(13):leaf((r*81+133*u)%593,((r*129+t*43)%934),.53+.31*cos(r),r*97+124*u,t)
def lastB(j,u):
 i=N;t=T0;f=j+u
 if i==680:
  q=E(2.3,4.43,f)
  if j<=1:starPlayer(t,'b',295-94*u,494,.82,-.54,.43,-3,7,'fear',u)
  else:
   if j>=4:starPlayer(t,'b',39+359*E(4,8,f),539,.73,.62,.67,-3,3,step=.91)
   if j<5:
    starPlayer(t,'z',414,331,1.02,.64,-.68,4,-7,'palm',u)
    boxX(321,670,453,76,'8f3927','472029')
    x=276-132*q
    lamp5(t,x,625,.79,.83,0)
    glow(x,537,112+176*q,'ffc25b',.39)
   else:
    boxX(75,427,176,35,'762825','321c2b')
    lamp5(t,103,408,.57,.78,0)
    glow(140,429,231,'ffcb61',.36)
 elif i in (681,721):
  if i==681 and j in (2,3,4):
   tableX(65);wheel(268,463,3.04,73*(1-E(2,3.68,f)))
   ov(268,463,69,69,'edac4d');writeX('梁',268,495,87,'86251c',True,E(2.54,3.56,f))
   if j==3:pointX(403-85*u,539-48*u,1.11,-31,1,.21,'h')
   return
  if i==721 and j<=2:
   if j==0:
    starPlayer(t,'h',256,389,1.2,.09,.49,3,4,'watch',1)
   else:
    tableX(665);q=E(.79,2.59,f)
    timepiece(271,374+248*q,1.91,70*q,2.86)
    if j==1:foreX(479-94*q,433+231*q,1.26,-73,-1,.43,.12,'h')
   return
  if i==681 and j==5:layerX('tree',True)
  if i==721 and j>=3:layerX('garden',True)
  child=(i==681 and j==5)
  if child:
   starPlayer(t,'h',87+291*u,491,.75,.74,.59,-2,8,age=1,step=.94)
  else:
   q=E(3.71,5.61,f) if i==721 else 1
   starPlayer(t,'h',123-314*(1-q)+31*u,357,.61,.71,.46,2,3,'wave' if j==4 else 'heart',u,step=.42*q)
   starPlayer(t,'b',309+59*u,501,.61,.64,-.67,-3,-4,'palm',u,step=.79)
  x=174+301*u if child else 283+81*u
  pony(x,809,1.01,1,t*73)
 elif i==682:
  if j<=2:
   tableX(219)
   timepiece(261,478,2.53,-8,2.81+.06*max(0,f-1))
   if j<2:gearX(369-107*u,312+142*u,.63,96*t)
  elif j in (3,4):
   q=E(3,5,f)
   foreX(81+151*q,509,1.43,81,1,.52,.11,'h')
   foreX(469-108*q,608,1.17,-69,-1,.39,.07,'b')
   timepiece(167+143*q,493,1.11,68,t/81)
  else:
   starPlayer(t,'b',251,428,1.66,.71,.51,3,22*u,'heart',1,closed=.47*u)
   timepiece(391,479,.83,8,t/121)
 elif i==690:
  if j in (2,3):
   obj('伞',336-158*u,503,1.31,-11+12*u)
   foreX(509-153*u,664,1.27,-88,-1,.49,.11,'z')
  else:
   z=E(3.2,6.78,f)
   starPlayer(t,'z',114,367,.71,.46,.58,1,4,'wave',u)
   starPlayer(t,'r',357+316*z,386,.64,.74,-.64,-2,-8,'palm',u,age=5,step=z)
   if j>=4:
    obj('伞',339+316*z,244,1.21,7)
    rain(t,77,.47)
 elif i==691:
  if j<4:
   doubleX('h','j',.54,.81,'palm','heart',.94)
   if j>=2:fishingX(319-77*u,484,1.47,-13)
  else:
   for d in [-1,1]:
    starPlayer(t,'h' if d<0 else 'j',253+131*d,396,.53,.6,.83,3,7,'palm',u)
    fishingX(247+121*d,524,1.11,11+.74*sin(4*t))
   for r in range(3):ov(296,808,57+54*r+38*u,14+13*r,'ffcf67',.6,3)
   if j==6:ov(243,791,41,19,'ffe095')
 elif i==700:inLaterYears(j,u)
 elif i==701:
  if j<3:
   tableX(49);push(267,293,1.76);grownCoat(t,True,6);pop()
   boxX(335,642,169,157,'132d4c','d49745',4)
   sweetX(341,657-186*E(1,3,f),.52,14)
   if j>0:pointX(377,667-186*u,.96,-72)
  elif j==3:
   foreX(267,676,1.76,7,1,.06,.1,'h',watch=True)
   sweetX(274,547,.67,-18)
  else:
   starPlayer(t,'h',185,382,1.13,-.83,.33,2,-4,'heart',1,tears=.94)
   starPlayer(t,'j',401,446,.73,-.29,-.65,-3,-9,'palm',u,age=5)
   if j==6:glow(256,613,163,'ffbd59',.19)
 elif i==702:
  if j<3:
   tableX(81);seedBag(260,473,1.94,E(.46,2.6,f))
   if j==1:penX(271+74*cos(3*u),449+14*sin(12*u),1.04)
  elif j<=4:
   for r in range(15):
    x=61+r*34;y=639+74*sin(17*r)
    ov(x,y-356*(1-E(3.1+r*.06,4.16+r*.05,f)),6,9,'702622')
   if j==4:pailX(387,391,1.17)
  else:
   for r in range(21):
    q=E(4.6+r*.11,5.8+r*.11,f)
    x=(r*127)%533;y=831-105*(r%4)
    ln(x,931,x,y,'33653f',1,5)
    if q:wistFlower(x,y,.42*q,16*r+6*sin(t),['bf2a1d','ffc24e','fff7b1','6364aa'][r%4])
 elif i==710:boxLast(j,u)
 elif i==711:gramSwing(j,u)
 elif i in (712,722):riverRoad(j,u,i==722)
 else:raise KeyError((i,j))
