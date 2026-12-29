# 戏台布景。晴雨用同一座梁家院，人物移动保留原来门框、脚下的石阶和三扇窗的坐标。
scenery=[s.Image.open(str(trial/(n+'.png'))) for n in ('月窗','廊灯','春门')]
def sceneryD(i,x=0,y=0,w=540,h=960):
 c.drawImageRect(scenery[i],s.Rect.MakeXYWH(x,y,w,h),s.SamplingOptions(s.FilterMode.kLinear))
def ringD(x,y,k,day=0):
 push(x,y,k)
 q='321d2e'
 rect(-3,-124,6,138,q);rect(-19,-48,38,17,q)
 ov(0,0,48,48,q);ov(0,0,46,46,'af1827')
 for r in (40,29,13):
  ov(0,0,r,45,['ce1f22','ec321e','f85518'][(40,29,13).index(r)])
  ov(0,0,r,45,'ffce69',.56,1.16)
 ov(-16,-9,5.7,17,'ffb029')
 for d in [-1,1]:
  rect(-20,44*d-5,40,11,'572022',1,2)
  ln(-18,44*d,18,44*d,gold,1,1.83)
 ln(0,50,0,76,'d31721',1,3);ov(0,72,6,6,gold)
 path('M-3 76 Q-4 96 -9 121 L6 119 L7 94 L9 108 L4 77Z','db2c1b')
 ln(1,83,1,112,gold,.83,1.16)
 if not day:glow(1,0,86,'ff7722',.36)
 pop()
