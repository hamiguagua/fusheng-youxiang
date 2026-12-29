import skia as s,numpy as np,moderngl as gl,random, re, sys,os,subprocess
from math import *
from functools import lru_cache
from PIL import Image
from pathlib import Path
os.chdir(Path(__file__).parent)
ff=os.environ.get("FFMPEG","ffmpeg")
def sat(x):return max(0,min(1,x))
def E(a,b,t):
 u=sat((t-a)/(b-a));return u*u*(3-2*u)
def L(a,b,u):return a+(b-a)*u
@lru_cache(None)
def hexval(q):return int(q,16)
def col(q,a=1):return hexval(q)|(int(sat(a)*255)<<24)
def mix(q,r,u):return '%02x%02x%02x'%tuple(round(L(a,b,sat(u))) for a,b in zip(bytes.fromhex(q),bytes.fromhex(r)))
def grad(x,y,X,Y,*cs):
 return s.GradientShader.MakeLinear([(x,y),(X,Y)],[col(q) if isinstance(q,str) else col(*q) for q in cs])
def paint(q,a=1,w=0):
 p=s.Paint(AntiAlias=True)
 if isinstance(q,str):p.setColor(col(q,a))
 else:p.setShader(q);p.setAlphaf(sat(a))
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(s.Paint.kRound_Cap);p.setStrokeJoin(s.Paint.kRound_Join)
 return p
def rect(x,y,w,h,q,a=1,r=0):
 z=s.Rect.MakeXYWH(x,y,w,h)
 if r:c.drawRoundRect(z,r,r,paint(q,a))
 else:c.drawRect(z,paint(q,a))
def ov(x,y,w,h,q,a=1,b=0):c.drawOval(s.Rect.MakeLTRB(x-w,y-h,x+w,y+h),paint(q,a,b))
def ln(x,y,X,Y,q,a=1,w=1):c.drawLine(x,y,X,Y,paint(q,a,w))
def poly(pts,q,a=1,w=0):c.drawPath(s.Path.Polygon(pts,not w),paint(q,a,w))
@lru_cache(1200)
def shape(st):
 p=s.Path();tok=iter(re.findall(r'[MLQCZ]|-?\d+\.?\d*',st))
 for k in tok:
  f,n={'M':(p.moveTo,2),'L':(p.lineTo,2),'Q':(p.quadTo,4),'C':(p.cubicTo,6),'Z':(p.close,0)}[k];f(*[float(next(tok)) for _ in range(n)])
 return p
def path(st,q,a=1,w=0):c.drawPath(shape(st),paint(q,a,w))
def glow(x,y,r,q='ff9236',a=.6):
 if a<=.002 or r<=0:return
 g=s.GradientShader.MakeRadial((x,y),r,[col(q,j) for j in (1,.55,.2,.046,0)],[0,.13,.36,.69,1])
 ov(x,y,r,r,g,a)
def push(x=0,y=0,k=1,theta=0):
 c.save();c.translate(x,y);c.rotate(theta);c.scale(k,k)
def pop():c.restore()
def cam(x,y,k,theta=0):
 push(270,480,k,theta);c.translate(-x,-y)
def fire(x,y,r,a=1):
 glow(x,y,r*8,'ff6020',a*.64);ov(x,y,r,r,'fff6bd',a)
def star(x,y,r,a):
 fire(x,y,r,a);push(x,y,r/4,12)
 path('M0 -16 Q1 -1 10 0 Q1 1 0 16 Q-1 1 -10 0 Q-1 -1 0 -16','fff9dc',a*.95);pop()
def dust(t,n=130,a=1):
 rng=random.Random(16);u=rng.uniform
 for i in range(n):
  x=u(-80,620)+sin(t*.47+i)*18;y=(u(0,1200)-t*u(5,24))%1200-120
  ov(x,y,u(.25,1.4),u(.4,1.7),'fff2ba',a*u(.1,.7)*(.65+.35*sin(i+t*2)))
def skyline(t):
 rect(-300,-400,1150,1800,grad(0,-90,0,860,'0a1329','203639','41645e','192644'))
 rng=random.Random(23);u=rng.uniform
 for j in range(3):
  for i in range(21):
   x=(i*60-t*(17+26*j))%1260-340;y=u(150,510)+j*90
   if i%3==0:ln(x+17,y,x+17,y-47,'1c384f',1,1.5);ov(x+17,y-47,1,1,'ff8156')
   rect(x,y,62,800,['253f43','132c31','0b1a20'][j])
   for m in range(16):
    X=x+u(3,55);Y=y+u(5,342)
    rect(X,Y,u(2,7),u(3,9),rng.choice(['fcaf69','91d4ea','ffdfab']),u(.1,.74))
 for i in range(68):
  x=(u(0,900)-t*109)%900-180;y=u(380,680)
  glow(x,y,u(8,33),'ffab68' if i%4 else '88ddff',.72)
 for y in (636,658,705):ln(-180,y,800,y,'0e1e36',.73,5)
 rect(-200,-100,1000,1200,grad(-150,480,630,480,('090e20',.96),('153731',.42),('12272b',.18)))
 for i in range(370):
  x=u(-120,640);y=(u(0,1120)+t*u(.7,7)+(t*38 if i%16==0 else 0))%1120-100
  r=u(.4,2.5);ln(x,y,x+2,y-r*u(2,9),'afddff',.12,r*.53)
  ov(x,y,r*.72,r,'081d31',.51);ov(x,y+r*.48,r*.46,r*.29,'b0e6ff',.52)
 for x in [-40,524]:
  rect(x,-170,60,1310,'081525');rect(x,-170,4,1310,'4b6c82')
 rect(-140,810,850,400,'081627');rect(-140,810,850,6,'486278')
 rect(-100,50,720,13,'99d4f0',.1)
def face(t,b,warm,blink,wind):
 # hand inked profile, origin at nape
 skin=grad(-52,0,154,-69,'25203a',mix('635563','ae665a',warm),mix('b7a999','ffddae',warm))
 rim=mix('95b8cf','fff4cd',warm)
 push(0,0,1,b)
 path('M-57 -118 L51 -91 Q20 -31 47 29 L-74 74 Q-39 9 -57 -118',grad(-35,20,45,10,'1c1930','834f51'))
 profile='M-87 -127 C-100 -248 57 -300 104 -199 Q130 -158 116 -121 Q113 -112 137 -88 Q142 -83 127 -79 L121 -76 Q118 -71 121 -65 L116 -61 L119 -56 L114 -52 Q115 -30 102 -28 Q74 -27 31 -45 Q11 -57 -2 -80 Z'
 path(profile,skin)
 path('M109 -179 Q116 -116 102 -106 Q109 -100 124 -84 L113 -80 Q108 -60 99 -48 Q95 -38 72 -34 L95 -26 L127 -27 L151 -95 L122 -180', 'ffc78a',0)
 path('M115 -143 Q119 -119 115 -116 Q114 -109 137 -88 Q141 -83 122 -78 M120 -77 L121 -66 L116 -61 L119 -56 L114 -52 Q115 -30 102 -28 Q89 -27 73 -32',rim,.85,1.9)
 path('M120 -65 Q111 -62 104 -65 Q111 -61 116 -61','461e33')
 path('M113 -55 L117 -56',rim,.8,1.4)
 glow(77,-85,36,'f98156',.33)
 for i in range(5):ov(64+i*5,-87+sin(i*4)*3,.73,.69,'6d3a43',.6)
 path('M57 -137 Q76 -151 98 -141 Q76 -146 57 -134','221b2b')
 push(87,-116)
 if blink>.07:
  c.save();c.scale(1,blink)
  eye='M-18 0 Q-6 -11 13 -6 Q18 -2 14 7 Q-2 11 -18 0'
  path(eye,'ffe1b0',.76)
  c.save();c.clipPath(shape(eye),doAntiAlias=True)
  ov(6,-1,8,11,'261727');ov(8,3,5,6,'a76436');ov(7,-2,4.8,7,'190f1d')
  ov(10,-4,2.3,2.5,'fffee3');ov(4,4,1,1,'ffd881')
  pop();pop()
 path('M-19 0 Q-4 -13 14 -7 L20 -11 Q17 -6 14 -4 Q-6 -8 -19 0' if blink>.52 else 'M-19 0 Q1 5 17 -1 Q5 9 -19 0','161222')
 pop()
 hair=grad(-50,-30,39,-265,'050a0f','111721',mix('223038','59404a',warm))
 path('M-74 17 Q-126 -33 -124 -118 C-148 -253 9 -320 90 -241 Q127 -215 127 -159 L119 -177 Q120 -152 102 -134 Q108 -165 93 -186 Q92 -158 59 -132 L69 -149 Q39 -118 33 -86 L26 -112 Q14 -56 30 -37 Q10 -44 2 -70 Q-13 -10 -35 -3 L-31 -21 Q-49 7 -74 17',hair)
 path('M-18 -100 C-44 -138 -60 -93 -29 -76 Q-9 -62 -18 -100',skin)
 path('M-36 -97 Q-31 -111 -23 -89 Q-32 -93 -28 -82','512f43',.8,1.7)
 path('M-129 -134 Q-120 -238 -24 -254 Q41 -273 90 -239 Q27 -266 -44 -229 Q-98 -203 -129 -134','6887ac',.16)
 path('M-91 -206 Q-32 -281 58 -240 Q-22 -261 -91 -206',rim,.19)
 for i in range(10):
  push(13,-194,1,i*4-20)
  path('M-118 59 Q-70 -99 57 -42',rim,.075+.05*sin(i),1+i%3);pop()
 for i in range(7):
  push(-77,-102,1,i*6-22+wind*sin(t*2+i)*3)
  path('M-21 -48 Q-52 35 -85 54 Q-50 43 -16 10 Q-37 56 -54 66 Q5 52 13 -26','0b1021',.92)
  path('M-27 -49 Q-62 58 -105 50','192237',.95,1.4);pop()
 path('M48 -254 Q130 -236 127 -159 M93 -186 Q93 -155 59 -132 M119 -177 Q122 -155 102 -134',rim,.9,1.6)
 path('M64 -207 Q78 -150 30 -125 M34 -185 Q-16 -111 12 -41 M42 -251 Q141 -240 136 -154','171627',.85,1.3)
 path('M-101 -223 Q-17 -314 59 -255 M-96 -219 Q-48 -272 22 -271',rim,.38,1.2)
 # twin enamel pins
 for i in range(2):
  ln(-31,-153+i*9,10,-169+i*9,'121224',1,6)
  ln(-31,-154+i*9,9,-170+i*9,'e5a548',1,3.4);ln(-30,-155+i*9,4,-169+i*9,'ffecac',.7,1)
 pop()
