# 第五季。灯烛、信件、钥匙和人的时间。
def cakeX(x,y,k,n=3,melt=0,out=False):
 push(x,y,k)
 ov(0,65,137,44,'a85332');ov(0,61,134,42,'ffe2ab')
 push(0,45);c.scale(1+.21*melt,1-.79*melt);c.translate(0,-45)
 boxX(0,15,220,86,'ed9b56','823725',22)
 ov(0,44,110,33,'ea8d52');ov(0,-27,112,41,'ffeaba')
 for r in range(11):
  xx=-100+r*20
  ov(xx,-12+19*sin(pi*r/10),11,12+6*cos(5*r),'fff0bd')
 for r in range(n):
  xx=0 if n==1 else -84+r*168/(n-1);a=12*cos(17*r)
  rect(xx-5,-81+a,10,52,'bd2421')
  for m in range(3):ln(xx-5,-73+a+m*14,xx+5,-81+a+m*14,'ffe0a1',1,3)
  if not out:
   ov(xx,-95+a,6+1.3*sin(T0*8+r),14,'efa425');glow(xx,-96+a,49,'ffac27',.86);ov(xx,-91+a,3,9,'fff29d')
 pop();pop()
def keyX(x,y,k,rot=0):
 push(x,y,k,rot)
 path('M-31 0 L102 0 M81 0 L81 31 M103 0 L103 23','773123',1,24)
 path('M-31 0 L102 0 M81 0 L81 31 M103 0 L103 23','ffbd4c',1,16)
 for r,colr in [(23,'6a3222'),(16,'f8be4f'),(3,'ffe8a0')]:ov(-61,0,41,41,colr,1,r)
 pop()
def scaleX(x,y,k,a=0,papers=0,extras=False):
 push(x,y,k)
 boxX(0,96,173,29,'a63d20','592422',8);boxX(0,6,22,189,'d68637')
 ov(0,-79,35,35,'ffda94');ov(0,-79,28,28,'3a4c49');ln(0,-79,a*1.13,-102,'ffe095',1,4)
 push(0,-63,1,a);boxX(0,0,324,14,'803321','441725',4)
 for d in [-1,1]:
  push(135*d,0,1,-a)
  path('M-58 109 L0 0 L58 109','f8c265',1,4)
  inked('M-75 109 L78 109 Q0 162 -75 109Z','c78438')
  if d==1:
   for r in range(papers):boxX(5*cos(r),98-12*r,149,14,'ffe9af','b9602e')
   if extras:obj('信',0,56-12*papers,.64)
  else:boxX(0,86,59,42,'354b4b','142634',7);ov(0,55,13,12,'3f5962',1,8)
  pop()
 pop();pop()
def tinyCar(x,y,k,q):
 push(x,y,k)
 inked('M-141 1 L-102 -11 Q-67 -99 -18 -89 L57 -86 Q86 -81 108 -23 L141 -5 L146 51 L-139 49Z','ae211f')
 inked('M-84 -18 Q-62 -87 -13 -78 L44 -76 Q77 -67 90 -21Z','224458')
 path('M-74 -24 Q-47 -69 -9 -69 L-16 -22Z','79a595')
 rect(9,-81,8,62,'9b1820')
 for d in (-1,1):
  x=82*d;ov(x,48,32,32,'111c2a');ov(x,48,21,21,'a78665')
  for r in range(4):ln(x,48,x+17*cos(q+r*pi/2),48+17*sin(q+r*pi/2),ink,1,4)
  ov(134*d,9,12,11,'fcdf86')
 ln(-104,26,108,26,'fb903a',1,4)
 pop()
def easelX(x,y,k,full=True,ang=0):
 push(x,y,k,ang)
 for d in [-1,1]:ln(0,-142,101*d,145,'843828',1,16);ln(0,-142,101*d,145,'db8542',1,8)
 boxX(0,43,258,20,'c96631')
 if full:obj('画',0,-35,.88)
 pop()
def parcel(x,y,k,colr='963021',th=0):
 push(x,y,k,th)
 boxX(0,-74,104,62,'633428','542526',15)
 boxX(0,-69,81,39,'b77844')
 boxX(0,0,233,151,colr,'482324',22,5)
 for d in (-1,1):
  boxX(d*72,0,21,150,'e1993f','643122')
  boxX(d*72,11,29,24,'f7ca70')
 crest(0,0,.91);pop()
