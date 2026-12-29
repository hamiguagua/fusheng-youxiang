# 短片道具。翼根、车轮、笼门和表针以物件自身的转轴驱动。
def sparrow(x,y,k=1,theta=0,perch=True,flap=1,mirror=1):
 push(x,y,k,theta);c.scale(mirror,1)
 t=T0
 if perch:
  for j in (-14,9):
   ln(j,3,j-4,29,'50222a',1,3);ln(j-11,29,j+8,29,'582929',1,3)
 path('M-25 0 L-93 -11 L-67 -2 L-86 5 L-27 13Z','15344a')
 inked('M-67 -11 Q-6 -9 11 -30 Q25 -54 45 -34 Q62 -7 24 13 Q-5 40 -67 -11Z','e5a34c')
 path('M-44 1 Q11 20 42 -18 Q27 32 -15 20Z','ffe5a0')
 inked('M7 -26 Q13 -57 37 -42 Q51 -38 50 -22 L28 -26 L21 -16Z','85351a')
 ov(30,-23,7,7,'fff3af');ov(31,-23,4.5,5,'171529');ov(33,-24,1.5,1.5,'ffffff')
 poly([(45,-23),(65,-18),(44,-15)],'c73822')
 path('M19 -17 Q30 -10 41 -16 L29 -6Z','402331')
 push(1,0,1,-14+3*sin(t*3.8) if perch else 16+64*flap*sin(t*16))
 inked('M15 -7 Q-1 -28 -36 -13 L-74 -31 L-59 -8 L-71 -10 Q-3 27 15 -7Z','116470')
 path('M-45 -13 Q-11 1 7 -7 M-57 -16 Q-49 -5 -19 4','ffd064',1,2.5)
 pop();pop()
def lockX(x,y,k=1,openV=0):
 push(x,y,k,-7*openV)
 push(-21,-11,1,-51*openV)
 path('M0 1 L0 -22 C0 -54 43 -54 43 -22 L43 3','552219',1,13)
 path('M0 0 L0 -22 C0 -54 43 -54 43 -22 L43 1','f9ca6d',1,7)
 pop();boxX(0,10,79,58,'9c4722','51212a',7,3);boxX(0,7,69,49,'f89c25','ffe18c',4)
 ov(0,4,8.6,8.6,'42172b');poly([(0,2),(8,23),(-8,23)],'42172b')
 ln(-24,-6,-9,-6,'fff6a8',1,3);pop()
def cage(x,y,k=1,op=0,locks=1,birdOn=True):
 push(x,y,k)
 ov(0,-227,19,22,'c57629',1,7)
 path('M-145 114 L-145 -79 C-135 -257 135 -257 145 -79 L145 114Z','281923',1,10)
 path('M-145 114 L-145 -79 C-135 -257 135 -257 145 -79 L145 114','f7b74f',1,5)
 ov(0,112,152,31,'5b2124');ov(0,109,146,23,'dfa241')
 ln(-134,57,141,57,'58221c',1,11);ln(-133,54,140,54,'f09b44',1,4)
 ov(-118,91,13,8,'8d4c23')
 for j in range(-5,6):
  w=j*25
  stroke(w,111,w,-106,w*1.18,-167,w*.16,-210,'452126',1,7)
  stroke(w-1,111,w-1,-106,w*1.18,-167,w*.16,-210,'fbca59',1,3.2)
 for y in [-101,-74,83,101]:
  ln(-146,y,146,y,'572126',1,11);ln(-146,y-2,146,y-2,'f9be59',1,5)
 boxX(0,2,131,152,'371a28' if not birdOn else '293641','864b29',4)
 if birdOn:sparrow(-4,23,.78,6*cos(T0*1.86),True)
 ln(-66,44,66,44,'f4a341',1,6)
 push(-66,0);c.scale(1-1.7*op,1)
 for i in range(6):ln(27*i,-75,27*i,78,'fabb48',1,4)
 for j in (-1,1):ln(0,76*j,134,76*j,'e78025',1,9)
 pop()
 for j in range(locks):lockX(58+30*j,30+55*j,.83,0)
 pop()
def swing(x,y,k,angle=0,pair=False):
 push(x,y,k,angle)
 for i in range(2):ln(i*158-79,-535,i*158-79,53,'652223',1,5)
 boxX(0,40,199,21,'cf6124','592418',4)
 for j in range(7):ln(-85+j*28,31,-77+j*28,52,'ffdb7c',1,4)
 sparrow(-38 if pair else 0,12,.67,3*cos(3*T0))
 if pair:sparrow(49,13,.63,-4,True,1,-1)
 pop()