def scarf(t,w):
 path('M-185 487 L-168 202 Q-169 80 -88 48 L21 69 Q119 143 116 359 L134 510',grad(-114,160,134,105,'080f21','13262c','315156'))
 path('M-160 119 Q-44 0 22 137 Q-46 69 -160 119','67979e',.25)
 path('M-141 263 C-136 33 19 58 33 190 L44 447 L-181 470',grad(-128,120,35,160,'1b3439','0e252e','0a171e'))
 path('M-130 190 Q-107 68 -21 112','6693a2',.4,1.6)
 path('M-110 268 L-34 224 L-88 242 M-123 315 L-33 273 L-97 286','0b1426',.56)
 path('M-111 5 L-157 46 Q-170 103 -121 154 L-99 126 Q-143 63 -63 33','091524')
 fabric=grad(-120,30,105,30,'361c2b',mix('611725','94241e',w),mix('aa2a21','ed492e',w))
 path('M6 55 L68 39 Q70 137 117 211 L65 243 Q18 140 6 55',fabric)
 for i in range(11):ln(67+i*4.7,241-i*2.85,74+i*4.7,255-i*2.85+sin(i)*4,'a62421',1,2)
 path('M-100 6 Q-65 -15 30 -6 L66 0 Q91 0 80 31 Q93 44 67 71 Q21 109 -112 65 Q-136 47 -105 34 Q-122 18 -100 6',fabric)
 path('M-108 31 Q-3 68 80 23 Q23 81 -108 31 M-116 55 Q5 100 61 66 Q5 112 -116 64','330b16',.63)
 path('M-89 0 Q32 -11 73 2 Q90 7 80 28 M-2 85 Q60 85 82 42', 'ff956a',.76,2)
 for i in range(28):
  x=-91+i*6;ln(x,9,x-4,27+8*cos(i*.2),'fa724e',.18,1.5)
def portrait(t,close=False):
 w=E(2.4,5,t) if not close else 1
 if close:
  rect(-100,-100,800,1240,grad(90,0,490,830,'0a1124','411b21','942a19'))
  for i in range(14):glow(250+280*sin(i*27+t*.21),450+420*cos(i*8+t*.35),25+i%5*10,'ed5533',.45)
  cam(260+8*t,470,1.75+t*.06)
 else:
  cam(245+5*t,465-5*t,1.02+.032*t)
  window(t);glow(515,370,390,'db4b22',w*.81)
  glow(478,294,200,'ff4d1c',w*.35)
  rect(-120,550,275,604,'0a1729',1,54)
 push(194 if close else 202,552 if close else 587+1.8*sin(2*t),1.37 if close else 1.21)
 b=(-5-6*E(0,4,t)) if close else (17-24*E(2.6,4.9,t))
 blink=1-max(exp(-((t-v)/.094)**2) for v in ([1.4,3.92] if close else [1.2,2.8]))
 face(t,b,w,blink,1);scarf(t,w)
 pop()
 glow(490,325,310,'e76228',w*(.42 if close else .24))
 if close:
  dust(t,100);glow(352,369,70,'ffca6a',.25+.1*cos(t*3))
  for i in range(8):
   p=sat((t-i*.45)/3);ember(246+i*3+156*p+12*sin(p*7+i),590-421*p,3+i%3,sin(pi*p),p*210)
 pop()

def lamp(x,y,k,t,bright=1):
 push(x,y,k,3*sin(t*1.72+x))
 ln(0,-120,0,-37,'100e14',1,1.6)
 rect(-14,-45,28,9,'251015')
 ov(0,0,36,41,grad(0,-40,0,40,'701519','c42614','8e110e'))
 glow(0,0,92,'ff3907',.9*bright)
 ov(0,0,29,38,grad(-30,0,30,0,'aa160b','ff7628','aa160b'),.84*bright)
 for i in range(-3,4):
  v=i*10
  p=s.Path().moveTo(i*3,-39).cubicTo(v*1.46,-30,v*1.46,30,i*3,39)
  c.drawPath(p,paint('64110d',.68,1.1))
 for i in range(-7,8):ln(-sqrt(1-(i/8)**2)*33,i*5,sqrt(1-(i/8)**2)*33,i*5,'7b170a',.23,.7)
 rect(-14,38,28,7,'3a1211');rect(-12,40,24,2,'e08b36')
 ln(0,45,0,53,'efb555',1,2);ov(0,55,3,3,'c35116')
 push(0,56,1,5*sin(2*t+x))
 for i in range(7):ln(i-3,0,i*1.9-5,35+4*cos(i),'bf1a10',1,1.8)
 pop()
 glow(0,0,157,'ff370e',.38*bright)
 if bright<1:rect(-38,-46,76,144,'120e15',.0)
 pop()
def window(t):
 rect(-200,-300,1000,1700,grad(0,0,0,850,'091218','365554','0c1821'))
 rng=random.Random(39);u=rng.uniform
 for i in range(5):
  x=(i*202-t*39)%1010-260;y=376+50*sin(i*21)
  rect(x,y,210,490,'112328');poly([(x-34,y+20),(x+64,y-72),(x+142,y-72),(x+238,y+20)],'121a22')
  for j in range(7):
   X=x+14+j*25;rect(X,y+71,18,102,'a6432f',u(.1,.59))
   for h in range(4):ln(X,y+78+h*24,X+17,y+78+h*24,'181416',.7,2)
 for i in range(3):
  x=90+i*308-t*78;y=220+30*i
  ln(x-174,y-118,x+154,y-89,'070e15',1,4)
  lamp(x,y,1.1,t,.84)
 rect(-160,-100,930,1060,grad(20,150,120,805,('020810',.65),('15272b',.19),('06101c',.63)))
 for i in range(440):
  x=u(-120,640);y=(u(0,1160)+t*u(.7,7)+(t*50 if i%12==0 else 0))%1160-110
  r=u(.4,2.3);ln(x,y,x+2,y-r*u(2,9),'b1dddc',.14,r*.55)
  ov(x,y,r*.72,r,'081d21',.61);ov(x,y+r*.48,r*.46,r*.29,'b0e6dd',.63)
 for x in [-43,518]:
  rect(x,-170,66,1310,'100e13');rect(x,-170,4,1310,'60423a')
  for i in range(9):rect(x-30,-65+i*116,29,82,'21161b',.92)
 rect(-140,803,850,400,'090e13');rect(-140,803,850,5,'773d30')
 rect(-100,28,790,73,'0e1016')
 for i in range(12):
  x=i*50-30
  poly([(x,102),(x+23,131),(x+47,102)],'27161a',1,4)
def ember(x,y,r,a,t):
 if a<.01:return
 push(x,y,1,t);glow(0,0,r*7,'ff4811',a*.68);poly([(-r,.23*r),(0,-r*.69),(r,0),(-.26*r,r*.74)],'ffe19c',a);pop()
def rain(t,n,a):
 u=random.Random(873).uniform
 for i in range(n):
  y=(u(0,1200)+t*u(310,643))%1200-130
  x=(u(0,810)-y*.09)%810-140
  ln(x,y,x-1,y+u(6,29),'b1dada',u(.04,.4)*a,u(.35,1))
def sky(t):
 rect(-240,-520,1100,1800,grad(0,-170,0,630,'02060d','1a3034','53665d','200e15'))
 for i in range(11):
  push(-70+i*76+22*sin(t*.3+i),72+sin(i*19)*66,1)
  c.scale(1,.21);glow(0,0,310,'07111a',.5);pop()
 for j in range(2):
  for i in range(7):
   x=-235+i*154+64*j;y=195+sin(7*i+j)*82+j*55
   rect(x,y,170,346,'112025' if j==0 else '12171b')
   poly([(x-30,y+14),(x+58,y-49),(x+99,y-52),(x+211,y+14)],'132025' if j==0 else '0c1116')
   for l in range(6):rect(x+12+l*20,y+28,11,33,'b64c2e',.31+.28*sin(i*5+l*9))