def happyPair(x,y,k,q='ffcf5c',a=1):
 push(x,y,k)
 for d in [-1,1]:
  push(27*d,0)
  path('M-25 -36 L25 -36 M0 -43 L0 -26 M-19 -26 L19 -26 M-17 -17 L17 -17 L17 -5 L-17 -5Z M-11 -5 L-8 7 M11 -5 L8 7 M-25 7 L25 7 M-18 17 L18 17 L18 35 L-18 35Z',q,a,5)
  pop()
 pop()
def propFamily(a,v):
 if a=='钥匙':keyX(0,0,1,41)
 elif a=='蛋糕':cakeX(0,12,.99,5)
 elif a=='秤':scaleX(0,0,.71,11,0,True)
 elif a=='晚香玉':
  potted(0,19,.85,.12,1)
  for j in range(4):
   x=-53+34*j+7*sin(T0*2+j)
   stroke(0,38,x*.5,-51,x,-19,x,-103+12*sin(j*9),'154b4b',1,6)
   ov(x,-109+12*sin(j*9),8,21,'e3ed98');ov(x+4,-103+12*sin(j*9),6,14,'b8d66e')
 elif a=='伞':
  path('M-43 65 Q-42 140 0 87 L0 -119','c67831',1,8)
  inked('M-134 -15 Q-13 -177 133 -15 Q89 -41 68 -9 Q29 -38 0 -5 Q-39 -28 -73 -8 Q-101 -39 -134 -15Z','bd2425')
  for x in [-68,0,68]:stroke(0,-92,x*.76,-75,x,-36,x,-9,'f8b24b',1,4)
 elif a=='汽车':tinyCar(0,0,.86,T0)
 elif a in ('房契','婚书','喜','存折'):
  boxX(0,0,177,217,'ae1b20','712621',5)
  boxX(0,0,157,195,'98191e','ffc558',1)
  if a=='喜':happyPair(0,3,1.07)
  else:writeX(a,0,19,43,'ffda77',True)
  crest(0,-58,.69);ln(-52,62,54,62,'ffcf72',1,2)
 elif a=='画架':easelX(0,0,.89)
 elif a=='遥控器':
  boxX(0,0,98,258,'213044','be8243',13)
  for r in range(15):ov(-24+24*(r%3),-36+29*(r//3),8,8,'92b2ad')
  ov(-23,-91,14,14,'e53724')
 elif a=='木柱':
  boxX(0,0,101,278,'a63522','642418')
  for r in range(7):ln(-41+13*r,-111,-30+13*r,111,'e78a43',.51,3)
  for d in [-1,1]:boxX(0,129*d,136,31,'da942b')
 elif a=='行李':parcel(0,0,.91)
 elif a=='画笔':
  push(5,0,1,36)
  boxX(0,-31,21,207,'ba6021');boxX(0,61,30,39,'263939')
  inked('M-12 76 Q-25 92 5 139 Q26 85 14 76Z','11162a');pop()
 else:propSocial(a,v)
def familyShot(j,u):
 i=N;t=T0;f=j+u
 if i in (370,372):
  if i==370:
   starPlayer(t,'z',272,358,1.27,.58-1.1*E(0,5,f),-.43,3,4,'heart',u)
   tableX(668);cakeX(272,689,1.49,min(10,3+j),0,j==6 and u>.49)
   if f>=1:
    boxX(419,216,117,138,'8b1b1f','e8a843',5)
    writeX(str(max(0,6-j)),419,243,77,'ffd777',True)
  else:
   tableX(610)
   if j<3:timepiece(258-506*E(.1,2,f),491,2.31,0,t/2,True)
   if j>0:obj('晚香玉',268+429*(1-E(1,2.7,f)),511,1.41)
   if j==4:layerX('moon',False);obj('晚香玉',288,591,1.96)
   if j==5:
    for r in range(16):petal61((97*r+133*u)%537,887-((r*53+202*u)%633),.61,r*67+89*u,'fff7bc')
 elif i==371:
  if j<2:
   starPlayer(t,'h',173,436,1.08,.67,.67,2,5,'watch',u)
   if j:timepiece(371,607,1.5,3,t*.17)
  else:
   tableX(101);cardX(261,466,1.94,'','相 亲 登 记')
   writeX('住宅面积',177,452,34,'812719')
   writeX('平方米',357,546,27,'6d2c2d')
   if j in (2,3):goldTrace([(94,549),(292,549)],E(2,3.74,f),'622328',3,1.03)
   else:pointX(315-83*u,559,1.42,-24)
 elif i==380:
  starPlayer(t,'z',341,388,1.08,.11-.54*E(1,5,f),-.6,2,4,'heart',u)
  for r in range(5):
   x=((166*r-91*f)%937)-206 if j<3 else -132+233*r
   y=576+129*(r%2)
   obj('伞',x,y,1.34,(-1)**r*12)
   cardX(x,y+51,.47,['一六五','一七八','一五九','一八三','一六二'][r],['余照','张林','沈悦','高志','梁欣'][r],True,7*cos(r))
  if j>2:
   for r in range(2):silhouette(((t*163+459*r)%832)-116,436+58*r,1.12,-21,True)
   rain(t,91,.66)
 elif i==381:
  if j<=1 or j==6:
   if j<=1:forPeopleX(t)
   tinyCar(285-567*(1-E(0,.92,f)),719,1.55,t*3 if j==0 else 0)
   if j==6:glow(483,688,85,'ff9f3b',.49*(1-u))
  else:
   q=E(2.35,4.71,f)
   boxX(290,439,495,536,'162738','97312b',39,25)
   push(324,735,1,-39*q);boxX(-119,-136,227,487,'69332d','372833',45,12);pop()
   starPlayer(t,'h',289-81*q,407+120*q,1.51,.16-.26*q,.48,-2,-32*q,'watch',1-q,closed=q)
   boxX(270,794,598,226,'a82220','5d2025',28)
   rect(67,224,42,446,'fff7b1',.087)
 elif i in (382,391):
  tableX(689,I!=2)
  a=E(.51,2.79,f)
  count=0 if i==382 else min(14,int(14*E(1.33,4.65,f)))
  scaleX(264,547,1.27,(-11+9*a if i==382 else -9+32*a)+.5*sin(4*t),count,True)
  if i==382:
   b=E(2,4.86,f)
   push(425-294*b,539-94*sin(pi*b)+77*b,1,21*b)
   boxX(0,0,54,72,'eeecc9','b13121',1,3);crest(0,0,.61);pop()
   if j in (3,4):pointX(425-294*b,555-94*sin(pi*b)+77*b,.9,-63)
  elif j==5:obj('信',169,774,.94,-8)
 elif i==390:
  doubleX('z','j',-.15,-.29)
  for d in (-1,1):
   k=E(.6 if d<0 else 2.21,4.12 if d<0 else 4.86,f)
   x=270+d*(124+347*(1-k))
   cardX(x,456,1.15,'良缘','庚帖' if d>0 else '生辰',True)
  if j>=5:
   ln(269,291,269,618,'d52423',1,6)
   petal61(269,441,4.8,11*u)
 elif i==392:
  if j<=1:
   for d in (-1,1):starPlayer(t,'r' if d>0 else 'h',187+152*u+92*d,354,.73,.71,-.57*d,0,3,step=.91)
  else:
   boxX(269,689,481,101,'bb5229','683022',7)
   for r in range(4):
    q=E(.72*r+2,1.12*r+3,f)
    if q>.02:potted(81+r*121,586-48*q,.75*q,.37,4)
   if j==6:sparrow(371,392+8*sin(t*3),.82,7,True)
 else:familyB(j,u)
def forPeopleX(t):
 for r in range(4):starPlayer(t,'fmja'[r],97+r*125,382+28*sin(r),.49,.64,.31,3,5*sin(r))
def reunionX(j,u,full):
 t=T0;f=j+u;isH=N==422
 q=E(3.15 if isH else 4.11,4.82 if isH else 5.87,f)
 for b in range(4):
  ch=('m','f','r' if isH else 'j','g')[b]
  starPlayer(t,ch,65+106*b,394+98*(b==3),.55 if b!=3 else .56,.59,.26,2,2)
 starPlayer(t,lead,464+224*(1-q),389,.63,.41,.17,2,0,step=(1-q)*q*4)
 tableX(622);trayX(277,744,.86,t*.14) if full else None
 for a in range(4):
  x=71+a*134;y=793+19*sin(13*a)
  ov(x,y,49,21,'ffe8b2');ov(x,y-3,43,16,'387176',1,3)
 if isH or not full:
  for d in [-1,1]:ln(280,782,279+124*d,1042,'202235',1,16)
  obj('相机',274,767,.83)
 if j in ((5,) if isH else (0,3,6)):tint('fff6d1',.91*flash(V,.57,.076))
def littleCarry(phase):
 q=phase
 x=431-319*q;y=469-47*sin(pi*q)
 push(x,y,1,-12+19*q)
 inked('M-84 -11 Q-76 -98 0 -85 Q81 -88 90 3 L75 129 Q4 226 -63 137Z','e19d41')
 push(0,3,.66);agedHead(T0,True,1,.3,.5,0,0,0,0,.02,0);pop()
 inked('M-81 6 L74 77 Q51 209 -53 136Z','e0562a')
 inked('M88 4 L-62 98 Q-4 211 63 117Z','f5ca7f')
 crest(19,97,.61);pop()
def takeBags(j,u,child):
 t=T0;f=j+u;q=E(2.96,5.77,f)
 if j in (5,6) and (not child or j==5):
  if not child:parcel(211,331,1.78,'974132',4)
  d=7 if child else 96-37*u
  foreX(274,374-d,1.51,181,-1,.34,.11,'h',watch=True)
  foreX(261,614+d,1.14,4,1,.28,.12,'g')
  return
 advance=E(5.98,8,f) if child else 0
 starPlayer(t,'h',179+54*advance,313-24*advance,.74,.62 if child else .52-.92*q,.42,3,9*q if not child else 5,step=advance)
 starPlayer(t,'g',397-41*advance,564-27*advance,.7,.81 if child else .13-.69*q,-.76,-3,-6,'wave',q,step=advance)
 parcel(91,637-18*advance,.71,'214557',-5)
 if child:
  parcel(452+79*(1-q),669+201*(1-q)-37*advance,.44,'b2251d',4)
  if j>=6:ln(311,604-22*advance,343,614-22*advance,'f9c889',1,12)
 else:
  for r in range(3):
   v=E(.6+r*.99,1.49+r*.99,f)
   parcel(251-548*(1-v),642-79*r,.73,['9b1f20','cc6929','be3428'][r],8*cos(r))
def houseDesign(j,u):
 t=T0;f=j+u
 for r in range(2):
  x=139+253*r;z=E(.85*r,1.24+.95*r,f)
  stool(x-537*(1-z),638,.96)
 tableX(727)
 if j>=2:
  d=E(2.1,6.87,f)
  easelX(210+391*d,562,.96,True,-8+12*d)
  if j>=5:
   layerX('door',False);easelX(371,641,.97,True,3)
   if j==6:leaf(272+83*u,431+317*u,1.19,409*u,t)
def familyB(j,u):
 i=N;t=T0;f=j+u
 if i in (400,402):
  if i==402 and j<=2:
   tableX(111);push(282,492,1.12,-6)
   inked('M-178 131 Q-178 -174 177 -112 Q170 122 -178 131Z','23835d')
   path('M-213 172 L156 -94 M-124 104 L-112 -35 M-75 71 L68 59 M-47 46 L-35 -88','7cb575',1,5)
   happyPair(6,0,1,'ffdf77',E(.29,1.88,f));pop()
   if j<2:penX(243+88*u,483+59*sin(4*pi*u),1.09,u)
   else:
    for r in range(8):leaf(214+145*sin(r)+181*u,564-471*u+57*cos(r),.77,217*r+71*u,t)
   return
  dance=i==402
  q=E(1,6.9,f)
  dist=(84+36*cos(3*t)) if dance else 85+124*q
  for d in [-1,1]:
   x=270+dist*d;y=339+18*d*sin(t*3)*dance
   starPlayer(t,'z' if d<0 else 'j',x,y,.72,.72 if dance else .71-q*1.13,-.7*d,2,(-d*9*cos(t*3) if dance else 12*q*d),'both' if dance else 'hold',.95,step=.94 if dance else 0)
   if dance:
    for r in range(6):leaf((90*r+192*u+61*d)%555,(t*92+115*r+71*d)%943,.62,116*t+13*r,t)
  if not dance:
   a=436;shift=138*q+28*sin(t*3)
   stroke(270-dist,a+37,158,491+shift,398,491+shift,270+dist,a+37,'b61619',1,16)
   for r in range(8):
    z=E(.63+r*.69,1.41+r*.69,f)
    if z:
     x=270+dist*(r/4-.91)
     cardX(x,543+shift*(.82-.56*((r-3)/4)**2)-499*(1-z),.396,'礼','贺',True,9*cos(r+t*2.4))
   obj('结',270,480+.75*shift,.51)
 elif i==401:
  tableX(111)
  for r in range(6):
   v=E(.43*r,.43*r+1,f)
   x=141+r%3*135;y=332+r//3*167
   obj('存折',x+(475 if r%2 else -475)*(1-v),y,.74,13*(1-v))
  if j>=3:
   a=E(3,4.87,f)
   rect(68,246,414,344,'ffdfa0',a)
   for p in [(69,246,477,246),(69,246,69,589),(69,589,477,589),(477,246,477,589),(264,246,264,463),(69,464,338,464),(399,464,477,464),(263,504,263,589)]:ln(*p,'383630',a,6)
   for k,r in enumerate(('卧室','客厅','小房','厨房')):writeX(r,163+206*(k%2),364+171*(k//2),36,'572d27',True,a)
   if j==4:pointX(97+302*u,452,1.22,-29)
   if j>=5:
    obj('鞋',128,706,.73,-24)
    obj('鞋',391,755,.83,21)
 elif i==410:
  if j<=5:
   wallPage(257,319,1.13,1+int(17*f)%12,1+int(57*f)%28)
   for r in range(6):
    v=(f*4+r/6)%1
    push(239-216*v+41*sin(6*v+r),431+494*v,.19+v*.57,89*v)
    boxX(0,0,123,133,'f8d296','db873f');writeX(str(1+int(f*5+r)%29),0,23,63);pop()
   lockX(276,625,1.57,E(4,5.6,f))
   keyX(249,649,1.09,318*f)
  else:
   layerX('house',False)
   starPlayer(t,'z',277,417,1.47,-.26,-.51,2,6,'pin',u,age=7)
   for r in range(32):ov((r*137+u*154)%556,(r*77+142*u)%878,1.6,2,'f7d097',.47)
 elif i==411:
  if j in (0,3):wallPage(254,468,1.64,5+j,15)
  else:
   timepiece(266,333,2.17,8,t/46)
   tableX(674)
   for r in range(7):
    v=sat((f-1-.73*r)*.65)
    if v:gearX(273+((-1)**r)*(148+56*sin(7*r))*v,368+(363+51*cos(r))*v**1.48-64*abs(sin(v*2*pi)),.53,445*v)
   if j==6:tint('06142b',.49*u)
 elif i==412:
  if j<=2:
   layerX('door',True);keyX(269,548,1.64,59*f)
  elif j<=4:
   layerX('clock',True);starPlayer(t,'h',238,361,1.07,.61,.41,4,11,'watch',u);tableX(668)
   for r in range(3):gearX(180+92*r,668+61*sin(13*r),.63,99*t*(-1)**r)
  else:
   starPlayer(t,'z',113,435,.72,.53,.56,3,6,'palm',u)
   easelX(345,577,1.13)
   if j==7:sparrow(419-192*u,351+31*sin(t),.71,1,False,.8,-1)
 elif i==420:houseDesign(j,u)
 elif i==421:
  if j==0:
   embraceX(276,488,1.19,lambda:obj('遥控器',0,0),-7);return
  for r in range(3):
   q=E(1.36+r,2.59+r,f)
   if q<1:starPlayer(t,['m','r','b'][r],73+153*r+555*q,319+104*(r%3),.61,.19,-.42,4,-8,step=q*2*(1-q))
  starPlayer(t,'h',288,471,1.11,.56-1.14*E(2.1,5.37,f),.15,3,-4,'hold',.92)
  obj('遥控器',277,677,.74,16*sin(5*t))
  tint(['3682c2','f1a84d','29746a','14182f'][min(3,j//2)],.091+.15*abs(sin(t*8)))
 elif i in (422,440):
  if j<=2 and i==422 or i==440 and j in (1,2):
   starPlayer(t,'z' if i==440 else 'h',196+135*u,378,1.22,.46,.31,4,6,'hold',1)
   tableX(599);trayX(238,731,1.21,1.1*t,j%2==0)
  else:reunionX(j,u,i==422 or (j<4 and i==440))
 elif i==430:
  if j==0:
   for r in range(6):boxX(89+68*r,591+42*cos(r),47,231,'ab602a','592122')
   return
  foreX(286,652,1.84,3,1,.01+.31*E(2,4,f),.21,'z')
  b=E(1,2.46,f)
  cardX(286,134+343*b,.81,'初六','吉日',True,17)
  if j<=2:pointX(314,179+342*b,1.13,152,1,0,'m')
  if j>=4:ov(303,546,132-46*u,152-43*u,'db3924',u*.69,6)
 elif i in (431,442):takeBags(j,u,i==442)
 elif i==432:
  if j<=2:
   doubleX('j','z',.52,.5,'hold','hold',.92)
   littleCarry(E(.36,2.41,f))
  elif j in (3,6):
   starPlayer(t,'z',136,403,.92,.61,.79,3,11,'palm',u)
   easelX(351,512,1.14)
   if j==6:sparrow(379-192*u,473-176*u,.63,13,False,.93,-1)
  else:
   boxX(269,473,496,503,'ffe7b6','aa4927',7)
   for r in range(3):goldTrace([(54,637-r*23),(139,512-r*19),(216,582-r*26),(351,414+21*r),(493,585-r*21)],E(.4*r+4,4.8+.4*r,f),'15525d',7,.92,j==4 and r==0)
   sparrow(344,351,.96,6,False,.91)
 elif i==441:
  if j==0:
   starPlayer(t,'h',275,401,1.66,-.43,.38,-1,12,'watch',u);phoneX(399,445,.76,'家',1,9)
  else:
   tableX(572)
   obj('工具箱',269,612,1.72)
   a=E(1,2.49,f) if j<3 else E(3,4.21,f)
   if j<5:heartX(283,317+204*a,1.17*(1-a)+.03)
   for r in range(min(5,j)):lockX(121+r*73,634,.54,0)
   if j==6:foreX(277,368+69*u,1.19,181,-1,.73,.06,'h',watch=True)
 elif i in (450,452):drawingPair(j,u,i==452)
 elif i==451:
  q=E(1.1,4.79,f)
  for r in range(2):glow(77+393*r,312,182,'ffad39',.54)
  starPlayer(t,'h',271,333,.81,-.36,.24,3,6*q,'watch',1-q)
  if q>0:
   boxX(271,943-471*q,174,969*q,'7b3023','4b2324')
   for r in range(7):ln(205+r*21,930-931*q,192+r*22,915,'efa14b',.21,3)
   for r in range(min(13,int(q*14))):writeX('六月'+str(r+11)+' 夜',271,863-r*49,24,'efbe79',True)
   if j==4:penX(330,613-157*u,.81)
def drawingPair(j,u,wings):
 t=T0;f=j+u
 if j==0:
  doubleX('z','g',.57,.63,'palm','wave',.93);return
 if j in (4,5,6) and not wings:
  starPlayer(t,'z',142,428,1.07,-.26,.61,4,8,'point',E(4.52,5.61,f))
  boxX(395,482,291,531,'337278','bd7431',9,8)
  starPlayer(t,'m',397,411,1.08,-.11,-.42,4,-4)
  rect(253,217,286,531,'77b0ba',.23)
  if j==5:pointX(315+57*u,578,.92,-49,1,0,'m')
  return
 tableX(135)
 boxX(271,466,463,543,'ffedbd','bc7032')
 if wings:
  a=E(2,4.67,f)
  push(264,616-118*E(4.7,6.82,f),1.06,-5*E(4.7,6.82,f))
  pony(0,0,.89,1,t)
  for d in [-1,1]:
   p=[(-28,-98),(-55,-151),(-131,-196),(-175,-249),(-111,-237),(-46,-205),(-29,-155)]
   v=E(.48*(d+1)/2,.51+.48*(d+1)/2,a)
   if v>0:
    goldTrace([(x+(d+1)*21,y-16*d) for x,y in p],v,'20706a',6,.92,v<.99,17)
  pop()
  if j==6:
   for r in range(13):petal61(73+(73*r)%376,265+(121*r+t*36)%425,.48,23*r)
 else:
  p=[(91,555),(161,462),(204,529),(293,395),(403,514)]
  v=E(1,3.87,f) if j<7 else .97
  goldTrace(p,v,'22575d',6,.98,True,32-27*E(1.86,2.9,f))
  if j==2:pointX(417-40*u,278+53*u,1.03,203,1,0,'z')
