def phoneX(x,y,k,kind='心',v=1,rot=0):
 push(x,y,k,rot)
 boxX(0,0,174,287,'112037','e19345',23,4)
 boxX(0,0,154,244,'1b4262' if I<2 else '277673',None,12)
 ln(-13,-132,13,-132,'b2d1bc',1,4);ov(0,132,7,7,'dfb252')
 if kind=='心':
  heartX(0,-16,.91+.06*sin(t12(T0)*3))
  writeX('+'+str(int(v*37)+1),0,79,29,'ffe8ad')
 elif kind=='晴':
  c.save();c.clipRect(s.Rect.MakeXYWH(-76,-113,152,219))
  ov(26,37-99*v,28,28,'ffe57e')
  path('M-79 112 L-79 -24 L-47 -61 L-3 4 L36 -14 L91 48 L96 119Z','226651');pop()
 elif kind=='城':
  for i in range(5):rect(-69+i*29,-27+i%2*24,26,113,'13354a')
  for j in range(6):starpaper(62*sin(j*22+t12(T0)),32-130*((v+j/6)%1),10,59*j)
  writeX('照城',0,93,27,'fef898')
 elif kind=='照':sketchRoom(0,-14,.61)
 else:writeX(kind,0,15,min(34,132/len(kind)),'ffe19d',True)
 pop()
def heartX(x,y,k,th=0):
 push(x,y,k,th);inked('M0 58 C-16 38 -84 2 -57 -41 Q-24 -70 0 -35 Q36 -73 59 -36 C81 1 19 40 0 58Z','d92d21','ff8a52',3)
 path('M-46 -22 Q-41 -48 -17 -37','fff0bb',1,5);pop()
def scarfX(x,y,k,co=red,rot=0):
 push(x,y,k,rot)
 push(0,0,1,8*sin(T0*3))
 inked('M-75 -52 C12 -104 67 -9 93 -43 Q113 14 88 107 L67 89 L49 111 C52 68 83 -24 29 -16 Q-8 -8 -75 -52Z',co)
 path('M89 -33 Q90 6 79 44 M58 87 L94 71 M54 76 L98 62','ffda74',1,3)
 pop()
 inked('M-84 -79 Q-90 -17 68 -39 L87 -11 Q44 36 -95 1Z',co);pop()
def cycleX(x,y,k,q=0):
 push(x,y,k)
 for d in (-1,1):
  push(d*92,16,1,q);ov(0,0,66,66,'101830',1,9);ov(0,0,61,61,'ffdd98',1,3)
  for j in range(12):
   ln(0,0,59*sin(.523599*j),59*cos(.523599*j),'eec986',.92,1.78)
  pop()
 path('M-91 15 L-24 -79 L9 18 L-91 15 M9 18 L63 -78 L-24 -78 M92 18 L50 -116 L90 -119','0c2738',1,11)
 path('M-91 13 L-24 -81 L9 16 L-91 13 M9 16 L63 -80 L-24 -80 M92 16 L50 -118 L90 -121','46918e',1,5)
 boxX(-32,-89,56,16,'57212b');boxX(-110,-67,91,12,'532324')
 ov(9,17,18,18,'e9aa49',1,5)
 ov(70,-117,9,8,'ffce66')
 pop()
def maskX(x,y,k,smile=0):
 push(x,y,k)
 inked('M-91 -51 Q-90 -118 0 -111 Q91 -117 94 -41 Q98 87 0 108 Q-95 95 -91 -51Z','ffebbc')
 for j in (-1,1):
  push();c.scale(j,1)
  path('M10 -24 Q22 -72 80 -66 L56 -59 Q36 -59 10 -24Z','492131')
  inked('M13 -12 Q38 -37 66 -15 Q36 13 13 -12Z','14223b')
  ov(50,22,23,15,'cf3432',.77);pop()
 stroke(-34,58-16*smile,-7,38+33*smile,4,38+33*smile,36,59-16*smile,'c9231c',1,8)
 pop()