def player(t,k,x,y,back=False):
 # embroidered robe and bead crown
 push(x,y,k)
 ink='100c13';red='5e131b' if not back else '230f16'
 d=sin(t*1.38)*2
 ov(0,0,55,6,'05040b',.68)
 path('M-17 -105 Q-34 -87 -25 -52 L-38 -5 Q-5 5 38 -5 L26 -61 L19 -106',grad(-37,0,37,0,'1b0e18',red,'270e18'))
 for i in range(-4,5):ln(i*4,-76,i*7.5,-6,'e17c38',.22,1.2)
 for j in [-1,1]:
  push(0,-107);c.scale(j,1);c.rotate((6+d+11*sin(t*.5)) if j==1 else -7+d)
  path('M5 -6 Q21 -12 38 2 L54 -15 L70 6 Q67 57 42 75 L17 55 L12 8',red)
  path('M54 -15 L70 6 Q69 50 42 75 L38 71 Q60 39 54 -15','d08442',.75)
  path('M59 -9 L76 -11 Q90 48 74 93 Q71 55 63 53 L61 86 Q51 52 59 -9','edcea5' if not back else '57231f',.88)
  for i in range(5):ov(35+7*sin(i*2),22+6*i,3,4,'c38d4f',.64)
  pop()
 if back:
  for j in [-1,1]:
   push(0,-68);c.scale(j,1)
   path('M1 -31 Q11 -22 19 -29 Q22 -16 11 -9 Q25 -15 21 -1 Q18 -8 14 -4 Q11 2 2 3 Q18 9 21 29 Q12 6 2 10 Q24 28 23 52 Q18 37 6 27 Q10 39 9 54','ba5a2d',.81,1)
   path('M6 -8 Q18 -16 16 -21 Q15 -16 5 -16 Q12 -12 6 -8 M4 7 Q8 -1 14 2 Q8 -5 4 -1','d48844',.86)
   for i in range(5):
    ov(19+2*sin(i),32+i*4,1.25,1.75,'da843e',.83)
   pop()
  ov(0,-79,6,6,'f4872f',.8,1.4)
  ov(0,-79,2,2,'f6af4b')
 push(0,-129,1,3*sin(t*.61))
 ov(0,0,23,29,ink)
 if not back:
  path('M-16 -9 Q0 -20 16 -9 L14 8 Q0 34 -14 8','f4d7af')
  path('M-15 -7 L-4 -1 L-2 1 L-12 -1 M15 -7 L4 -1 L2 1 L12 -1','56152a')
  ov(0,12,3,1.6,'92131a')
 for j in (-1,1):
  for i in range(3):
   x=j*(20+i*4);ln(x,-15,x+2*d,26+i*7,'d79a44',.9,1.3);ov(x+2*d,26+i*7,2.5,4,'c12914')
  for i in range(2):
   push(j*12,-17);c.scale(j,1);c.rotate(d+i*10)
   path('M0 0 C30 -83 90 -65 97 -19','1d1620',1,3);path('M0 0 C30 -83 90 -65 97 -19','ffc472',.77,1);pop()
 for i in range(-5,6):
  x=5.1*i;y=-16-20*cos(i*.29)
  ov(x,y,5.8,7,'a12415');ov(x-1,y-2,2,2,'ffd588');ov(x*.8,y+10,2,2,'f1c26b')
 ov(0,-45,7,7,'cd2614');ov(-1,-47,3,2,'ffe196')
 pop();pop()
def stage(t,v):
 sky(t);rain(t,300,.32)
 push(270,366)
 rect(-313,-191,626,301,'210f15')
 for i in range(-12,13):
  x=i*25
  rect(x-11,-142,22,228,grad(x-11,0,x+11,0,'220c12','581518','3e1418'))
  for j in range(6):rect(x-9,-111+j*31,18,29,'ca5c25',.17)
 rect(-135,-154,270,245,grad(-133,0,133,0,'210d16','8d291c','200e17'))
 for i in range(-10,11):ln(i*12,-132,i*12,66,'f69547',.13,1)
 for k in (-1,1):
  push();c.scale(k,1)
  path('M0 -197 L276 -196 Q298 -194 364 -247 Q315 -117 233 -117 L0 -117','100e12')
  for i in range(12):
   push(0,i*4)
   path('M0 -192 L205 -192 Q305 -186 349 -227','74867b',.32,1.6);pop()
  path('M0 -150 L214 -150 Q281 -147 338 -191 L336 -184 Q301 -135 217 -134 L0 -134','120e12')
  path('M0 -148 L217 -148 Q281 -146 338 -191','a88757',.86,2)
  rect(0,-129,285,33,'501c1a');rect(0,-124,286,2,'c58041')
  for i in range(13):
   x=i*21;rect(x,-120,19,20,'241217')
   poly([(x+9,-118),(x+16,-110),(x+9,-102),(x+2,-110),(x+9,-118)],'ba7240',.71,1)
  path('M0 -96 Q42 -56 133 -80 Q170 -66 190 -28 L210 -98',grad(0,-98,0,-52,'260d15','9b1e16'))
  path('M0 -95 Q66 -44 159 -88','e19141',.87,2)
  path('M42 -92 Q83 -60 142 3 L132 78 L220 78 L212 -95',grad(126,0,219,0,'640c11','ad2217','310c15'))
  path('M63 -83 Q96 -55 145 2 L132 78 M98 -88 Q123 -32 158 5 L163 71','ed6032',.63,2)
  for x in (184,268):
   rect(x,-100,27,183,grad(x,0,x+27,0,'2e1116','82241a','290d12'))
   for y in (-102,-94,60,68):rect(x-5,y,37,6,'90542d')
  lamp(227,-48,.7,t,.8);lamp(127,-68,.33,t,1)
  pop()
 rect(-340,77,680,150,'120d13')
 for j in range(4):
  rect(-320,76+j*11,640,3,'87432b')
  rect(-83-j*16,78+j*11,166+j*32,8,'52231e')
 glow(0,-10,231,'ff5716',.36+.4*v)
 r=28+v*52+1.7*sin(3*t)
 for j in range(7):ov(0,-17,r+5+2*j,r+5+j*2,'ffab4c',.37 if j%3==0 else .1,.8)
 ov(0,-17,r,r,'ff8a2a');glow(0,-17,2.8*r,'ffaa36',.94)
 ov(0,-17,r*.93,r*.93,'ffde85',v*.69)
 player(t,.69,0,74)
 pop()
 for i in (-1,1):
  x=270+i*209
  lamp(x,59,1.19,t,.77)
  for j in range(3):lamp(x-i*(60+j*37),83+j*9,.51-j*.09,t,.62)
  ln(x,0,270+i*31,92,'110f13',1,1.7)
def doll(x,y,k,t,turn=0,seed=0):
 push(x,y,k,1.3*sin(seed+t*1.9)+turn*(E(5.7,7.7,t)*E(10,8,t)*11))
 dark='080f17' if seed%2 else '0b1219'
 path('M-47 75 L-43 34 Q-43 18 -12 14 L-10 -6 L10 -6 L13 14 Q42 20 43 31 L50 74',grad(-37,18,37,50,'241921',dark,'0c0d14'))
 path('M-45 36 Q-47 18 -12 14 L-12 8 Q-38 23 -45 36 M12 12 Q34 20 43 30 L44 39 Q42 23 12 12','d75532',.6)
 path('M-17 12 L0 19 L18 12 L17 17 L0 23 L-17 16','7b3427',.73)
 ov(0,-9,24,29,'080b12')
 if seed%3==1:ov(-2,-36,11,9,'0a0a10')
 if seed%4==0:path('M-24 -14 L-26 19 Q-2 29 27 19 L23 -16','080b12')
 path('M-24 -2 Q-29 -38 0 -39 Q21 -40 24 -19 Q17 -37 0 -37 Q-25 -36 -24 -2','dd6735',.67)
 if turn>0:
  push((1-turn)*15,-5,1,-8*turn);c.scale(turn,1)
  path('M-18 -11 L-3 -21 L17 -13 L19 6 L8 22 L-7 22 L-19 6 Z',grad(-19,0,19,0,'887561','d8c399','a68469'))
  poly([(0,-18),(0,21),(16,8),(17,-12)],'705347',.24)
  for k in (-1,1):
   ov(k*8,-2,2.1,3.3,'281b1b');ov(k*12,6,3.5,3,'a22d22',.8)
   ln(k*4,-7,k*12,-9,'371a18',.8,.95)
  path('M-5 12 Q1 15 6 11 Q0 18 -5 12','782023');pop()
 pop()

def girl(t,v):
 push(267,736+2*cos(t*1.9),1.1)
 path('M-139 320 L-118 74 Q-112 25 -38 19 L38 20 Q106 26 122 76 L149 320',grad(-110,0,119,0,'0d1c24','1b2c31','0a161c'))
 path('M-118 69 Q-109 29 -47 18 L-34 33 Q-97 37 -118 69 M117 68 Q103 25 31 17 L46 34 Q97 37 117 68','bb5631',.85)
 path('M-103 304 L-91 75 Q-30 14 56 62 Q98 83 87 210 L83 301','0a131e')
 path('M-97 166 Q-105 73 -54 57 Q24 29 77 78 M-95 202 Q-65 160 48 178','365057',.78,2)
 push(0,0,1,2*sin(t)-4)
 path('M-76 1 C-107 -174 93 -169 72 -16 Q63 14 45 36 L-50 28',grad(0,-120,0,32,'34212a','100f1b','070c11'))
 path('M-71 -11 Q-79 -68 -60 -89 Q-42 -120 4 -118 Q70 -113 73 -51 Q61 -111 5 -114 Q-82 -110 -71 -11','ffad5b',.85)
 for i in range(15):
  push((i-7)*9,-10,1,(i-7)*3.5+sin(t*2+i)*3)
  path('M-12 -26 Q-17 24 -24 36 Q-8 31 1 17 L-1 36 Q12 27 13 -20','0a0c14');pop()
 for j in range(2):
  ln(-67,-47+j*7,-42,-61+j*7,'f3bb5b',1,3.6)
  ln(-67,-48+j*7,-42,-62+j*7,'ffeaaa',.8,1)
 pop()
 fabric=grad(-70,0,85,0,mix('6a1017','17121c',v),mix('c92519','32131b',v),mix('8f1416','1b0f16',v))
 push(-33,39,1,8+4*cos(1.83*t))
 path('M0 0 C-48 75 8 122 -14 202 L35 210 Q57 175 34 81 Q22 32 45 3',fabric)
 for i in range(11):ln(-12+i*4.5,201+i*.8,-16+i*4.5+sin(t+i)*3,222+sin(i*4)*8,mix('c6361c','250f15',v),1,2)
 pop()
 path('M-81 14 Q-72 4 -23 14 Q60 21 74 7 Q91 16 85 37 Q91 58 56 67 Q-57 84 -87 49 Q-94 27 -81 14',fabric)
 path('M-78 14 Q4 31 71 10 M-86 47 Q-45 74 58 65','fa6032',.83-v*.71,2)
 path('M-85 26 Q-58 57 74 33 Q-42 68 -85 26','360f18',.67)
 pop()
