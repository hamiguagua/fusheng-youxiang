FIRST={
60:('z','families','那道刻痕，又长高了一点。','wood pen step cloth pen heart wood pen wind leaf',{1:'“脚跟，靠好。”',3:'“小蓉呢？”',5:'“她只比你大三天。”'}),
61:('h','rain','被子下面，有两只发抖的手。','wind door cloth thunder heart cloth thunder cloth knock wind',{1:'“看好妹妹啊。”',3:'“我才不怕。”',7:'“你的手也在抖。”'}),
62:('h','rain','数到第三下，雨点先到了。','wind step wood thunder knock thunder wood thunder water bird',{2:'“闪一下，就开始数。”',4:'“一。二。”',6:'“这回呢？”',8:'“它走远啦。”'}),
70:('z','bed','她给清晨，又添了一把锁。','bird bird step door lock bird lock tick wind heart',{2:'“等我回来。”',4:'“风这么大……”',7:'“天亮了。”'}),
71:('h','store','院墙外，是木马的第一条路。','wood step wood gear knock gear wood door run wind',{1:'“还缺一条腿。”',5:'“先试试看。”'}),
72:('z','garden','它带来的朋友，又带了朋友。','bird door gear cloth wind bird wind bird leaf bird',{1:'“门还用吗？”',4:'“这里，朝南。”',8:'“多坐得下一个吗？”'}),
80:('z','park','合上手，风也停了。','wave bird run run cloth heart leaf wind bird wave',{1:'“翅膀是蓝的吗？”',3:'“就看一眼。”'}),
81:('h','river','水流转弯的地方，有一座小坝。','water wood water wave heart cloth water wave water bird',{2:'“这边，也通了。”',5:'“它们在搬家……”'}),
82:('h','hills','桥比想象中，多了一位客人。','wave gear wood knock wood bird leaf wood water wind',{1:'“木马不会游水。”',4:'“再来一块。”',6:'“等等，前面有人。”'}),
90:('z','school','那条小路，留在了门外。','leaf paper chime step pen step bell door wind leaf',{1:'“站好，我给你别上。”',4:'“明天，再从这儿画。”',7:'“进来吧。”'}),
91:('h','clock','借来一分钟，他用掉了十年。','tick step tick tick gear tick tick bell wood tick',{1:'“就一分钟。”',3:'“那……再快一点呢？”',8:'“时间到了。”'}),
92:('z','garden','今晚，月亮也来吃饭。','bird cloth pen step cup pen wind chime wind bird',{2:'“还画得下吗？”',4:'“饭就搁树下吧。”',7:'“还有一截。”'})}
def firstStory():
 if N==60:marks()
 elif N in (61,62):lightning()
 elif N in (70,72):aviary()
 elif N in (71,82):steed()
 elif N==80:damselfly()
 elif N==81:anthill()
 elif N==90:summerEnd()
 elif N==91:fastWatch()
 else:supper()