def propMore(a,v):
 if a=='手机':phoneX(0,0,.9)
 elif a=='心':heartX(0,0,1.45)
 elif a=='镜':
  ov(0,0,112,136,'2f2430');ov(0,0,104,127,'cb8b3e');ov(0,0,95,118,'458092')
  path('M-80 -11 L39 -92 L-6 -41 L-73 7Z M87 5 L-10 82 L-77 76 L60 -13Z','b9d8c8',.73)
 elif a=='面具':maskX(0,0,.97,.77)
 elif a=='巾':scarfX(0,0,1)
 elif a=='自行车':cycleX(0,8,.77,T0*19)
 elif a=='鞋':
  for j in (-1,1):shoe(j*54,19+12*j,1.44,-17+j*12,True)
 elif a=='相机':
  boxX(1,-63,108,62,'382935','c57f3a',9)
  boxX(0,0,223,143,'13192a','e1ac63',11)
  rect(-101,-56,202,28,'ddd1aa')
  for r,color in [(62,'cfba85'),(56,'141c2c'),(42,'315362'),(31,'0e132b')]:ov(0,9,r,r,color)
  ov(17,-8,7,7,'afdbc9')
 elif a=='信':
  boxX(0,0,232,148,'ffedbc','8d452b',5)
  path('M-112 67 L-33 0 M114 66 L33 0','c95c36',1,3)
  inked('M-114 -71 L0 23 L115 -71Z','f7d488','ab4726')
  petal61(0,18,1.54,9)
 elif a=='结':
  for j in (0,1):
   push(0,0,1,45+90*j);boxX(0,0,150,71,'be2620','ef9340',23,7);pop()
  path('M-99 137 L7 -51 L88 139 M-11 71 L84 -18 L0 -99 L-83 -14 L-22 58','ffb435',1,6)
 elif a=='志愿':cardX(0,0,.9,'','志愿表',True)
 elif a=='桥':
  for j in range(6):
   push(j*44-113,12+5*(j-3)**2,1,-14+6*j)
   boxX(0,0,43,141,'ba612a','542122')
   for d in (-1,1):ov(0,d*57,4,4,'ffdb72')
   pop()
 else:propWork(a,v)