def stream(t,amt,N=130):
 rng=random.Random(108);u=rng.uniform
 for i in range(N):
  X=u(-60,600);Y=u(530,1020);p=(u(0,1)+t*u(.18,.38))%1
  x=L(X,270,p)+sin(p*6+i)*41*sin(pi*p);y=L(Y,340,p)-sin(p*pi)*47
  r=u(1.4,5.6)*(1-.5*p)
  ember(x,y,r,amt*min(1,sin(p*pi)*4)*u(.43,1),p*337+i)
def hall(t,late=False):
 v=E(0,4.7,t) if late else 0
 T=t+15.5 if late else t
 cam(270+2*sin(t),499-102*v if late else 506-18*E(1,5,t),1.08+.11*v if late else 1.16-.12*E(0,5.5,t))
 stage(T,.96 if late else E(0,5,t)*.77)
 rect(-60,495,690,640,'080911')
 rng=random.Random(22)
 for j,(y,k) in enumerate([(494,.35),(526,.46),(569,.58),(616,.73),(683,.93),(765,1.17),(880,1.6),(1024,2.1)]):
  for i in range(-12,13):
   x=270+(i+.5*(j%2))*k*77
   if x<-78 or x>618:continue
   if j>=4 and abs(x-270)<(94 if j==4 else 168):continue
   turn=0
   if late and (j,i) in [(4,-2),(3,2),(5,2),(2,-1),(3,-4)]:
    start={(4,-2):.24,(3,2):1.41,(5,2):2.1,(2,-1):3.28,(3,-4):3.64}[j,i];turn=E(start,start+.69,t)
   doll(x,y+rng.uniform(-7,7),k,T,turn,i+j*6)
   if j<5 and (j*7+i)%3:
    votive(x+24*k,y-42*k+sin(T*2+i)*5,k,(1-v)*(.43+.56*E(0,3.4,t) if not late else .99),i+T)
  if j==5:girl(T,v)
 glow(270,340,306,'ff5115',.37 if late else .27)
 if late:
  for i in range(20):
   p=sat((t-i*.16)/1.85)
   ember(258+44*sin(i*18)*(1-p)+29*sin(i+p*9),779-429*p,2.3+i%4,sin(pi*p),p*313+i)
 stream(T,.84 if late else E(2,5.2,t)*.29)
 rain(T,118,.32);dust(T,76,.55)
 pop()
def hand(t):
 rect(-150,-80,880,1200,grad(0,-30,0,970,'060a12','43191d','1c0f19','07131a'))
 for i in range(45):
  x=270+344*sin(i*4+t*.18);y=416+270*sin(i*7.3+t*.3)
  glow(x,y,36+i%6*16,'ff4819',.13+.24*sin(i*27)**2)
 for x in (23,478):
  push(x,205+42*sin(x),2)
  glow(0,0,88,'ff2f14',.62);ov(0,0,31,42,'f44016',.46);glow(0,0,61,'ff6421',.84);ln(0,46,0,88,'b72216',.7,4);pop()
 dust(t,154)
 cam(270,509-70*E(2,5,t),1.07+.075*t/5)
 for i in range(15):
  f=(i*.618+t*.24)%1
  ember(270+225*sin(i+f*3),934-1034*f,1.5+i%4,.6*sin(pi*f),i+f*180)
 u=E(.15,2.7,t);v=E(2.24,5.55,t)
 push(186,675+102*(1-u),1,-3+8*(1-u)+6*v)
 # open palm, index through little finger
 flesh=grad(-70,11,204,-159,'331b28','a35646',mix('ffd596','90635a',v))
 for i in range(3):
  push(65,-44,1.08-.094*i,i*10+9-3*u)
  path('M-1 -44 L77 -61 Q96 -70 136 -117 Q149 -131 156 -115 Q158 -107 147 -95 L98 -33 Q82 -18 28 -4 Z',grad(20,-15,124,-108,'612c2e','bf7254',mix('ffc18b','8d5850',v)))
  path('M64 -57 Q95 -65 136 -117 Q147 -130 154 -119','ffc490',.9-.53*v,1.8)
  pop()
 path('M-137 100 Q-60 34 -56 -19 Q-58 -70 -33 -104 L-16 -151 Q-9 -176 -18 -207 Q-18 -218 -6 -216 Q16 -213 19 -173 L18 -112 Q21 -85 46 -93 L111 -123 L172 -168 Q196 -188 203 -170 Q206 -159 190 -147 L130 -88 L158 -69 Q152 -43 113 -18 Q80 6 34 14 L-10 112',flesh)
 path('M-57 -24 Q-57 -79 -33 -104 L-16 -151 Q-9 -176 -18 -207 Q-18 -218 -6 -216 Q16 -213 19 -173 L18 -112 Q21 -85 46 -93 L111 -123 L172 -168 Q196 -188 203 -170','ffe9b8',.98-.7*v,2.1)
 path('M-41 0 Q-56 -48 -17 -85 Q4 -83 11 -51 Q-23 -70 -41 0 M7 -18 Q55 -28 107 -84 Q71 -23 7 -18','602838',.41)
 path('M-9 -102 Q28 -60 20 -28 M39 -81 Q76 -75 113 -99 M113 -115 L126 -107 M155 -139 L161 -134 M-5 -154 L7 -155','611f29',.52,1.65)
 path('M-152 80 L-57 27 L48 86 L-95 540 L-380 511',grad(-150,80,0,159,'233d45','111f2a','090f1a'))
 path('M-147 51 Q-46 31 41 87 L24 137 Q-32 82 -163 111 Z',grad(-126,51,21,120,'101c21','375055','13202b'))
 path('M-147 52 Q-38 32 41 87','d89962',.83,2)
 path('M-86 41 Q-54 10 19 69','8e141c',1,6)
 ov(-51,32,8,9,'a81c15');ov(-52,29,4,3,'fa6337')
 x=53+65*v+11*sin(5*v+t);y=-126-381*v+4*sin(t*3)
 glow(46,-122,171,'ff9824',.68*(1-v));glow(x,y,114,'ff5824',.86)
 ember(x,y,13-6*v,1,t*62);star(x,y,4,.97)
 for i in range(6):
  p=sat((t-1.53-i*.45)/2.3)
  ember(39+p*(83+44*sin(i))+13*cos(p*7+i),-89-p*390,2+i%3,sin(pi*p),p*210)
 pop();pop()
def reverse(t):
 v=E(.2,7.6,t);u=E(.3,6,t)
 cam(270,584-111*v,1.52-.5*v)
 rect(-200,-200,940,1480,grad(0,-70,0,947,'030911','122028','341619','0a1016','080911'))
 for i in range(14):
  x=i*53-78;y=406-96*(abs(270-x)/320)**2+14*sin(i*8)
  rect(x,y,56,228,'0c1017')
  poly([(x-12,y),(x+25,y-34),(x+65,y)],'080e14')
  for j in range(3):rect(x+j*15,y+18,9,24,'d04516',.68*(1-v))
 rng=random.Random(156);r=rng.random
 for j in range(12):
  k=.15+j**1.5*.012;y=462+j**1.6*4.58
  for i in range(int(646/(k*83))+1):
   x=-52+(i+j%2*.5)*83*k;Y=y-36*((x-270)/270)**2+5*r()
   if j>6:doll(x,Y,k,t,1,i+j)
   else:
    ov(x,Y,22*k,28*k,'070a11');ov(x,Y+3,15*k,18*k,'bea37e',.65-v*.43)
   votive(x+21*k,Y+19*k,k,(.74+.26*r())*(1-u),i+t)
 rect(-60,381,665,460,grad(0,381,0,798,('0a0c13',.1),('070b13',.74*v)))
 for i in range(520):
  X=660*r()-60;Y=449+r()*332;phase=r();p=(phase+t*(.088+r()*.16))%1
  x=L(X,270,p)+sin(i+p*6)*sin(p*pi)*58;y=L(Y,276,p)
  a=E(0,.12,p)*E(1,.89,p)*E(0,.36,t+phase)*E(7.6,4.1,t-p*2.0)
  ember(x,y,1.1+2.2*r(),a*(.42+.58*r()),180*p+i)
 rad=16+113*v
 glow(270,276,rad*2.9,'fc3110',.86)
 for i in range(5):
  ov(270,276,rad+3+i*4,rad+3+i*4,'ff702c',.44,1 if i%2 else .4)
 ov(270,276,rad,rad,grad(250,276-rad,295,276+rad,'ffc363','ff8023','ed3110'))
 glow(270,261,rad*1.39,'ffd981',.85)
 for i in range(197):
  a=i*17.31+t*.24;d=rad*sqrt(r());ember(270+cos(a)*d,276+sin(a)*d,1+r()*3,.62,t*53+i)
 rect(-100,754,810,440,grad(0,754,0,987,'5a231c','190e15','070911'))
 for i in range(-13,14):ln(270+i*28,754,270+i*54,1050,'0b0b10',.87,2)
 for y in (759,768,798,844,928):ln(-80,y,660,y,'ad3a1d',.46,2)
 glow(270,771,196,'fa4c16',.56)
 player(t,1.65-.26*v,270,814,True)
 poly([(247,808),(301,808),(439,1095),(20,1095)],'080910',.9)
 rain(t,217,.27);dust(t,114,.65)
 pop()