def wheel(x,y,k=1,rot=0):
 push(x,y,k,rot)
 for r,q in [(52,'461623'),(49,'b7381b'),(45,'f8ab36'),(39,'6b1f20')]:ov(0,0,r,r,q)
 for j in range(8):
  push(0,0,1,j*45);boxX(0,-25,7,33,'eca34d',None);pop()
 ov(0,0,16,16,'9b2818');ov(0,0,11,11,'ffd15a');ov(-3,-3,4,4,'fff0aa')
 pop()
def pony(x,y,k,repair=1,distance=0,finish=True,th=0):
 push(x,y,k,th)
 ov(1,-2,147,14,'3a1228',.37)
 for j in (-1,1):
  for z in (-1,1):
   if j==1 and z==1:continue
   push(j*66+13*z,-84,.89,-8*j+z*8)
   boxX(0,33,21,98,'b75121','5d251e',7);boxX(0,77,24,19,'682e27')
   pop()
 inked('M-67 -119 Q-112 -154 -147 -96 Q-116 -110 -123 -66 Q-99 -95 -96 -112 L-74 -93Z','732426')
 inked('M-88 -105 Q-81 -137 -41 -129 Q24 -112 32 -166 Q36 -200 59 -211 L58 -237 L76 -221 L86 -228 L88 -215 Q110 -210 110 -193 L141 -157 Q150 -137 123 -133 L89 -151 L83 -101 Q73 -60 21 -65 L-53 -65 Q-108 -65 -88 -105Z','e68b32')
 path('M-84 -83 Q36 -74 74 -104 Q78 -72 36 -65 L-66 -65Z','af4721')
 inked('M65 -216 Q18 -223 11 -172 L-20 -154 L-1 -152 L-17 -129 Q39 -143 43 -173Z','a12920')
 path('M14 -164 Q22 -207 53 -209 M-64 -82 Q-3 -90 41 -86 M69 -193 L73 -163','ffca69',1,2.47)
 inked('M-57 -137 Q-9 -123 21 -134 L14 -91 Q-11 -79 -55 -97Z','15626c')
 path('M-49 -135 L-47 -103 Q-26 -92 7 -99 L14 -130','ffe17e',1,2.1)
 petal61(-23,-116,.93,13);ov(88,-190,7,7,'fff3a6');ov(88,-190,4.5,4.5,ink)
 ln(105,-206,86,-154,'ab2720',1,5);ln(110,-151,132,-175,'ac2721',1,6)
 for j in (-1,1):
  ov(j*66,-81,9,9,'944320');ov(j*66,-82,6,6,'ffca50')
 if repair>0:
  if finish:wheel(-71,-36,.72,distance*1.62)
  wheel(77+129*(1-repair),-36-23*sin(pi*repair),.72,distance*1.62-199*(1-repair))
 pop()
def dragon(x,y,k,th=0):
 push(x,y,k,th)
 for d in (-1,1):
  push();c.scale(1,d*(.56+.37*cos(T0*30)))
  for j in range(2):
   push(17-11*j,0,1,-39*j)
   inked('M0 0 C3 -127 80 -147 48 -81 Q25 -26 0 0Z','b7f8e1','126481',2.42)
   path('M0 0 Q21 -53 46 -106 M24 -62 L48 -84 M27 -77 L30 -84','428baa',1,1.7)
   pop()
  pop()
 for j in range(12):
  ov(3-j*10,0,7,7-j*.28,'542534');ov(2-j*10,-1,5.9,5.5-j*.29,'179fac' if j%3 else '38d7bc')
 ov(18,0,24,10,'0a416f');ov(18,-3,18,4,'53cfb7')
 for j in (-1,1):ov(41,6*j,9,8,'213036');ov(43,5*j,5,4,'59dbb1')
 pop()
def caterpillar(x,y,k=1):
 push(x,y,k)
 for i in range(8):
  v=6*sin(T0*6-i)
  yy=-11-abs(v)
  ln(-14*i,yy,-14*i+v,0,'401821',1,3)
  ov(-14*i,yy,13,11,'185958')
  ov(-14*i,yy-2,11,9,'96bb45' if i%2 else 'e0d246')
 ov(1,-24,15,16,'38854a');ov(5,-27,4,4,ink);ov(6,-28,1.44,1.44,cream)
 for j in (-1,1):ln(j*5,-33,j*12,-48,'1a473a',1,3)
 pop()