def youthShot(j,u):
 t=T0;i=N;f=j+u
 if i in (190,192,200,270,272):
  if i==190:
   boxX(269,432,415,704,'995c30','3d202c',19,9);boxX(269,432,394,679,'2c536a','ffda8a',14)
   c.save();c.clipRect(s.Rect.MakeXYWH(77,98,386,656))
   cam(270,486,1.29)
   layerX('bed');tint('408390',.27)
   a=gl(f,.71,4.13,.29)
   starPlayer(t,'z',271,411,1.47,-.17,.13,.41,1,'chin',a);pop();pop()
   path('M87 264 L189 118 L213 118 L93 311Z M442 517 L365 701 L447 601Z','d7e5c9',.17)
   if j in (1,2,3,4):
    v=gl(f,.59,2.94,.33)
    foreX(434-58*v,1027-441*v,1.31,-23,1,.29,.14,'z')
   if j>=5:tint('100e28',.31)
   return
  if i==200:
   if j<3:
    for r in range(6):
     x=137+265*(r%2);y=202+238*(r//2)
     ln(x,y-98,x,y-121,gold,1,3);maskX(x,y,.83,(-.7+.41*r))
    if j>0:pointX(238+122*u,774-69*u,1.21,-39)
   else:
    starPlayer(t,'z',270,412,1.71,.16,-.07,1,1)
    maskX(272,381+369*(1-E(3,4,f)),1.48,.94)
    if j==5:tint('691726',u*.31)
   return
  if i==192 and j>0:
   tableX(0,False)
   for h in (-1,1):
    push(267,425+h*187,1,h*5)
    boxX(0,0,303,330,'fff0bc','69392e')
    boxX(0,-9,264,278,'245669')
    push(0,-4,1.19);agedHead(t,False,3 if h==1 else 4,.11,.91 if h==1 else .38,0,0,1,1,1,0);pop()
    pop()
   if j>=2:pointX(535-164*u,738,1.15,-51)
  elif i==270 and j>=2:
   tableX(161)
   push(266,481,1.64,8)
   c.scale(max(.01,abs(cos(pi*E(2.82,4,f)))),1)
   if f<3.41:sketchRoom(0,0,1,'照片',4)
   else:boxX(0,0,254,166,'ffe7bf','a34e34')
   pop()
  else:
   if i==272 and j in (3,4):embraceX(274,554-79*u,1.39,lambda:obj('相机',0,0));return
   for r in range(4):
    x=71+136*r
    starPlayer(t,['j','r','z','h'][r],x,409+53*sin(r+u) if j>3 else 432,.59,.61 if j<=2 else .44+.43*sin(t*3+r*7),.19,0,4*cos(r+u*4),('wave' if j>3 and r%2 else 'rest'),u)
   if j in (0,1,5):tint('ffe2b7',flash(V,.68,.044)*.91)
 elif i in (191,201,202):
  if i==191 and j in (0,1,3,4):
   for r in range(2):
    q=E(1+r*1.19,1.55+r*1.19,f)
    starPlayer(t,'h' if not r else 'j',132+268*r,398-q*38,.825,.16+.32*q,.29,1,4)
   if j==4:tint('fffddd',flash(V,.61,.048)*.87)
  elif i==201 and j in (2,3):
   boxX(387,343,268,224,'ffd283','6d2424',6)
   for z in range(8):ln(307+21*z,463,335+13*z,592,'fff4d5',.92,2.7)
   p=E(2.08,3.96,f)
   luckyBall(-61+592*p,704-461*sin(pi*p),.69,563*p)
   ov(385,459,91,17,'b42620',1,10)
  else:
   for r in range(2):
    x=141+265*r
    q=E(1.52+r*.54,2.32+r*.63,f) if i==191 else 0
    rect(x-71,0,148,524-q*40,'18324b')
    boxX(x,471-q*42,144,43,'235564')
    shoe(x,584-q*26,2.26,-3+17*r+q*9,True)
    if i==202:
     for n in range(3):
      w=E(1.06+.67*r+n*.23,1.44+.73*r+n*.23,f)
      if w>0:ln(x-77,586+18*n,x-77+142*w,609+18*n,'fff3cc',.94,15)
     if j==1 and r==0:pointX(x+24,701,1.4,-31,1,u,'j')
   if i==201:pointX(523-172*u,781-115*u,1.43,-37,1,u,'h')
   if i==191 and j==5:tint('ffefc7',flash(V,.46,.13)*.8)
 elif i in (210,212):
  if i==210 and j in (2,3,4,6):
   foreX(304,497,1.82,6,1,.21,.15)
   c.save();c.clipRect(s.Rect.MakeXYWH(0,0,540,512))
   scarfX(270,396+217*E(2,4.6,f) if j!=6 else 555-27*sin(pi*u),1.32);pop()
  else:
   for r in range(9):
    x=42+67*r-111*u
    y=346+116*(r%3)+23*sin(t+r)
    co='355871' if i==210 else ['dd2922','ce7426','fbbb28','178f89','bc2355','255883','ac9518'][r%7]
    silhouette(x,y,.62+(.18 if r%3==2 else 0),3*sin(t+r),r%2)
    scarfX(x,y+65,.56,co,14*sin(t*4+r))
   if i==212 and j>=4:obj('风筝',205+131*u,293-201*u,1.02,-6)
 elif i in (211,242):
  if j==3 and i==242 or j==4 and i==211:
   cycleX(345,559,1.97,11);pointX(211+86*u,462,1.33,-66,1,u,'f')
  else:
   starPlayer(t,'f',109+62*u,361,.7,.51,.48,1,4)
   cycleX(155+62*u,738,1.31,25*u)
   if j in (1,2,3):
    if i==211:crowdX(6-int(u*4),611,1.21)
    starPlayer(t,'h',454-(113*u if i==242 else 5),446,.68,-.37 if i==211 else .74,-.64,-3,-5,'wave' if i==242 else 'rest',u,step=1 if i==242 else 0)
   if j>=5:
    starPlayer(t,'h',381-76*u,429,.66,.46,-.29,-2,-4,'watch' if i==211 else 'wave',u)
    if j==6:glow(241,628,203,'ffe589',.21)
 else:youthB(j,u)
def youthB(j,u):
 t=T0;i=N;f=j+u
 if i in (220,230,240,251,261):
  if i==220:
   starPlayer(t,'z',269,446,1.41,.27-.87*E(1,4,f),.46,2,-3,'chin',.84,closed=1-u if j==6 else .13)
   for h in range(18):
    if h>f*3:break
    x=70+405*(h%2)+21*sin(h*21);y=179+72*(h//2)
    glow(x,y,119,'ff9826',.62);ov(x,y,23,23,'ffc748')
    heartX(x,y,.26)
   phoneX(260,723,1.02,'心',f*.28)
   if j==6:tint('ffe493',.24*u)
  elif i==230:
   if j==1:
    starPlayer(t,'z',269,465,1.21,.85,.37,-2,8,'wave',u);return
   if j>=3:
    boxX(407,441,17,668,'344155')
    boxX(408,219,178,129,'173959','f6c771')
    writeX('末 班',409,216,32,'ffe9ab')
    writeX('22:30',409,255,24,'ffe9ab')
    starPlayer(t,'z',169,523,.83,-.39,.52,4,-4,'chin',.93)
    if j==5:glow(590-278*u,629,264,'ffdc81',u)
   else:
    phoneX(278,457,2.01,'晴',u)
    push(277,574,.69)
    agedHead(t,False,3,.11,.94,0,-4,0,4,1,.1);pop()
    if j==2:pointX(402,691,1.32,-55)
  elif i==240:
   which=min(3,j-1) if j>=1 else 0
   if which==0:layerX('garden',True)
   if which==1:layerX('hills',True)
   if which==2:layerX('tree',True)
   if which==3:
    layerX('lane',False);tint('f9ffff',.24)
    for a in range(81):ov((a*57+t*7)%564,(a*317+74*t)%960,1.4+a%3,1.4+a%3,'fff9df',.86)
   if j<5:
    phoneX(256,677,1.38,'晴',u)
    pointX(378-81*u,823-263*u,1.37,-39,1,u)
   if j==5:starPlayer(t,'z',254,412,1.3,-.46,.69,-5,4,'chin',u)
  elif j<3 or i==261 and j<5:
   phoneX(266,459,1.98,'城' if i==251 else '晴',(f*1.6)%1)
   for d in (-1,1):
    pointX(267+d*(147-21*sin(11*t)),662+16*sin(11*t+d),1.05,-d*35,d,.7,'h')
   if i==261:writeX('第 '+str(min(8,1+int(f*1.6)))+' 局',271,230,28,'fff4bf')
  elif i==251:
   starPlayer(t,'h',281,352,.89,-.51,.71*cos(4*V),-.21,4,'hand',.38*sin(u*pi))
   crowdX(4,731,.8)
   if j==5:boxX(112,279,239,92,'144361','fff1bc');writeX('←  车站',111,292,36,'fff2b5')
  else:
   layerX('tree',True);prosceniumX(False)
   rect(0,660,540,320,'0f253e')
   phoneX(267,725,.87,'晴',1,-74)
   glow(377,204,221,'fff4a0',u*.48)
 elif i in (221,222,250,252,271):
  if i==222:
   if j<=2:
    x=84+331*E(.09,2.93,f)
    obj('信',x,468,1.29,-11+6*u)
    pointX(x-97,505,1.19,67,-1,.56,'h')
    if j>0:pointX(x+131+96*(1-u),481,1.27,-81,1,u,'g')
   else:
    x=424-740*u
    boxX(x,350,24,819,'572122');boxX(x,199,172,84,'206366','e4b563')
    writeX(('青石巷','柳巷','春桥')[j-3],x,213,27,'ffeaa9')
    for r in range(2):starPlayer(t,'h' if r==0 else 'r',154+228*r,401+49*r,.72,.62,.6-r,0,4-r*7,step=.83)
    if j==5:obj('信',332,699,.43)
   return
  tableX(-61)
  if i==221:
   for m0,q in enumerate(['给你','我住在城南','我跑得不快','也不太会说话','喜欢画齿轮','等下个春天','梁衡']):
    v0=E(1.61+m0*.51,2.46+m0*.51,f) if m0 else 0
    push(270+v0*282,266+64*m0+361*v0,1,42*v0)
    boxX(0,0,362,64,'ffe5aa',None);writeX(q,0,9,29,'313248',True);pop()
   if j==0:penX(233+107*u,371+221*u)
   if j in (2,3,4):
    push(422-276*u,408+(j-2)*79,.91,15)
    for sign in (-1,1):
     push(0,0,1,sign*(11+8*cos(17*t)))
     inked('M0 -6 L-134 1 L4 8 L89 4 L92 -4Z','b8cdcb')
     ov(104,0,29,23,red,1,9);pop()
    ov(0,0,7,7,'f5b345');pop()
    pointX(539-276*u,428+(j-2)*79,1.21,-71)
   if j==6:obj('信',265,584,1.46,5)
  else:
   flip=E(.88,1.92,f) if i==252 else 0
   push(270,462,1.64,-4)
   c.scale(max(.018,abs(cos(pi*flip))),1)
   cardX(0,0,1,'','' if flip>.5 else '毕业纪念' if i==271 else '志愿表')
   if flip>.5:
    for n0 in range(min(5,1+int(f-2))):
     x=-68+n0*32;h=19+(n0*47)%93
     boxX(x,53-h*.5,26,h,'a3c17b' if n0%2 else 'f3af42')
     for jj in range(int(h/24)):rect(x-7,46-jj*24,12,5,'17405a')
     if j==n0+2:penX(x,42-h*u,.59)
   else:
    words=['新车','大房子','录音机','球鞋','想做的事'] if i==271 else ['会计','师范','临床','法律','余照']
    for n0,q in enumerate(words):
     if f>n0+.52 and not(i==271 and n0==4):writeX(q,-26,27*n0-43,19,'142444',True)
    if j<5:penX(-46+83*u,-43+27*j,.68,E(.72,.91,V))
   pop()
 elif i in (231,232,241):
  if i in (231,232) and j in (0,2,3):
   if j==2 and i==232:
    starPlayer(t,'h',255,466,1.48,-.26,.25,3,5)
    foreX(655-238*u,684,1.18,-76,1,.47,.04,'j');return
   for d in (-1,1):
    x=272+d*119
    foreX(x,471+23*d,1.51,9*d,-d,.56,.06,'h')
    push(x,562+22*d,1,-4*d)
    for y in (0,7):ln(-76,y,76,y,'bd1619',1,7)
    obj('结',0,0,.27);pop()
  else:
   if i==241:
    for m0 in range(5):
     maskX(63+101*m0,261+42*sin(5*t+m0),.62,.78+.2*sin(13*t))
   starPlayer(t,'h',247,548,1.27,.83 if j<3 else .66-.93*u,-.54,2,6,'watch',u)
   if i==232 and j==5:starPlayer(t,'j',428,535,.9,.41,-.7,0,2)
   if j>3 and i!=232:crowdX(5,784,.93)
 elif i in (260,262):
  if i==262 and j>=3:
   if j>=4:layerX('stage',True)
   else:bridgeline(1-u)
   for d in (-1,1):starPlayer(t,'h' if d<0 else 'j',270+d*114,426,.61,.74,-.64*d,1,5*d,'wave',u)
   for a in range(9):boxX(30+a*61,818-61*u,64,41,'c95325','672728')
   if j==6:crowdX(6,832,.67)
  else:
   y=637-(241*E(2.12,5,f) if i==260 else 0)
   for a in range(9):boxX(30+a*61,y+12*sin(t*2+a*.22),64,41,'b25427','592027')
   for r in range(7):
    x=55+r*77-13*u
    if i==260:push(x,y-173,1);c.save();c.clipRect(s.Rect.MakeXYWH(-71,-245,142,413));silhouette(0,0,.55,r*.91);pop();pop()
    if r==4:starPlayer(t,lead,x,y-297,.43,-.51 if i==260 else .62,.5,3,6)
   if i==260 and j>=2:obj('船',125+234*E(2,6,f),737+9*sin(t*3),1.06,7*cos(t*2))
   if i==262:pointX(285+57*u,701,1.06,-21)
 else:raise ValueError(i)