def coda(t):
 rect(-60,-130,750,1390,grad(0,0,0,960,'080c13','203037','060b11'))
 cam(270,502+31*t,1.29+.17*t)
 for j in range(5):
  k=.57+j*.2
  for i in range(-3,4):
   x=268+212*k*i;y=30+93*j+j*j*8
   if x<-119 or x>674:continue
   push(x,y,k)
   for d in (-1,1):
    rect(d*86-6,-53,12,247,'0a0b11',1,4)
    ln(d*86-5,-51,d*86-5,135,'84675a',.52,1.3)
   rect(-94,-51,188,29,'251a1c',1,3)
   rect(-92,-52,183,3,'765243',.95)
   for u in (-45,0,45):rect(u-12,-25,24,93,'181519')
   poly([(-88,57),(88,57),(103,115),(-103,115)],grad(0,57,0,115,'22191b','513632'))
   rect(-103,114,206,13,'130f14');ln(-102,114,102,114,'a87256',.84,1.5)
   for f in range(5):ln(-86+f*40,57,-90+f*44,113,'160f12',.77,.9)
   if j==4 and i==0:
    for b in [0,1]:
     ln(-22+b*5,91+b*4,8+b*5,79+b*4,'ffc66c',.91,2.3)
    star(10,80,2.7,exp(-((t-2.42)/.35)**2))
   pop()
 rect(-95,-115,760,900,grad(0,81,0,667,('040a10',.82),('030912',0)))
 glow(273,651,180,'d45224',.29*E(4,1,t));rain(t,430,.54)
 pop()

def votive(x,y,k,a,t):
 if k<.36:fire(x,y,4.3*k,a);return
 push(x,y,k,5*sin(t))
 ln(0,10,0,37,'775235',.8,2)
 ov(0,0,8.3,11.7,'5b1513',.75)
 ov(0,0,7,10,'ff390d',a*.95)
 for d in [-1,1]:ln(-5,d*10,5,d*10,'f5893b',a,1.5)
 fire(0,0,3.55,a);pop()

# Second cut. Shared units for close-up and final row.
def foldgrain(n=570):
    u=random.Random(106).uniform
    for _ in range(n):
        x=u(-99,100);y=u(-110,122);d=u(.5,5);a=u(-1.5,1.5)
        ln(x,y,x+d*cos(a),y+d*sin(a),'71442c' if d>2 else 'fdf2cc',u(.09,.31),u(.16,.58))
def oldpaper():
    path('M-105 -140 L-105 140 L114 140 L114 -140 Z',grad(-90,10,98,0,'897059','d0b891','d9c69f','c6b18f','997d65'))
    poly([(-93,27),(-27,6),(0,106),(-47,107)],'835440',.13)
    poly([(0,-88),(-24,8),(0,106)],'fff6d4',.23)
    poly([(0,-116),(0,117),(92,49),(80,-62)],'694e3f',.22)
    poly([(0,104),(16,26),(81,23)],'f0dbad',.25)
    poly([(0,107),(92,22),(83,86)],'452f29',.2)
    ln(-.74,-97,-.74,110,'fff3cc',.7,.9)
    ln(0,-97,0,110,'5b362a',.35,1.1)
    for x,y,X,Y in [(-95,29,1,101),(1,101,86,29),(-86,-49,-60,-11),(-64,-13,-84,24),(73,-53,48,-44),(50,-44,27,-80),(7,65,77,14),(-89,9,-18,3),(-18,3,-32,47),(37,66,64,71)]:
        ln(x,y,X,Y,'704f34',.35,.6);ln(x,y-.8,X,Y-.8,'f6e5b6',.57,.61)
    foldgrain()
def boundary(p):
    # A crease from lower left to upper right, stopped briefly over the bridge of the nose
    x=float(np.interp(p,[0,.055,.17,.35,.418,.59,.685,.87,1],[-242,-137,-81,-34,-8,6,41,104,235]))
    pts=[]
    rng=random.Random(36)
    for i in range(81):
        y=-157+i*4;xx=x+.82*y+7*sin(y*.089+p*6)+4*cos(y*.19+p*7)+rng.uniform(-1.92,1.92)
        pts.append((xx,y))
    return pts
def contour(v):
    # Each arc straightens into the corresponding paper facet.
    p=s.Path()
    A=[(0,-114),(-80,-74),(-82,28),(-33,88),(33,88),(82,28),(80,-74)]
    B=[(0,-115),(-74,-72),(-80,27),(-30,90),(30,90),(80,27),(74,-72)]
    C=[(-53,-116),(-91,-30),(-74,63),(0,107),(74,63),(91,-30),(53,-116)]
    arr=[(L(x,X,v),L(y,Y,v)) for (x,y),(X,Y) in zip(A,B)]
    p.moveTo(*arr[0])
    for i,(x,y) in enumerate(C):
        ax,ay=arr[i];bx,by=arr[(i+1)%len(A)]
        p.quadTo(L(x,(ax+bx)/2,v),L(y,(ay+by)/2,v),bx,by)
    p.close();return p
def frontEye(side,blink,dx,dy,gleam,small=False):
    push(37*side,0,1.03 if small else 1)
    c.scale(side,1)
    path('M-22 -23 Q0 -39 23 -25 Q3 -34 -20 -20','401c1b',.94)
    if blink>.05:
        push();c.scale(1,blink)
        eye='M-23 2 Q-10 -20 10 -12 Q19 -10 23 -4 Q13 12 -3 10 Q-15 9 -23 2'
        path(eye,grad(0,-12,0,9,'985842','ffeac3','ffe0af'))
        c.save();c.clipPath(shape(eye),doAntiAlias=True)
        xx=dx*side-3
        ov(xx,dy-2,12,14,'2a1420');ov(xx,dy,9.7,11,grad(0,-5,0,10,'46231d','98542b','ffc557'))
        ov(xx,dy-3,6.2,9.8,'170e18')
        glow(xx,dy,14,'ffb333',.35*gleam)
        ov(xx+4*side,dy-6,2.8,3.2,'ffffed',gleam)
        ov(xx-3*side,dy+4,1.24,1.34,'ffebb0',gleam)
        if small:star(xx+2*side,dy-4,1.85,gleam)
        pop();pop()
    p=s.Path().moveTo(-23,2).quadTo(-4,L(10,-23,blink),21,L(1,-5,blink)).lineTo(26,L(-2,-11,blink)).quadTo(22,L(9,-2,blink),14,L(5,-6,blink)).quadTo(-3,L(13,-17,blink),-23,2)
    c.drawPath(p,paint('22121c'))
    if blink>.6:
        path('M-14 10 Q-5 15 7 11 M16 -9 L22 -14','702c27',.67,.82)
    pop()
def natural_face(t,b,dx,dy,child=False,warmth=1):
    rect(-110,-132,220,260,grad(-70,-91,38,86,'794444','bd7456','e9af84','c57a5b'))
    glow(0,5,128,'ffdda1',warmth*.28)
    for j in (-1,1):
        glow(j*58,25,35,'cf4538',.49)
        for i in range(4):ov(j*(43+i*5),21+sin(i*4)*3,.72,.7,'ac553c',.61)
        frontEye(j,b,dx,dy,1,child)
    path('M-3 22 L-4 27 L3 29','b15e50',.8,.91)
    ln(0,21,1,24,'fff1c3',.86,1.25)
    if child:
        ov(0,51,5.4,5.5,'8e3a34');ov(0,54,3.5,1.3,'c86f55')
    else:
        d=E(.55,2,t)
        q=s.Path().moveTo(-16,50).quadTo(0,57-d*9,16,50).quadTo(0,63-d*13,-16,50)
        c.drawPath(q,paint('8a352f'));ln(-3,56,4,56,'ffe4b0',.67,1)
def printed(t,fine=True):
    if fine:oldpaper()
    else:
        rect(-110,-122,220,235,grad(-84,0,84,0,'94725a','e1c999','afa07c'))
        poly([(0,-111),(0,106),(83,42),(79,-75)],'795443',.32)
        ln(-.9,-79,0,97,'fae6b8',.62,1.2)
        ln(1,94,81,23,'8b694e',.42,1)
    smile=E(5.52,6.51,t)
    for j in [-1,1]:
        push();c.scale(j,1)
        path('M16 -25 L54 -34 L56 -29 L18 -22 Z','2f1b19')
        ov(36,-3,8.9,13.7,'1a1518')
        ov(54,30,16.4,14.9,'a72a21',.94)
        if fine:
            for i in range(9):
                ov(54+.77*sin(i*8),30+1.08*cos(i*3),16+i*.18,14+.15*i,'812016',.24,.43)
            path('M30 -11 L30 5 M41 -9 L42 5','372226',.88,.62)
        pop()
    p=s.Path().moveTo(-23,51-6*smile).quadTo(1,51+8*smile,23,51-6*smile).quadTo(1,60+13*smile,-23,51-6*smile)
    c.drawPath(p,paint('80211e'))
    if fine:
        ln(-22,51-6*smile,-24,50-6*smile,'82201f',1,.89)
        ln(22,51-6*smile,24,50-6*smile,'82201f',1,.89)