def firstPoster():
 roomX(setting,amb=.09 if I<2 else .02)
 t=T0
 if N==60:
  posts(.87,.96,1)
  starPlayer(t,'z',229,493,1.46,-.44,.75,-5,6,'chin',1)
 elif N in (61,62):
  storm(.9)
  if I==2:
   older4(t,1,267,354,1.19,5,.1,True,0,3)
  for x,p in [(141,'h'),(402,'g')]:
   starPlayer(t,p,x,551 if I==1 else 565,1.14 if p=='h' else 1.02,-.81 if I==1 else .69,.44 if x<270 else -.54,-2,(-6 if x>270 else 6),'heart',.81)
  if I==1:blanket(648,0)
  else:glow(302,559,262,'ffdd75',.17)
 elif N in (70,72):
  starPlayer(t,'z',358,469,1.34,.56 if I==2 else -.23,-.85,3,-6,'heart',1)
  if I==2:
   swing(148,583,.87,6,True);sparrow(374,289,.65,-.5,False,1,-1)
  else:cage(164,605,.84,0,2,True)
 elif N in (71,82):
  starPlayer(t,'h',314,446,1.59,.59,-.62,4,4)
  if N==71:tableX(685)
  else:bridgeline(1)
  pony(185,785,1.06,1,0,True)
  if N==82:caterpillar(426,763,.61)
 elif N==80:
  starPlayer(t,'z',234,501,1.69,.32,.66,-4,3,'heart',.9)
  dragon(394,322,.93,-13)
 elif N==81:
  starPlayer(t,'h',277,435,1.48,-.27,-.45,6,4)
  soil(586);ants(1,2.48,715)
 elif N==90:
  starPlayer(t,'z',286,450,1.56,-.09,-.43,1,-7,'pin',1);paperbird(3.45,135,692,.68,-11)
 elif N==91:
  starPlayer(t,'h',273,451,1.61,.52,.34,5,6,'watch',.98);glow(238,736,133,'fffbb4',.24)
 else:
  starPlayer(t,'z',153,541,.97,.84,.55,-2,7)
  starPlayer(t,'h',387,536,1.04,.72,-.73,-2,-8)
  groundArt(680,1);paperbird(4.83,371,348,.82,-21)
def posts(ours=0,theirs=0,speed=0):
 rect(347,-15,203,997,rainbow(356,153,491,153,'814026','d68c42','ecb765','b86a33'))
 rect(361,0,5,961,'572025')
 for j in range(52):
  y=878-j*14
  ln(369,y,397+(9 if j%5==0 else 0),y,'6c3023',.81,2.4 if j%5==0 else .85)
  if j%5==0:writeX(str(65+j),427,y+5,13,'773b28')
 for i,u in enumerate((ours,theirs)):
  if u==0:continue
  y=(373-56*speed) if i==0 else (311-56*speed)
  x=369+(158 if i else 147)*u
  ln(369,y,x,y,'ac241c' if i else '194658',1,4.25)
  if u>.53:writeX('小蓉' if i else '阿照',474,y-9,26,'991d22' if i else '103f4d',True,E(.5,1,u))
def marks():
 t=T0;u=E(.13,.81,V);i=J
 roomX('families',amb=.13)
 if i in (0,1,3,6,9):
  sp=u if i==6 else float(i==9)
  posts(1 if i>=3 else 0,1 if i>=6 else 0,sp)
  if i==0:
   for j in range(3):
    ln(370,619-67*j,466-6*j,619-67*j,'592827',.74,3)
   glow(352,439,173,'ffc246',.32)
  elif i==9:
   starPlayer(t,'z',211-373*u,488-12*u,.98,-.62,-.82,3,-8,'rest',0,0,1,0,.81)
   if u>.8:leaf(483,257+155*(u-.8),.82,18,t)
  else:
   starPlayer(t,'z',212+36*u,488-56*sp,1.01,.19 if i==1 else -.31,.74,-4.9,3,'rest' if i<6 else 'hand',u)
   if i==1:
    y=288+83*u
    push(313,y)
    boxX(0,0,239,18,'c4562a','6e2021',3)
    pointX(112,5,1.16,-92,-1,u,'m');pop()
 elif i in (2,4,7):
  sp=u if i==7 else 0
  cam(424,348-67*sp,2.68)
  roomX('families');posts(u if i==2 else 1,0 if i==2 else u if i==4 else 1,sp)
  if i!=7:penX(369+(147 if i==2 else 158)*u+90*E(.79,1,V),373 if i==2 else 311,.53,0,11)
  pop()
 else:
  posts(1,1,1 if i==8 else 0)
  portraitX('z',.37 if i==5 else -.31,-.57 if i==5 else -.83,-6,'chin' if i==5 else 'heart',.81,231,438,1.92)
def storm(k):
 if k>.01:
  path('M394 0 L295 133 L324 127 L214 281 L246 219 L201 231 L290 111 L275 115Z','ffffdf',min(1,k*2))
  glow(285,137,254,'c9ecfa',.63*k)
  tint('dfecfa',.26*k)
 for j in range(42):
  x=(j*61-T0*44)%575;y=(j*131+T0*547)%743-88
  ln(x,y,x-7,y+39,'c8eefe',.47,1.1)