def brushBird(x,y,k=1,tips=1,side=1):
 push(x,y,k);c.scale(side,1)
 path('M-99 32 L-43 -2 Q-31 -7 -4 -7 Q37 -4 46 -26 Q60 -54 76 -32 L95 -21 L74 -18 Q51 42 -22 36 L-91 58 L-59 39Z','184052',1,4.15)
 path('M-38 -6 Q-17 -19 -66 -64 Q-4 -65 27 -9','0a6473',1,5.28)
 if tips>.01:
  push(7,6,tips)
  path('M-19 3 Q-95 -31 -149 -19 L-129 -7 L-142 -6 Q-71 41 -18 15','a62a22',1,4.91)
  pop()
 ov(64,-30,3.95,3.95,ink);pop()
def gearX(x,y,k=1,th=0,colr='da8036'):
 push(x,y,k,th)
 for j in range(12):
  push(0,0,1,j*30);boxX(0,-46,15,21,colr,'562118',1);pop()
 ov(0,0,44,44,colr);ov(0,0,36,36,'632d24',1,4)
 for i in range(6):
  push(0,0,1,60*i);ov(0,-24,7.4,7.4,'54232a');pop()
 ov(0,0,14,14,'ffde83');ov(0,0,7,7,ink);pop()
def sketchRoom(x,y,k=1,mode='全家福',number=3):
 push(x,y,k);boxX(0,0,241,194,'872d22','47142a',6)
 boxX(0,0,222,171,'ffe6b2','eda639',1,4)
 if mode in ('全家福','照片','合影'):
  ov(74,-58,15,15,'df653b')
  for j in range(number):
   push((j-(number-1)/2)*57,9 if number>2 and j==number//2 else -19,.89 if j%2==0 else .84)
   inked('M-28 70 L-21 28 Q0 9 21 28 L28 70Z',['166671','e59935','c43321','146173'][j%4])
   ov(0,0,25,27,'f3b979');ov(0,0,25,27,'422128',1,1.8)
   path('M-24 5 Q-34 -17 -16 -24 Q15 -44 27 -6 L12 -17 L2 -10 L3 -16 L-23 -6Z',ink)
   for a in (-1,1):ov(a*9,0,3,4,ink)
   path('M-7 9 Q0 16 8 9','ac291c',1,2)
   pop()
 elif mode=='画':brushBird(9,4,.68)
 else:
  writeX(mode,0,-21,43,'982521',True);starpaper(0,31,27,2)
 pop()
def seedTree(x,y,k=1,lean=0):
 push(x,y,k,lean)
 inked('M-14 81 Q-3 32 -8 -16 L-68 -69 L-17 -45 L1 -16 L27 -89 L66 -104 L35 -74 L12 -31 L12 81Z','8a4624')
 for j in range(6):
  push(cos(j*1.75)*(53+9*sin(j)),-75+32*sin(j*1.75),1,21*j)
  ov(0,0,42,40,'134955')
  ov(-3,-5,39,35,'6a9a47' if j%2 else '308375')
  for q in range(4):crest(16*cos(q*1.7),13*sin(q*1.7),.5,q*67,'9ec655','547238')
  pop()
 pop()
def chalkGrid(x,y,k=1,b=0,wings=0):
 push(x,y,k)
 boxX(0,0,262,264,'ffe7ac','a83525',3,4)
 for j in range(12):
  for flag in (0,1):
   q=-122+21*j
   if flag:ln(0,q,0,q+11,'b33322',.71,1.86)
   else:ln(q,0,q+11,0,'b33322',.71,1.86)
 if b:writeX('人',0,68,188,'142136',True,b)
 if wings:brushBird(23,10,1.09,wings)
 pop()
def obj(what,x=270,y=494,k=1,angle=0,v=1):
 push(x,y,k,angle)
 t=T0;a=what
 if a=='格':chalkGrid(0,0,.86,0,1)
 elif a=='路' or a=='底片':mapX(0,0,.81,a=='底片')
 elif a=='泥人':mudX(0,50,1.17,2)
 elif a in ('红花','花'):petal61(0,0,6.67,8+3*sin(t*3),'d52126','ffce4a')
 elif a in ('纸鸟','鸟'):paperbird(t,0,0,.94,4,1,1)
 elif a=='旗':
  ln(-62,-123,-62,123,'552b26',1,11);ln(-61,-117,-61,115,'e8b751',1,3)
  inked('M-60 -121 Q13 -138 39 -114 L117 -119 L97 -67 L122 -11 Q47 13 -1 -7 L-61 2Z','cd2819')
  starpaper(-13,-63,35,-8)
 elif a in ('全家福','照片','合影','奖状','画','荣誉'):sketchRoom(0,0,1,a)
 elif a in ('银牌','金牌'):
  for sign in (-1,1):
   ln(72*sign,-139,0,-18,'ad2822',1,28);ln(72*sign,-139,0,-18,'ffd974',1,3)
  ov(0,29,82,82,'884c26');ov(0,27,76,76,'ffe17e' if a=='金牌' else 'd4ddd2')
  ov(0,27,65,65,'804927',1,2.35)
  writeX('贰' if a=='银牌' else '壹',0,52,75,'934020',True)
 elif a=='拳':bumpFist(t,-63,-7,1.51,0,1,False,.43,True,.21)
 elif a=='手':foreX(0,110,1.57,0,1,.05,.34)
 elif a=='影':silhouette(0,-43,.71,4)
 elif a in ('钟','表','旧表'):timepiece(0,0,1.81,-6,t/43,a=='钟')
 elif a=='齿轮':
  gearX(-27,17,1.31,t*31);gearX(56,-45,.87,13-46*t)
 elif a in ('椅','课桌','凳'):
  if a=='椅':
   boxX(0,-48,156,134,'b35528','622127',9)
   for j in range(4):boxX(-51+j*34,-59,17,74,'502126',None,5)
  stool(0,19,1.16 if a=='课桌' else 1)
  if a=='课桌':boxX(0,-12,242,41,'d79241','6b302a',3)
 elif a in ('树','树苗'):seedTree(0,53,.98,5*sin(t*2))
 elif a=='风筝':
  inked('M0 111 L-35 1 L-121 -72 L0 -37 L102 -111 L63 -1Z','cd3020')
  path('M0 81 L-29 0 L-95 -55 L0 -16 L79 -84 L52 -8Z','f6c435')
  path('M0 -26 L0 111 M-115 -68 L55 4 M96 -99 L-32 4','482430',1,3)
  for d in (-1,1):ov(35*d,-23,16,16,'154d63');ov(35*d,-24,7,7,cream)
  stroke(0,111,-42,161,79*sin(t),171,63*sin(t),241,'c5422b',1,5)
 elif a in ('盒','工具箱'):
  boxX(0,0,235,143,'994121','472126',12)
  boxX(0,-45,241,57,'c56926','642524',8)
  for sign in (-1,1):rect(73*sign-8,-69,16,139,'f3ad44')
  lockX(0,0,.65,.15)
 elif a in ('标签','票','名片'):
  boxX(0,0,219,107,'ffe7b0','892a1b')
  writeX({'标签':'坏孩子','票':'照城站','名片':'梁 衡'}[a],0,14,41,'85232a',True)
 elif a=='船':
  push(0,16,1,4*sin(t*2));inked('M-118 -32 L-47 -16 L7 -106 L48 -19 L122 -51 L78 38 L-66 50Z','ffedba')
  path('M7 -106 L6 -10 L48 -19Z M122 -51 L-41 7 L78 38Z','d58949');ln(-116,-31,33,19,'97411c',1,3);pop()
 elif a=='榜':
  boxX(0,0,214,263,'fcdd98','8c2424')
  writeX('红 榜',0,-76,34,'a51d1b',True)
  for j,q in enumerate(('一   方林','二   余照','三   夏蓉','四   何同')):writeX(q,0,-28+j*39,25)
 elif a=='卷':cardX(0,0,.9,'100','语 文',True)
 elif a=='木马':pony(0,95,.83,1,t*4)
 elif a=='尺':
  boxX(0,0,256,55,'f7c056','723017')
  for i in range(25):ln(i*10-120,-26,i*10-120,-4 if i%5==0 else -14,'673322',1,2)
 elif a=='书':
  for d in (-1,1):
   push();c.scale(d,1)
   inked('M0 -91 Q58 -120 121 -91 L121 91 Q79 68 0 104Z','ffdf9f')
   for j in range(8):ln(15,-72+20*j,107,-83+20*j,'773029',.58,1.51)
   pop()
 elif a=='灯':lamp5(t,0,135,.76,v,0)
 elif a.startswith('纸'):cardX(0,0,.89,a[1:])
 elif a=='空':pass
 else:propMore(a,v)
 pop()