def fronthair(t,v,pins=True,detail=True):
    hair=grad(-2,-141,-3,58,mix('37303a','191722',v),'0a1019','0c0b12')
    path('M-105 4 Q-133 -152 0 -151 Q109 -153 108 -21 L101 54 L81 71 L79 -19 Q50 -23 9 -71 Q9 -47 43 -30 Q-13 -40 -24 -62 Q-39 -36 -71 -24 L-80 18 L-79 66 L-100 43 Z',hair)
    path('M-105 19 Q-120 -137 -6 -149 Q-115 -128 -105 19 M1 -150 Q100 -145 107 -48 Q95 -134 1 -150','ffbc73',.82)
    path('M-97 -68 Q-78 -148 0 -138 Q-63 -132 -97 -68 M0 -125 Q49 -138 91 -71 Q42 -115 0 -125','997577',.28)
    if detail:
        for j in [-1,1]:
            push();c.scale(j,1)
            for i in range(6):
                push(0,-91,.85+i*.023,i*4-6)
                path('M-4 -42 Q96 -45 95 68','d5a576',.15,1)
                pop()
            path('M62 -63 Q111 -12 80 79 M103 -45 Q121 0 106 42','21141c',1,1.4)
            pop()
        path('M-30 -85 Q-32 -41 -83 -22 M4 -90 Q10 -44 62 -26','24151b',1,1.4)
    if pins:
        for i in range(2):
            y=-76+i*12
            ln(59,y,101,y+17,'351b1b',1,8)
            ln(59,y,101,y+17,'ecab42',1,5.6)
            ln(59,y-1,100,y+15,'fff6ab',1,2.5)
        if detail:star(96,-61,2.9,.09+.9*exp(-((t-6.9)/.21)**2))
def head(t,hero=True,detail=True):
    v=E(.74,6.1,t)
    blink=1-max(exp(-((t-q)/.109)**2) for q in [.68,2.21,3.94])
    dx=-5*E(1,1.18,t)+9*E(2.21,2.4,t)-4*E(4.42,4.81,t)
    dy=-3+5.6*E(1,1.44,t)-2*E(3.8,4.36,t)
    path('M-92 75 C-121 16 -136 -154 0 -149 Q129 -140 103 35 L91 87 L56 77 L-62 85 Z','0b0c14')
    for side in [-1,1]:
        push();c.scale(side,1)
        ov(82,14,10,17,mix('d88a69','98785f',v))
        for i in range(5):
            push(91-i*8,29,1,(1-v)*sin(t*2+i)*6)
            path('M-6 -34 Q-4 32 22 57 L2 52 L15 66 Q-19 60 -22 -28','0a0d16')
            pop()
        pop()
    outline=contour(E(1,5.45,t))
    c.save();c.clipPath(outline,doAntiAlias=True)
    if t<6.28:natural_face(t,blink,dx,dy)
    if t>.78:
        # the fibrous edge spreads beneath the hairline
        pts=boundary(v)
        c.save();c.clipPath(s.Path.Polygon([(-340,-170)]+pts+[(-340,174)],True),doAntiAlias=True)
        printed(t,detail)
        pop()
        if .01<v<.99:
            poly(pts,'864b2b',.68,1.8);poly([(x-1.2,y) for x,y in pts],'fff2bf',.86,1.7)
    pop()
    c.drawPath(outline,paint('311822',.77,1.42))
    fronthair(t,v,hero,detail)
def wrap(t,v):
    # short bob and a red scarf link the face to the earlier silhouette
    path('M-179 388 L-169 166 Q-166 113 -54 87 L55 86 Q155 106 164 168 L191 388',grad(-167,211,164,195,'0a1622','20353b','081725'))
    for j in (-1,1):
        push();c.scale(j,1)
        path('M91 118 Q126 142 123 369 L97 362 Q100 182 61 134 Z','09141e')
        path('M96 122 Q129 164 119 280 M141 132 Q155 139 161 177','906855',.65,1.8)
        pop()
    path('M-39 40 L36 40 L39 120 L-36 123',grad(0,60,0,115,'331520',mix('b77152','aa8e6a',v)))
    fabric=grad(-99,78,103,134,'390f19',mix('b92319','68171d',v),mix('8e1d15','42101a',v))
    path('M14 137 Q64 144 37 296 L104 301 Q111 206 65 127',fabric)
    for i in range(11):ln(39+i*6,294+i*.52,36+i*6,310+cos(i)*5,'9c3824',.8,2)
    path('M-101 90 Q-96 68 -69 75 Q4 93 85 73 Q107 75 100 104 Q120 142 65 149 Q-31 175 -94 138 Q-113 131 -101 90',fabric)
    path('M-99 90 Q-53 129 90 108 Q-43 152 -99 90 M-94 129 Q-16 175 91 134 Q-1 184 -94 129','310e1a',.69)
    path('M-98 84 Q-82 65 -39 84 M91 75 Q104 79 100 101 M99 115 Q105 131 82 144','fa7040',.72,1.6)
    for i in range(23):ln(-86+i*8,95+10*cos(i*.29),-82+i*8,105+11*cos(i*.29),'f9774c',.16,1)
def transformation(t):
    v=E(.53,6.26,t)
    rect(-120,-200,810,1400,grad(0,0,0,860,'090e17','482022','100b13'))
    for j in [-1,1]:
        lamp(270+j*220,115,1.26,t,.53)
        glow(270+j*242,167,212,'f7491c',.36)
    for j in range(3):
        for i in range(-4,5):
            doll(270+i*(90+j*43)+40*(j%2),350+112*j,1.4+.53*j,1.4,1,i+j)
    rect(0,0,541,962,grad(0,0,0,670,('100a16',.25),('080812',.72)))
    dust(t,94,.58)
    breathe=sin(t*2.6)*(1-v)
    z=1.72+.51*E(.1,4.91,t)-.37*E(6.55,8.5,t)
    push(270,451+4*breathe,z)
    wrap(t,v)
    push(0,-8+6*E(.84,2.6,t),1,-2+3*E(1,2,t)-7*E(5.82,6.3,t))
    head(t)
    # each small gleam goes out just as the paper reaches the eye
    for j,start in [(-1,2.65),(1,3.9)]:
        p=sat((t-start)/1.85)
        x=j*(35+26*p)+8*sin(p*8)
        ember(x,-4-243*p,2.9-.6*p,sin(pi*p)**.55,290*p)
        glow(x,-4-243*p,38,'ff8b24',sin(pi*p)*.61)
    pop();pop()
    glow(244,400,377,'ff6929',.17*(1-v))
    for i in range(22):
        p=(t*.22+i*.3768)%1
        ember(270+(1-2*(i%2))*(182+57*sin(i*.843+p*4)),930-p*978,1.8+i%4,.54*sin(pi*p)*(1-v),i*47+p*251)
def paperPalm(t):
    # Registered to the original palm, beneath a red thread
    if t<3.13:return
    u=E(.15,2.7,t);v=E(2.24,5.55,t)
    cam(270,509-70*E(2,5,t),1.07+.075*t/5)
    push(186,675+102*(1-u),1,-3+8*(1-u)+6*v)
    p=E(3.13,5.68,t)
    cut=[(L(302,40,p)-y*.47+3*sin(y*.15+2*t)+1.8*sin(y*.61),y) for y in range(-210,140,3)]
    c.save();c.clipPath(s.Path.Polygon(cut+[(365,150),(365,-220)],True),doAntiAlias=True)
    for i in range(3):
        push(65,-44,1.08-.094*i,i*10+9-3*u)
        path('M-1 -44 L77 -61 Q96 -70 136 -117 Q149 -131 156 -115 Q158 -107 147 -95 L98 -33 Q82 -18 28 -4 Z',grad(20,-15,124,-108,'715444','b7a582','efd7ad'))
        path('M71 -48 L106 -68 L114 -94 M110 -85 L124 -74','745336',.75,.93)
        path('M64 -57 Q95 -65 136 -117 Q147 -130 154 -119','fff5d3',.72,1.9)
        pop()
    c.clipPath(shape('M-137 100 Q-60 34 -56 -19 Q-58 -70 -33 -104 L-16 -151 Q-9 -176 -18 -207 Q-18 -218 -6 -216 Q16 -213 19 -173 L18 -112 Q21 -85 46 -93 L111 -123 L172 -168 Q196 -188 203 -170 Q206 -159 190 -147 L130 -88 L158 -69 Q152 -43 113 -18 Q80 6 34 14 L-10 112'),doAntiAlias=True)
    rect(-100,-240,400,380,grad(50,-10,146,-163,'ac9477','d1bc91','f5deb2'))
    poly([(60,-51),(125,-79),(213,-180),(163,-109),(143,-28)],'684732',.25)
    path('M45 -59 L89 -65 L103 -96 L151 -113 L156 -153 M25 -8 L97 -43 L149 -24 M131 -151 L146 -104','64462a',.63,1.1)
    poly(cut,'fff3cf',1,3);pop();pop();pop()