def blanket(y,tau):
 push(0,y+2.81*sin(T0*3.64))
 inked('M-19 30 Q87 -28 152 6 Q226 40 309 5 Q455 -37 581 49 L579 639 L-16 661Z','742743')
 path('M-19 30 Q87 -28 152 6 Q226 40 309 5 Q455 -37 581 49 L560 82 Q451 13 315 47 Q248 79 145 47 Q81 8 -15 71Z','f2b45d')
 for j in range(23):
  x=68*(j%9)+19;y0=101+68*(j//9)+22*sin(j)
  petal61(x,y0,.63,21*j,'c15332','ffe295')
 pop()
def lightning():
 t=T0;i=J;u=E(.16,.81,V);sun=N==62;fl=flash(V,.18,.037)+.68*flash(V,.301,.03) if i in (0,3,5,6,7) else 0
 roomX('rain',False,.17 if not sun else .035);storm(fl)
 if i==0 or i==3 and sun:
  if sun:
   for x in (165,356):stool(x,734,.96)
  else:blanket(736,0)
  return
 if not sun:
  if i==1:
   older4(t,1,116-319*E(.51,1,V),323,1.35,12,.21,True)
   starPlayer(t,'h',379,543,.92,.03,-.67,-4,-3,'heart',u)
  elif i==3:portraitX('h',.34,-.45,-4,'heart',-.74)
  elif i in (5,7,8):
   cam(270,507,1.23+.73*u if i==5 else 1.81-.26*u)
   blanket(225,0)
   glow(274,486,227,'ffb048',.63)
   z=E(.13,.74,V) if i==5 else 1
   for d in (-1,1):
    q=105*(1-z)-22*z+(5.5 if i==7 else 1.6)*cos(19*t)
    foreX(270+d*(111+q),523+13*d,1.19,-d*67,d,.16+.29*z,.19,'h' if d<0 else 'g')
   pop()
  else:
   for p,x in [('h',149),('g',389)]:
    starPlayer(t,p,x,499+(.97 if i>2 else 0)*25,1.13 if p=='h' else .96,-.6 if i<9 else .41,(-.58 if x>270 else .62),2,9 if x<270 else -8,'fear',u)
   blanket(715-(86*u if i==4 else 99 if i>=6 else 0),0)
   if i==9:glow(211,512,346,'ffc248',u*.31)
 else:
  if i==1:
   for j in range(2):
    x=145+257*j+(-1 if j==0 else 1)*(1-u)*281
    starPlayer(t,'h' if j==0 else 'g',x,479,.9,.29,.14,1,0,'hold',1,step=.74)
    stool(x,665,.69)
   return
  if i in (2,5,8):
   portraitX('f',.39,.65,4,'rest',-.34,268,404,1.82)
  elif i==4:portraitX('h',-.45,.31,-4,'hand',.67,337,415,1.37)
  elif i==6:portraitX('g',.38,.91,-4,'both',-.58)
  else:
   older4(t,1,259,318,1.24,7,.23,True,0,4)
   for j,x in enumerate((137,406)):
    stool(x,760,.78);starPlayer(t,'h' if j==0 else 'g',x,532,.88,.21+.59*u,.6-j*1.24,-3,(-1 if j else 1)*8,'hand' if i==7 else 'rest',u)
   if i==9:glow(304,247,393,'ffc659',.28*u)
  glow(54,635,338,'ffb242',.41)
def stool(x,y,k):
 push(x,y,k)
 for d in [-1,1]:inked('M-78 4 L-52 4 L-61 99 L-87 99Z' if d<0 else 'M78 4 L52 4 L61 99 L87 99Z','993b21')
 boxX(0,0,194,34,'eb9143','6b2e20',7)
 ln(-90,-9,88,-9,'ffe798',1,3)
 pop()
def aviary():
 t=T0;i=J;u=E(.12,.87,V);alt=I==2
 roomX('garden' if alt else 'bed' if i not in (1,2,3,4) else 'families',amb=.06 if alt else .19)
 if i in (1,4,8) and not alt or i in (1,4) and alt:
  portraitX('z',.21 if i<4 else .03,(.79 if alt else -.82 if i>1 else .74),3.1,'heart' if i!=4 else 'chin',-.5,285)
  if i==1:sparrow(93,760,.91,13*sin(t*3.6))
  else:glow(386,534,277,'ffca54',.16)
  return
 if i==0:
  cage(249,508,1.22,1 if alt else .68,0,not alt)
  if alt:sparrow(139+260*u,270-80*sin(pi*u),1.1,2,False)
  return
 if not alt:
  if i in (2,5,9):
   starPlayer(t,'z',364+12*sin(u*pi),450,1.26,.41 if i<4 else -.59,-.82,3,-6,'heart',u)
   cage(141,596,.92,.78 if i==2 else 0,0 if i==2 else 1 if i<9 else 2,i<9)
   if i==9:leaf(135,601+48*u,.61,31+44*u,t)
  else:
   if i==3:cage(270,513,1.34,.97*(1-u),0,True);pointX(187+187*u,504,1.23,-58,1,u)
   if i==6:
    cage(210,478,1.8,0,1,True);x=368+269*(1-u);y=629-6*sin(pi*u)
    lockX(x,y,1.49,1-E(.58,.91,V));pointX(x+41+92*E(.83,1,V),y+35,1.13,-81,-1,u)
   if i==7:
    cage(258,559,1.26,0,2,False);tint('ffc372',.19*u)
    leaf(261+14*sin(4*V),517+119*u,.86,81*u,t)
 else:
  if i==2:
   cage(201,548,1.27,u,0,False)
   pointX(286-136*u,567,1.1,-45,1,u)
  elif i==3:
   tableX(388);push(256,515+25*u,1,90*u);boxX(0,0,141,209,'9f502d','703027')
   for j in range(5):ln(-54+26*j,-96,-54+26*j,96,'fdbd62',1,9)
   pop()
   for d in (1,-1):ln(263+d*(69+31*u),544,290+151*d,137,'6d221c',1,5.1)
  elif i in (5,6,7):
   a=sin(t*2.7)*8
   if i==5:
    swing(243,521,1.37,a);sparrow(202+513*u,475-319*u,.86,3,False)
   elif i==6:
    for j in range(2):sparrow(628-729*u+j*107,377+j*182+69*sin(6*u),1-j*.2,-12,False,1,-1)
   else:
    swing(248,539,1.48,a,False)
    sparrow(592-261*u,177+388*u,.75,0,u>.9,1,-1)
  else:
   starPlayer(t,'z',388,481,1.29,.31+.56*u,-.8,1,-5,'heart',u,closed=.61*u)
   swing(159,520,1.21,12*sin(2.76*t),True)
   if i==9:sparrow(-53+256*u,152+165*u,.52,3,False)
def bridgeline(v):
 rect(0,679,540,310,'286578')
 for j in range(20):
  x=(54*T0+j*147)%677-85
  ln(x-60,695+14*j,x+14,693+14*j,'98e2d2',.63,2)
 for j in range(9):
  a=E(j*.095,j*.095+.17,v)
  if a<.001:continue
  x=16+64*j;y=777-227*(1-a)
  push(x,y,1,(1-a)*15*(-1)**j)
  boxX(0,0,64,31,'cf6328','56202b',3)
  ln(-22,-8,20,-8,'ffd070',1,3);ov(13,3,3.7,3.7,'672328')
  pop()
def steed():
 t=T0;i=J;u=E(.11,.86,V);alt=N==82
 roomX('hills' if alt else 'store' if i<7 else '+courtyard' if i<9 else 'garden')
 if alt:
  if i==1:
   doubleX('h','s',-.25,.27,'chin');return
  if i in (2,3,4):
   v=(i-2+u)/3;bridgeline(v)
   x=49+v*470
   pointX(x,667+64*sin(V*pi),1.19,-32 if i%2 else 37,1,.51,'h' if i%2 else 'g')
   return
  if i==6:portraitX('h',.42,.13,5,'chin',-.64);return
  bridgeline(float(i>0))
  if i in (5,7):
   cam(258,695,1.73+.43*u);roomX('hills');bridgeline(1);caterpillar((74+201*u) if i==5 else 254+219*u,761,1.17);pop()
  elif i!=0:
   if i==9:doubleX('h','s',.91,.78,'wave')
   x=(49 if i==0 else -53+681*u) if i<9 else 403
   pony(x,761,.86,1,x,1,-2*sin(t*4))
  if i==0:pony(127,695,.88,1,0,1)
  return
 if i==1 or i==5:portraitX('h',-.17,.44 if i==1 else .8,4,'chin' if i==1 else 'heart',.5);return
 if i<7:
  tableX(493)
  if i==3:
   wheel(105+269*u,460+20*sin(pi*u),2.56,423*u);pointX(107+269*u,619,1.13,-32,1,u)
  elif i==4:
   pony(198,614,1.47,u,0,False,-8*(1-u));pointX(322+200*(1-u)+160*E(.86,1,V),584,1.51,-83,1,u,'h')
  else:
   x=225 if i<6 else 142+212*u
   pony(x,638,1.41,1 if i==6 else 0,191*u if i==6 else 0,True,-12 if i<6 else 2*sin(t*4))
   if i==2:wheel(563-136*u,682,.87,-184*u)
 else:
  x=-122+791*u
  if i==7:starPlayer(t,'h',260,438,1,.59,.82*u,-1,5,'hand',u)
  if i==8:runner(t,x-213,753,.73,(t*1.32)%1)
  pony(x,778 if i!=9 else 656,.99 if i<9 else .59,1,x,1,2*sin(8*t))
def soil(y):
 rect(0,y,550,969-y,rainbow(0,y,0,960,'dfad51','b16e31','88502a'))
 for j in range(71):
  x=29*j%549;yy=y+92*sin(j*23.41)+108
  ov(x,yy,3+(j%6),1.6+(j%3),'6a3529',.46)
def ants(v,k,y):
 for j in range(5):
  x=((.12*T0*(1 if v else -1)+j*.253)%1)*803-105
  yy=y-86*x/640+25*sin(j*4)
  push(x,yy+1.78*sin(19*T0+j),k,-8)
  if not v:c.scale(-1,1)
  for h in (-1,0,1):
   f=5*sin(T0*20+h*3)
   ln(h*6,1,h*12+f,10,ink,1,2);ln(h*12+f,10,h*16+f,15,ink,1,2)
  for xx,rr in [(-16,10),(0,6),(13,8)]:ov(xx,0,rr,rr,'29152a')
  for h in (0,1):ln(17,-4,25+6*h,-13+7*h,ink,1,1.43)
  if v:
   ln(1,1,9,-16,ink,1,2.5)
   ov(5,-16,15,8,'fff4ce');ov(8,-18,7,3,'ffffff')
  pop()
def anthill():
 i=J;u=E(.12,.85,V);t=T0
 roomX('+river')
 if i in (2,5,8):
  portraitX('h',.67 if i==2 else -.59,.59 if i==8 else -.69,4,'heart' if i==5 else 'chin',.54)
  return
 soil(409)
 if i in (4,7):
  cam(254,569,1.53+u*.531);ants(1,1.29,644);pop();return
 path('M251 504 Q337 369 442 517Z','99472c')
 ov(350,502,34,12,'452029')
 if i in (0,1,3,6,9):
  h=0 if i==0 else u if i==1 else 1
  m0=s.Path().moveTo(-6,755).cubicTo(218,774,95,496,350,504)
  pm=s.PathMeasure(m0,False);seg=s.Path()
  pm.getSegment(0,pm.getLength()*h,seg,True)
  c.drawPath(seg,paint('733a27',1,48))
  if i==1:
   pt=pm.getPosTan(h*pm.getLength())[0];pointX(pt.x(),pt.y(),1.07,-44,1,.33)
  if i>=3:
   seg=s.Path();pm.getSegment(0,pm.getLength()*(.88*u if i==3 else .41 if i==9 else .82),seg,True)
   c.drawPath(seg,paint('218389',1,36));c.drawPath(seg,paint('95e7ca',1,3))
  if i>=6:
   for j in range(5):
    q=E(.13*j,.13*j+.36,u) if i==6 else 1
    ov(131+18*j,612-266*(1-q)+17*sin(j),27,21,'663326');ov(132+18*j,608-266*(1-q)+17*sin(j),23,19,'ce7834')
   if i==6:restPalm(179,379+229*u,1.57,169,-1,1-u,'h')
  ants(i>1,1.14,570)
 if i==9:glow(432,505,222,'ffd549',.34)
def damselfly():
 i=J;u=E(.07,.94,V);t=T0
 roomX('park' if i<8 else '+river')
 if i in (1,5,8):portraitX('z',.44 if i<5 else -.12,.79 if i==1 else -.65,-5 if i==1 else 6,'heart' if i==8 else 'rest',.65 if i==1 else -.37);return
 if i in (2,3):
  x=(u*832-126) if i==2 else 295+31*sin(5*t)
  starPlayer(t,'z',x,474,.92,.58,.82,-4,8,'hand',.41+.43*u,step=1)
  dragon(x-128,361+91*sin(4*u),.69,11*sin(t*5));return
 if i in (4,6,7):
  cam(266,493,1.27+.4*u)
  tableX(191,False)
  if i==4:dragon(259,496,.69,12)
  p=u if i==4 else 1-u if i==6 else 0
  foreX(270,638+236*(1-u if i==4 else 0),1.78,0,1,p,.28*(1-p),'z')
  if i>=6:
   for j in range(26):
    x=257+32*sin(j*113);y=524+24*cos(j*73)
    ov(x+68*(u if i==7 else 0),y+(106+27*sin(j))*(u*u if i==7 else 0),2.5,2.4,'58d7cb',1-p)
  pop();return
 if i==0:dragon(51+439*u,379+88*sin(7*u),1.43,-16+31*u)
 else:
  for j in range(12):ov(290+39*sin(j*46)+108*u,367+308*u+59*cos(17*j),2.8,2.6,'d4f4cb')
  ov(329,703,u*142,u*22,'b9e7c2',1-u,2.73)
def chalkLine(y,u,hand=False):
 points=[(61+415*j/92,y+50*sin(j*.082)+21*sin(.14*j)) for j in range(93)]
 goldTrace(points,u,'fff1b7',6.61,1.02,hand)
 for j in range(int(5*u)):
  x,yy=points[j*16+3]
  petal61(x,yy-28,.62,23*j,'f5bf62','e95334')
def groundArt(y,u):
 tableX(y)
 chalkLine(y+69,u)
 for i in range(int(5*u)):
  x=i*119+22
  push(x,y+142+18*sin(i),.65,13*i)
  path('M-44 0 L-13 -37 L5 -8 L54 -27 L18 6 L-7 12 L-24 4Z','c0eae3',.79,5);pop()
def summerEnd():
 i=J;t=T0;u=E(.11,.86,V)
 roomX('bright' if i<3 else 'school' if i<8 else 'door')
 if i==0:
  tableX(300)
  for j in range(2):
   push(210+70*j,469+65*j,1,-21)
   boxX(0,0,171,17,gold,'81391e',6);ln(-61,-3,68,-3,cream,1,3);ov(-66,1,13,13,'db4321');pop()
  star(359,493,.98,flash(V,.6,.17))
 elif i==1:
  older4(t,2,123,297,1.23,6,.13)
  starPlayer(t,'z',313,546,1.31,.16,.11,1,-3,'rest',0)
  pointX(135+78*u,495-27*u,.77,70,-1,u,'m')
 elif i==2:
  portraitX('z',.44,.09,2,'pin',.37,278,470,1.66)
 elif i in (3,4,9):
  groundArt(330,1 if i!=4 else .03)
  if i==4:chalkLine(462,u,True)
  if i==3:
   rect(18+280*u-32,-20,64,722,'14364c');boxX(18+280*u,666,73,34,'245269');shoe(18+280*u,710,1.25,8)
  if i==9:leaf(166+187*u,248+270*u,.99,t*37,t)
 elif i==5:
  starPlayer(t,'z',249,395+65*u,.58+.21*u,-.12,-.55,-1,4,'rest',0,step=1)
 elif i==6:portraitX('z',.17,-.41,2,'heart',-.6,253)
 else:
  if i==7:
   starPlayer(t,'z',269,517,.71,-.17,-.35,-2,-5)
   for d in (-1,1):
    push(270+d*(1-u)*288,0);c.scale(d,1)
    rect(0,-22,286,965,'751924');boxX(131,428,232,841,'a92922','501729',6)
    ov(72,485,41,41,'fab449',1,11);pop()
  groundArt(806 if i==7 else 674,1)
def fastWatch():
 i=J;t=T0;u=E(.1,.9,V);roomX('clock',None,.21)
 if i in (0,3,4,5,9):
  if i==0:timepiece(281,476,3.42,-17,1.42+.004*V)
  if i==3:
   foreX(244,386,2.27,17,1,.74,.065,'h')
   timepiece(222,531,2.49,105,1.4+.032*V)
  if i in (4,5):
   h=u if i==4 else 1
   timepiece(221,476,3.58,0,1.43+10*h,True)
   if i==4:pointX(414+97*(1-E(0,.23,V)),465+30*sin(34*u),1.13,-106,-1,u)
   else:
    for j in range(8):
     push(270,832-814*((u+.125*j)%1),1,sin(t+j)*16)
     boxX(0,0,122,78,'ffe3a0','7b402b')
     writeX(str(7+j),0,14,37,'ab261d');pop()
  if i==9:
   tableX(389);timepiece(264,536,2.21,-19,11.47)
   ln(54,162,486,162,'e0b351',.58,1)
   glow(313,446,141,'fff7bc',.31)
 elif i in (1,8):
  doubleX('f','h',.33,.56 if i==1 else -.36,'rest','watch')
 else:
  age=1 if i==2 else 3
  starPlayer(t,'h',264,419,1.58 if age==1 else 1.31,.59 if i<7 else -.21,.29,4,3,'watch',.62+.38*u,voiceX(),age)
  if i==7:
   tint('2e192b',.31);glow(216,654,96,'ffe493',.53)
def supper():
 i=J;u=E(.1,.88,V);t=T0
 roomX('tree' if i<=5 else '-tree' if i<=7 else 'moon',i<6)
 if i in (0,4):
  tableX(572,False)
  if i==4:older4(t,2,285,327,1.26,-7,.19);tableX(592,False)
  for j in range(4):
   push(99+j*123,666+21*sin(j),.84)
   inked('M-63 0 Q-46 70 0 65 Q48 70 62 0Z','fff2bd')
   ov(0,-2,63,19,'356979');ov(0,-9,56,22,'fffbe4');path('M-52 17 Q7 56 51 19','1a677c',1,6);pop()
 elif i in (1,3,7):
  doubleX('z','h',.84,.56,'hand' if i==7 else 'heart','chin')
  groundArt(697,.6 if i<7 else 1)
 elif i in (2,5,8):
  groundArt(314,.97)
  chalkLine(639,u,True)
  if i==8:glow(443,344,211,'fff3c2',.4)
 elif i==6:
  layerX('tree',True);c.save();c.clipRect(s.Rect.MakeLTRB(0,0,540,960*u))
  layerX('tree',False);pop()
  ov(381,333-149*u,49,49,'fff6c3',u)
 else:
  for j in range(3):paperbird(t+j,84+152*j+98*u,704-574*u+92*sin(j*5),.36+.16*j,-16)
  groundArt(794,1)