def panelD(x,y,w,h,q='f7c566',colr='402030',sides=True):
 push(x,y);rect(0,0,w,h,colr);rect(5,5,w-10,h-10,q)
 for d in (1,-1):
  push(w/2,h/2);c.scale(d,d);c.translate(-w*.5,-h*.5)
  rect(10,8,w-16,4,colr)
  if sides:
   for i in range(int(w//34)):
    u=w/int(w//34)*i
    ln(u,22,u+w/int(w//34),22,colr,1,3.9)
    ln(u+18,8,u+18,23,colr,1,3.28)
  path('M3 45 L34 45 L34 6 M18 6 L18 32 L50 32 L50 5 M13 48 L13 77 L5 77',colr,1,3.54)
  pop()
 pop()
def carved(x,y,w,d=1):
 push(x,y,w/130)
 c.scale(d,1)
 path('M0 1 L130 1 L130 15 Q103 12 92 33 Q58 29 55 59 Q31 59 24 95 L0 96Z','1b1424')
 path('M7 9 L122 8 Q99 9 89 28 Q57 24 51 52 Q29 52 20 90 L7 90Z','992922')
 path('M14 17 L82 16 Q73 24 51 27 Q12 21 20 51 Q27 68 38 47 C32 60 21 43 37 36 Q62 36 47 51 Q28 54 22 72 L14 78Z','ffbd42')
 path('M47 15 Q9 14 13 49 M20 70 Q20 64 30 58 M103 12 Q90 12 85 22','5fac8c',1,5.1)
 pop()
def boardsD(y0,warm=0,pale=0):
 q='253851' if not warm else 'ca632c'
 if pale:q='ecaa55'
 rect(0,y0,540,963-y0,rainbow(0,y0,0,984,q,'a95226' if warm else '123657','eb9841' if warm else '1a2036'))
 for x in range(-480,1141,125):
  xx=270+(x-270)*.34
  ln(xx,y0,x,968,'351c2a',.65,1.41)
  ln(xx+2,y0,x+2,968,'ffe28b',.25,1.02)
 for j in range(9):
  y=y0+(960-y0)*(j/9)**1.68
  ln(-2,y,544,y,'1c142c',.46,2.13)
  ln(-2,y+2,544,y+2,'f8b252',.26,1.05)
 for i in range(112):
  x=(i*67.7)%523;y=y0+(92.63*i)%(972-y0)
  ln(x,y,x+(13.76*i)%34,y,'ffd473' if i%3 else '462337',.22 if warm else .11,.68+(i%2))
def gates(day):
 # 青石雨院和日光院
 sceneryD(2 if day else 0,0,-86,540,961)
 if day:rect(0,0,540,226,'fce97d',.12)
 background='ffe0a1' if day else '1c4050'
 rect(0,166,542,410,background)
 rect(0,465,540,125,'b3673e' if day else '173047')
 for d in (0,1):
  panelD(-15+434*d,263,131,171,'ffcb63' if not day else 'e1a754','411a2a')
  for j in range(5):rect(7+434*d+22*j,282,4,141,'4d2729')
  rect(-12+d*401,439,151,13,'762322')
 # 翼角屋瓦
 path('M-28 -21 Q41 120 203 89 Q458 118 579 6 L570 163 Q323 237 -6 169Z','121c32')
 for i in range(-1,21):
  u=i*30;y=186-42*((u-260)/273)**2
  X=u+(u-260)*.2
  stroke(u,y,u+8,y-44,X,y-52,X,y-103,'214956' if day else '123b54',1,24)
  stroke(u-5,y,u+4,y-44,X-5,y-52,X-5,y-103,'4b8882',.65,2.75)
  ov(u,y,15,11,'122238');ov(u,y,11,7,'366267')
  ln(u-6,y+3,u+2,y-2,gold,.63,1.48)
 path('M-9 29 Q124 100 284 88 Q421 101 573 0 L579 54 Q432 118 259 108 Q91 107 -9 63Z','102132')
 path('M-8 33 Q167 140 442 69 Q511 44 565 10','427975',1,5.84)
 rect(0,190,540,24,'321120');rect(0,201,540,7,'9a2c21')
 rect(106,216,329,380,'411b28')
 rect(205,271,137,289,'82412a' if not day else 'eca440')
 panelD(239,321,84,124,'fea636','551525')
 rect(211,474,125,14,'351324');rect(223,481,9,72,'351324');rect(307,481,10,72,'351324')
 ringD(274,446,.23,day)
 for d in [-1,1]:
  push(270,0);c.scale(d,1)
  path('M69 289 L145 244 L145 585 L69 553Z','a03623')
  path('M74 305 L136 278 L136 415 L74 409Z','ffd872' if day else 'b26236')
  for j in range(4):
   x=80+16*j;ln(x,302-6.66*j,x,412,'532120',1,4.28)
  for j in range(4):ln(72,315+26*j,138,288+33*j,'522022',1,3.22)
  path('M81 429 L130 432 L130 558 L81 543Z','792623')
  rect(149,206,43,371,'511526')
  rect(155,209,27,365,'ad3221' if day else '891e26')
  rect(159,210,5,361,'fd9640',.58)
  carved(157,211,91,-1)
  rect(141,544,56,26,'efbc72' if day else '2e5560',1,6)
  pop()
 boardsD(566,day,day)
 for j in range(3):
  w=149+j*21
  rect(270-w,550+j*26,2*w,27,'995333' if day else '193047')
  rect(268-w,550+j*26,2*w+4,10,'ffbe61' if day else '487275')
  ln(268-w,551+j*26,272+w,551+j*26,'fff09e',.56,1.36)
 for x in (100,437):ringD(x,262,.93,day)
 if day:
  poly([(208,661),(391,654),(484,978),(-110,978)],'ffcf6c',.42)
  for x,y in [(61,702),(107,678),(91,739),(512,845),(469,767),(32,884)]:crest(x,y,.65,55+x,'e58d28','eec451')
 else:
  for j in range(31):
   yy=641+j*10
   xx=94+18*sin(j)+j*.6
   ln(xx-22,yy,xx+21*sin(j*.77),yy,'db6233',.42,1.7)
   ln(370+30*cos(j),yy,417+21*cos(j*.26),yy,'f68528',.32,1.35)
def shutterD(which):
 day=which==12 or which==22
 lamp=which in [20,31]
 if day:sceneryD(2)
 elif which==31:sceneryD(0,-30,51,540,960)
 else:rect(0,0,540,960,'4e1d23')
 rect(0,0,540,88,'301729')
 rect(0,68,540,19,'8b2922')
 rect(0,86,540,4,gold)
 if day:
  if which==12:
   rect(0,514,540,180,'e5954a');rect(0,498,540,24,'7d291f')
   rect(0,492,540,7,gold)
  for i in [0,1]:
   rect(-33+i*494,90,107,601,'511b25')
   panelD(-58+i*500,115,116,360,'e3822c','531e24')
   for j in range(7):rect(-39+500*i,135+j*46,81,6,'73301c')
   rect(55+411*i,102,14,518,'a63221')
   carved(53+432*i,89,108,1-2*i)
  boardsD(653,1,1)
  if which==22:
   ov(275,769,422,103,'db722c');rect(0,779,540,181,'9b3722')
   ov(275,763,422,96,'f7ac50')
   for j in range(7):ln(3,708+23*j,537,708+23*j,'b83c1d',.32,2)
 else:
  if which==20:
   rect(0,99,540,570,'0f4152')
   panelD(61,106,419,376,'fac366','3c1c24')
   rect(90,151,358,295,rainbow(0,162,0,430,'e89944','ffe495','f4a13e'))
   for d in (0,1):rect(89+358*d,130,6,341,'652327')
   rect(15,480,516,22,'632329')
   rect(41,494,455,5,'e99337')
  if which==30:
   rect(0,109,540,495,'613031')
   for j in range(3):
    xx=54+j*147
    panelD(xx,160,139,310,['edb354','ffda82','b4c198'][j],'4d202b')
    for y in range(224,450,71):rect(xx+4,y,132,3,'913d2d',.32)
    for x in range(35,125,36):rect(x+xx,181,2,268,'473932',.19)
    panelD(xx,478,139,109,'92402b','452028')
    crest(xx+70,536,.86,j*18,'db7039')
   stroke(68,160,94,287,411,161,438,311,'60222d',.53,6)
   for j in range(23):
    x=111+14.5*j;y=233+22*cos(j*3.93)
    crest(x,y,.54+.26*sin(j*4.47),j*73,'98392c' if j%2 else '87472c','c59249')
  if which==31:
   rect(0,81,540,532,'673027')
   push(117,119);c.clipRect(s.Rect.MakeWH(307,293))
   sceneryD(0,-193,-50,553,982)
   pop()
   for x in (113,268,419):rect(x,103,10,315,'2b1624')
   for y in (107,250,400):rect(104,y,329,12,'37182a')
   for x in (110,378):
    for j in range(6):
     push(x,113+j*48);path('M4 0 L44 0 L44 44 L22 44 L22 20 L6 20 L6 49','321627',1,4.3);pop()
  boardsD(622,0)
  if lamp:
   x=488 if which==20 else 39
   rect(x-69,464,141,231,'511c26')
   rect(x-77,444,148,27,'8d2a21')
   rect(x-69,452,141,5,'ec982e')
   ov(x,442,36,9,ink)
   rect(x-6,371,12,73,'8e422c')
   ov(x,395,18,17,'ea8529')
   if which==20:
    path('M482 381 L469 338 Q481 320 477 295 L496 295 Q490 315 505 339 L498 381Z','ffcb60')
    path('M484 367 Q474 353 489 321 Q489 339 497 348 Q500 368 484 367Z','fff4be')
   else:
    panelD(-5,265,97,121,'ffc75d','#55222b'.lstrip('#'),False)
    petal61(43,322,1.55,20,'df3920')
  for j in range(2):
   rect(3+j*489,82,47,565,'351827')
   rect(7+j*489,92,15,555,'8c2d25')
   carved(25+490*j,85,124,1-j*2)
  for x in range(45,514,30):ov(x,77,4,4,gold)
def clinicD():
 sceneryD(1)
 rect(86,114,368,488,'1a293d')
 rect(103,187,334,416,'481628')
 rect(118,201,304,395,'124354')
 for d in (0,1):
  x=130+142*d
  panelD(x,237,137,174,'ffc75b','361c24')
  panelD(x,424,137,159,'15505c','1a273b')
  rect(x+9,251,119,144,'ffce6a')
  for y in [278,369]:rect(x+4,y,130,4,'5e2b2b')
  for X in (x+11,x+30,x+109,x+122):rect(X,247,4,149,'4e2826')
  ov(250+40*d,451,11,11,gold);ov(250+40*d,465,10,13,'e79434',1,3)
  carved(103+334*d,118,118,1-d*2)
 boardsD(596,0)
 rect(134,594,278,5,'ffbb41')
 for j in range(27):
  yy=603+j*13;xx=271+sin(j*2.45)*11;k=4+j*.91
  ln(xx-k,yy,xx+k,yy,'fc6928',.64,2+j%4)
 ringD(270,170,.76)
def yardmoonD():
 sceneryD(0,-29,-99,539,959)
 rect(0,226,540,750,'a6a89a')
 for j in (0,1):
  x=117+349*j;y=503+13*j
  rect(x-113,307,213,408,'617a7a')
  panelD(x-64,y-130,128,145,'ffc35a','291a31')
  rect(x-76,y+3,150,13,'762521')
  for u in range(4):rect(x-47+29*u,y-107,3,110,'663139')
  for xx in range(-107,130,27):
   push(x+xx,267+.43*(xx if j else -xx))
   path('M-17 52 L-14 -18 L21 -44 L16 55Z','213c54')
   ov(0,53,16,10,'0e2939');ov(0,52,10,6,'325761')
   pop()
 path('M209 332 L257 287 L430 970 L0 965Z','596572')
 path('M205 321 L242 311 L200 966 L-53 970Z','102c45')
 path('M230 309 L256 304 L405 960 L200 960Z','b18d72')
 for j in range(29):
  v=(j/28)**1.6;y=327+v*610
  ov(236+67*v,y,25+92*v,9+28*v,'17304b')
  ln(209-11*v,y-1,255+157*v,y+1,'729487',.91,2.73)
 stroke(534,108,331,38,395,270,178,255,hue,1,19)
 for j in range(33):
  x=200+(79*j)%354;y=366-.5*x+45*sin(j*51)
  petal61(x,y,.53+.64*(j%5)/5,j*33,'fb665c' if j%3 else 'ffdab3')
def shopD():
 rect(0,0,540,960,'491729')
 panelD(97,96,365,630,'702122','291123')
 for d in [0,1]:
  x=-39+440*d
  rect(x,47,145,645,'281323')
  for j in range(5):
   yy=116+119*j;rect(x,yy,143,17,'a4381d')
   ln(x,yy,x+143,yy,'ffd05c',.94,3.51)
   push(x+75,yy+67,1,(-1)**j*8)
   if (j+d)%3==0:
    path('M-33 16 L-28 -15 L4 -19 L15 -46 L41 -36 L37 -19 L23 -24 L27 16 L17 25 L8 4 L-15 3 L-22 27Z','e87d24')
    path('M-50 20 Q1 48 53 19 Q22 65 -50 20Z','ffb92d');ov(28,-36,2.6,2.6,ink)
   elif (j+d)%3==1:
    push(0,5,.67)
    luckyBall(0,0,.72,j*32);pop()
   else:
    for i in range(2):
     push(-24+48*i,5+4*i,.74,14-33*i)
     rect(-4,-2,8,48,'ebae50')
     ov(0,-14,33,32,'d42721')
     ov(0,-14,29,28,'f69226');petal61(0,-14,1.6,22,'bd231c')
     pop()
   pop()
  rect(x+137,0,11,724,'d57229')
 boardsD(692,1)
 for j in [0,1]:carved(0+540*j,5,149,1-j*2)
 ringD(429,149,1.02)
def draftSet(key):
 if key==10:clinicD()
 elif key in [11,41,42]:gates(key==42)
 elif key in (12,20,22,30,31):shutterD(key)
 elif key==21:
  sceneryD(1);ringD(222,448,.29);ringD(315,448,.29)
  for side in [0,1]:panelD(-97+539*side,241,189,244,'a33b22','411829')
 elif key==32:yardmoonD()
 elif key==40:shopD()
 else:sceneryD(key%10)
def makeStages(e):
 global c,bg,secondBG
 kept=c
 def create(i):
  global c
  if 50<=i<=52:return scenery[i%10]
  stage=s.Surface(1620,2880)
  c=m.c=M.c=stage.getCanvas()
  c.clear(col('16233c'))
  push(0,0,3)
  draftSet(i);pop()
  assert c.getSaveCount()==1
  im=stage.makeImageSnapshot()
  c=m.c=M.c=kept
  return im
 bg=list(bg)
 bg[e]=create(setId)
 if edition==5:
  bg=list(scenery)
  secondBG=[create(20),scenery[1],scenery[2]]
 if edition==3:secondBG=[create(20),create(21),create(22)]
 c=m.c=M.c=kept