def knot(x,y,k,t):
    push(x,y,k,5*sin(t*3))
    path('M-8 -12 Q-61 -31 -43 4 Q-43 22 -7 7 L-24 55 L-10 50 L-2 61 L2 14 L17 55 L23 43 L32 50 L12 4 Q52 24 43 -1 Q45 -33 4 -10 Z',grad(-46,-14,21,44,'831a1e','cd3116','83111c'))
    path('M-38 -12 Q-21 -13 -10 -2 L-36 3 M8 -1 Q21 -10 35 -11 L23 -2','ff7946',.72)
    ov(0,-3,10,12,'ad1713');ln(-6,-13,1,-14,'ffa951',.94,2)
    pop()
def newhead(t,glint,close=False):
    # twin knots and a rain cape make the second visitor legible in silhouette
    for j in (-1,1):
        push();c.scale(j,1)
        ov(85,-78,36,41,'15101b')
        ov(89,-86,31,30,grad(63,-53,106,-120,'0a1018','2c2430'))
        path('M99 -45 Q144 -90 100 -113 Q135 -86 99 -45 M90 -117 Q58 -117 60 -86 Q56 -118 90 -117','91a59d',.74)
        knot(94,-53,.78,t+j)
        pop()
    ov(0,-25,102,115,'0a1018')
    for j in (-1,1):ov(j*80,20,11,18,'ba6b54')
    c.save();c.clipPath(shape('M-85 -30 Q-90 -114 0 -112 Q92 -109 86 -27 Q90 90 0 96 Q-88 89 -85 -30'),doAntiAlias=True)
    blink=1-exp(-((t-(.57 if close else 3.54))/.101)**2)
    dy=2-7*glint
    natural_face(t,blink,-1.5+1.6*sin(t*1.7),dy,True,glint)
    glow(-12,-4,134,'ffb641',.12*glint)
    pop()
    path('M-99 51 C-115 -40 -104 -151 1 -149 Q125 -153 92 61 L75 -5 L71 -32 L47 -23 L38 -52 L39 -21 L12 -23 L0 -49 L0 -21 L-18 -22 L-24 -40 L-28 -22 L-61 -26 L-61 -35 L-75 -16 L-79 43 L-84 27 L-89 61 Z',grad(0,-146,2,-18,'32303a','161626','080c17'))
    path('M-94 -60 Q-85 -142 -2 -148 Q77 -147 96 -77 Q58 -143 -3 -141 Q-77 -133 -94 -60','819691',.7)
    path('M-73 -66 Q-9 -98 77 -56 Q21 -109 -62 -81','81747b',.23)
    for j in (-1,1):
        push();c.scale(j,1)
        for i in range(6):
            push(4*i,0,1,i*4)
            path('M8 -137 Q55 -115 55 -57','a3806e',.19,.9);pop()
        path('M62 -47 Q101 0 83 72 M93 -24 Q103 56 98 63','161622',1,1)
        pop()
    for x,y in [(-67,-71),(-57,-54),(14,-88),(58,-57),(80,-40)]:
        ov(x,y,1.6,2.8,'637882',.8)
        ov(x+.3,y+.8,.8,.9,'f9f0c8')
    if close and glint>.05 and blink>.68:
        for j in (-1,1):
            x=j*34-1.55+1.6*sin(t*1.7)
            glow(x,dy-4,17,'ffd245',.53*glint)
            star(x+1,dy-3,2.6,glint)
def raincape(t,k,arm=0):
    for j in [-1,1]:
        push();c.scale(j,1)
        push(50,112,1,-(15+7*j*k+60*arm))
        path('M-31 19 L-24 153 Q3 176 40 150 L26 9',grad(-13,22,40,18,'854327','c7852b','eca938'))
        path('M-20 158 Q-18 188 1 184 L13 177 Q24 183 23 154 Z','da9365')
        path('M-26 127 Q-5 146 39 122 L40 151 Q12 168 -25 153','8c502a')
        pop();pop()
    path('M-48 51 Q-83 74 -101 190 L-125 306 Q-5 338 121 306 L90 154 Q87 74 48 53',grad(-119,135,125,177,'8c4d1f','ce7e25','fac94e','b26820'))
    path('M-112 288 Q13 323 110 290 M0 127 L4 318','6e3b22',.72,2.5)
    path('M-104 277 L-68 209 L-74 281 M89 280 L58 204 L104 280','9a4a24',.54)
    for y in (168,213,258):
        ln(-13,y,18,y,'804420',.91,4.2)
        ov(9,y,6,6,'5b381f');ov(7,y-2,2,2,'fac45a')
    path('M-85 45 Q-138 66 -120 125 L-92 156 Q-17 145 0 114 Q41 154 105 149 Q144 64 76 45',grad(0,53,0,155,'a75b1c','f2b438','fbd962','c17c1e'))
    path('M-119 91 Q-73 147 0 115 Q63 134 115 88 Q89 144 7 129 L0 121 L-12 134 Q-103 150 -119 91','945220',.74)
    path('M-110 118 Q-89 158 -42 141 M8 126 Q53 162 102 146','ffe596',.84,2)
def visitor(t,feet,k):
    p=E(1.55,5.22,t)
    steps=3.0*p;stride=sin(pi*steps);lift=sin(pi*steps)**2
    push(270-4*stride,feet,k)
    for j in [-1,1]:
        phase=steps if j==-1 else steps-1
        travel=0
        for n in range(3):
            if (n%2==0)==(j==-1):
                travel=L(travel,min(n+1.45,3),E(n,n+1,steps))
        travel=L(travel,3,E(2.7,3,steps))
        dt=(travel-steps)*52.33/k
        ov(j*32,dt+9,34,5,'05070f',.77-.51*max(j*stride,0))
        push(j*32,-6+dt-18*max(j*stride,0))
        rect(-17,-191,35,188,'172632',1,9)
        path('M-23 -52 L21 -52 L21 -9 L30 2 Q34 16 20 16 L-17 16 Q-27 13 -23 -52','351e1e')
        rect(-23,-50,45,8,'b95524',1,2)
        ln(-20,13,25,13,'dc934b',.8,3)
        pop()
    push(0,-406-8*lift,1,1.55*stride)
    raincape(t,stride,E(.26,1.53,t)*E(3.44,1.55,t))
    push(1,7-13*E(3.2,5.38,t),1,-4+6*E(2.25,4.47,t))
    newhead(t,E(3.06,5.06,t))
    pop();pop();pop()
def doorway(t):
    # Tall leaves swung toward the viewer with a foreshortened inner edge
    for j in (-1,1):
        u=E(.22+(j+1)*.22,2.71+(j+1)*.23,t)
        push(270,0);c.scale(j,1)
        x=198*u; w=222-x; dy=56*sin(u*1.83)
        for left,right in [(x-7,x+4),(x,226)]:
            poly([(left,89-dy),(right,89),(right,726),(left,726+dy)],grad(left,140,right,163,'671e18' if left==x else '150e11','4a1919','250e12'))
        for i in range(6):
            r=i/6
            ln(x+r*w,91-dy*(1-r),x+r*w,726+dy*(1-r),'361419',.95,1.9)
        for i in range(3):
            h=182+i*228
            poly([(x,h+dy*(i-1)*.79),(222,h),(222,h+12),(x,h+12+dy*(i-1)*.79)],'321016')
        for R in range(4):
            for J in range(3):
                r=.17+.33*J;y=267+R*86+dy*(1-r)*(R-1.5)*.284
                ov(x+r*w,y,6*w/222,6,'7c4527');ov(x+r*w-1,y-1.8,3.8*w/222,2.5,'c08543')
        push(x+w*.21,425);c.scale(w/222,1)
        ov(0,0,32,34,'301419');ov(0,-3,27,27,'855330');ov(0,1,21,21,'4a261d')
        ov(0,-5,12,10,'ac6630')
        ov(0,23+2*sin(t*13)*sin(pi*u),23,27,'2d1614',1,8)
        ov(0,21+2*sin(t*13)*sin(pi*u),22,27,'af7242',1,4)
        pop()
        ln(x,89-dy,x,726+dy,'ffbe68',.33+.32*u,2.4)
        rect(208,89,85,650,grad(208,0,279,0,'261011','64241c','1a1116'))
        for h in [112,144,676,701]:rect(200,h,92,9,'2a1012');rect(200,h,92,2,'925a30')
        pop()
    rect(-90,-192,730,319,grad(0,-30,0,127,'110e16','260f13'))
    for i in range(19):
        x=i*31-13
        poly([(x,81),(x+14,64),(x+27,81),(x+14,98),(x,81)],'885337',.8,1.8)
    rect(-40,119,690,13,'5a271d');rect(-40,120,690,2,'bd7034')
    for j in [-1,1]:
        lamp(270+j*215,168,1.33,t,.82)
def gate(t):
    progress=E(1.55,5.22,t)
    cam(270,470+12*progress,1.005+.095*progress)
    rect(-110,-75,810,1300,grad(0,80,0,830,'111c28','2c5158','91aaa0','2f4a49'))
    glow(270,336,320,'afd8ce',.82)
    for i in range(6):
        x=i*110-70;y=374+80*sin(i*3.83)
        rect(x,y,123,312,'25373b')
        poly([(x-31,y),(x+41,y-72),(x+82,y-72),(x+151,y)],'14252e')
        for j in range(4):rect(x+11+23*j,y+28,12,56,'ac6235',.63)
    for j in (-1,1):
        lamp(270+j*136,301,.52,t,.72)
        for i in range(5):
            x=270+j*(153+i*11)
            ln(x,239+14*i,x-34*j,546,'1c3234',.9,3)
            poly([(x,277+i*10),(x-j*52,261+i*10),(x-22*j,283+i*10)],'1d3036')
    rect(-65,592,700,533,grad(0,613,0,958,'394e50','1c2a30','0a0d14'))
    for i in range(-6,7):ln(270+i*43,592,270+i*190,1054,'0c101a',.72,1.75)
    for y in (604,628,663,711,781,871,993):
        ln(-82,y,645,y,'0a1420',.9,2.5);ln(-82,y+3,645,y+3,'909090',.29,.78)
    for i in range(96):
        y=622+3.8*i;x=270+sin(i*29)*272
        ln(x-6,y,x+6+sin(i*11)*17,y,'df6b30' if abs(x-270)>151 else '88a6aa',.34+.2*sin(t*5+i*19),1.4)
    rain(t,683,.87)
    for i in range(60):
        x=288+245*sin(i*9);y=615+223*(.5+.5*sin(i*31))
        p=(t*1.8+.618*i)%1
        ov(x,y,18*p,4.2*p,'c4e0dc',.64*(1-p),.78)
    feet=637+157*progress;z=.56+.298*progress
    poly([(230,feet),(310,feet),(448,1120),(86,1120)],'0a0d15',.54)
    ov(270,feet+5,90*z,12*z,'0a0b13',.71)
    if t<2.68:visitor(t,feet,z)
    doorway(t)
    if t>=2.68:visitor(t,feet,z)
    glow(259,545,262,'ff8233',.22*E(3.1,5.3,t))
    dust(t,92,.48);pop()
def childclose(t):
    rect(-80,-180,712,1360,grad(40,80,398,691,'081220','396164','163136'))
    rain(t,450,.67)
    for j in [-1,1]:lamp(270+j*225,110,1.71,t,.6)
    g=E(.51,1.84,t)
    push(270,438+13*cos(t*1.82),1.87+.54*E(0,2.66,t))
    raincape(t,0)
    push(0,-5,1,-4+5*g)
    newhead(t,g,True);pop();pop()
    dust(t,56,.77)
    glow(275,371,350,'f9aa39',.18*g)


def buns(t):
    # silhouette of the new visitor in the foreground
    push(469,868+.85*sin(2.3*t),.915,-5+3*E(0,1.4,t))
    path('M-171 245 Q-167 67 -72 44 L72 49 Q167 69 171 244',grad(-173,64,103,55,'a56a25','753f20','372029'))
    path('M-83 27 Q-173 39 -134 137 Q-24 190 130 145 Q163 69 90 21',grad(-120,30,16,160,'f3b33e','9d5420','5a3021'))
    path('M-128 122 Q15 77 109 110 Q16 28 -128 122','5f3219')
    path('M-134 60 Q-143 79 -132 121 M-127 142 Q-96 161 -35 164','ffd168',.91,2.6)
    for j in [-1,1]:
        push();c.scale(j,1)
        ov(83,-75,39,44,'090b15')
        path('M66 -112 Q102 -138 121 -93 Q96 -129 66 -109','f9b376')
        knot(103,-57,.85,t*.7+j)
        pop()
    ov(0,-14,99,130,grad(0,-150,0,45,'352330','10101a','080d12'))
    path('M-97 -44 Q-80 -146 2 -145 Q76 -145 94 -74 Q70 -141 0 -140 Q-77 -138 -97 -44','f7b069',.84)
    path('M-87 32 Q-88 110 -111 130 Q-85 123 -72 95 Q-68 116 -83 120 Q-44 121 -35 93 L36 109 Q56 128 92 132 L81 97 Q99 123 116 119 Q97 110 93 30','090c14')
    for i in (-1,1):
        push();c.scale(i,1)
        path('M21 -121 Q73 -74 65 35 Q57 -52 21 -121 M49 -116 Q89 -100 90 -33 Q80 -98 49 -116','d97956',.13)
        pop()
    pop()
def turner(x,y,k,i,theta,t,hero=False):
    # The neck turns under a stationary collar. The visible edge of the face crosses the hair.
    push(x,y,k)
    if hero:wrap(7.5,1)
    else:
        path('M-191 331 L-168 159 Q-155 103 -55 87 L-40 32 L52 32 L65 88 Q158 107 169 154 L186 329',grad(-131,100,152,220,'251921','0b111b','0c1117'))
        path('M-176 225 L-163 150 Q-150 99 -51 90 L-32 109 Q-159 106 -176 225 M42 88 Q149 93 164 146 Q150 109 56 105','b45934',.5)
        path('M-76 84 L0 103 L75 82 L72 105 L2 122 L-74 104','65302b')
        path('M-73 85 L0 105 L69 85','d78748',.43,2.3)
    bend=E(2.86,3.19,t)
    a=theta*pi
    side=1 if hero or i%2 else -1
    push(0,0,1,-6*bend+(0 if hero else 2.3*sin(17*i))+.6*sin(i+1.1*t)*(1-theta))
    if i%3==1 and not hero:
        ov(5,-134,52,37,'0f0b11')
        path('M-39 -141 Q-16 -192 40 -158 Q-8 -183 -39 -141','ffc06e',.78)
    if i%4==0 or hero:
        path('M-103 -41 L-124 89 Q-28 112 114 94 L99 -38','090d16')
    ov(0,-25,105,126,grad(-4,-154,0,97,'281b26','0c101a','090e15'))
    path('M-104 -25 Q-96 -162 20 -150 Q98 -136 103 -62 Q85 -135 21 -145 Q-83 -160 -104 -25','feb071',.89)
    if hero:
        for j in range(8):
            push((j-3.5)*22,46,1,(j-3.5)*4)
            path('M-12 -25 Q-32 36 -37 60 L-10 34 L-12 56 Q33 31 20 -33','0a0d16');pop()
    turn=E(.28,.971,theta)
    if turn>.001:
        offset=side*(1-turn)*89
        push(offset,2)
        # Show the lit near fold first. The far side is hidden behind the bridge.
        c.scale(.11+.89*turn,1)
        if turn<.51:
            push();c.scale(side,1)
            path('M-29 -51 L32 -37 L51 8 L74 17 L46 24 L30 62 L-39 78 L-64 -31 Z','ad8c6c')
            pop()
        c.save();c.clipPath(contour(1),doAntiAlias=True)
        if turn<.51:
            push();c.scale(side,1)
            rect(-91,-104,178,209,grad(-91,44,41,33,'866550','e4cca2'))
            poly([(-80,33),(63,18),(-21,92)],'99704a',.43)
            xeye=63-180*turn
            ov(xeye,-3,8,13,'180f17')
            ln(xeye-14,-25,xeye+18,-30,'331818',1,4)
            ov(xeye-10,31,16,14,'99241a')
            ln(xeye+28,54,78,55,'82151c',1,4)
            pop()
        else:printed(7.2,False)
        pop()
        if hero and turn>=.51:fronthair(t,1,False,False)
        else:
            path('M-98 -55 Q-93 -185 34 -140 Q92 -137 96 -42 L74 -18 L60 -51 L-11 -88 L-66 -51 L-78 -13','0b0e16')
            path('M-84 -90 Q-59 -173 43 -141 Q-53 -169 -84 -90','e49e61',.72)
        pop()
    if hero:
        # pinned to the girl's left side, travelling around the head
        x=-78*cos(a)+45*sin(a)
        w=1-.51*sin(a)
        for j in range(2):
            h=-70+13*j
            ln(x-w*21,h-9*(2*theta-1),x+w*21,h+9*(2*theta-1),'491820',1,10)
            ln(x-w*21,h-9*(2*theta-1),x+w*21,h+9*(2*theta-1),'efa943',1,7.3)
            ln(x-w*21,h-9*(2*theta-1)-1,x+w*21,h+9*(2*theta-1)-1,'ffef99',.96,3.54)
        star(x+w*15,-63,6.7,.1+.89*exp(-((t-4.26)/.23)**2))
    pop();pop()
def lookback(t):
    p=E(1.85,2.65,t)
    dark=E(2.22,2.86,t)
    closer=E(2.3,5.8,t)
    cam(270-18*closer,493+42*E(.68,2.6,t)+200*closer,1.01+.045*E(0,2.4,t)+.64*closer)
    push(0,-63);stage(t+3,1-.85*dark);pop()
    rect(-200,-180,950,1300,'090b16',.12+.49*dark)
    rect(-120,429,810,719,'0a0c14')
    for j,(y,k) in enumerate([(427,.123),(461,.161),(506,.205),(562,.265),(643,.332),(725,.47),(808,.616)]):
        n=0 if j in [4,6] else .5
        for i in range(-12,13):
            x=270+(i+n)*k*327
            if x<-133 or x>665:continue
            hero=(i==0 and j==6)
            if j==5:
                if i==0:x=348
                if i==-1:x=180
            if hero:x-=30
            Y=y+4.3*cos(i*8+j)-15*((x-270)/270)**2
            turner(x,Y,k if not hero else .715,17*j+i,p,t,hero)
            if j<5 and (i+j)%2:
                votive(x+k*102,Y-101*k,k*3.69,.39*(1-dark),i)
        if j==4:
            rect(-179,397,834,360,grad(0,415,0,720,('0b0e17',.19),('060917',.02)))
    rain(t,116,.35);dust(t,100,.44)
    pop()
    push(155*closer+19*p,70*closer+12*p,1)
    buns(t);pop()
