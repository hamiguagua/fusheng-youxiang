def jarCup(x,y,k,rot=0,full=1,china=False):
 push(x,y,k,rot)
 if china:ov(44,-11,28,36,'fff7c1',1,13)
 inked('M-55 -69 L-43 61 Q0 71 43 61 L55 -69Z','fef4c6' if china else 'e4cb8a','592129',2.5)
 path('M-44 -49 L-25 -44 L-28 45 L-38 41Z','fff9ce')
 path('M-49 -33 Q22 1 45 -33 L42 21 Q0 38 -44 21Z','167a77' if china else 'bc3422')
 petal61(-2,2,1.24,2,'ffe395','d35827')
 ov(0,-67,55,16,'fff2b8');ov(0,-66,54,16,'4b2321',1,3)
 ov(0,-64,46,11,'b35f27' if full and not china else '7cb7aa' if full else 'd7ab66')
 ln(-29,47,25,47,'b87a34',1,2)
 pop()
def kettle(x,y,k,rot=0):
 push(x,y,k,rot)
 ov(0,-56,68,64,'713024',1,8)
 inked('M-49 -32 L-110 -69 Q-89 -21 -66 3Z','286c73')
 ov(0,0,79,69,'12435a');ov(1,-3,76,66,'2a9084');ov(0,-56,62,13,'fac764')
 ov(0,-71,17,12,'12495b');petal61(1,5,2.01,3,'ffde92','de492a')
 pop()
def potted(x,y,k,q=1,n=1):
 push(x,y,k)
 for i in range(n):
  th=i*4.202
  xx=(-117+41*i)*q
  yy=-92-55*abs(sin(i*7))*q
  stroke(0,24,-38,9,42,-47,xx,yy,'114d4c',1,6)
  push(xx,yy,1,th*19+6*sin(T0*2+i))
  path('M-6 17 Q-67 1 -49 -41 Q-12 -36 -6 17 M8 18 Q54 15 49 -23 Q33 -32 8 18Z','239168')
  petal61(0,0,2,i*57,'d42e1e' if i%2 else 'f5a537');pop()
 inked('M-75 1 L-55 102 Q8 119 56 102 L75 1Z','c04525')
 boxX(0,12,174,37,'f89942','872322',6)
 path('M-49 47 L-36 90 L47 90 M51 41 L46 89','f3c45e',1,4)
 crest(0,66,.69);pop()
def wallPage(x,y,k,month=6,num=18,cut=0):
 push(x,y,k)
 boxX(0,0,239,246,'ffdf9d','743425',6)
 rect(-119,-118,238,54,'b32023')
 writeX(str(month)+' 月',0,-79,33,'fff0b1',True)
 if num:writeX(str(num),0,57,113,'552b2c',True)
 else:
  for j in range(28):
   xx=-91+(j%7)*30;yy=-27+(j//7)*40
   writeX(str(j+1),xx,yy,20,'af2923' if j%7>4 else '1b3047')
   if cut and j in (12,13):rect(xx-15,yy-24,31,33,'252439',cut)
 for j in range(5):boxX(-85+43*j,-121,11,33,'fbdb89','613121',4)
 pop()
def propWork(a,v):
 if a=='车':
  for d in (-1,1):wheel(66*d,76,.38,69*T0)
  path('M-136 -103 L-111 -101 L-72 55 L97 55 L136 -69 L-92 -69Z','ffd585',1,9)
  for i in range(5):ln(-75+i*41,-67,-59+i*31,53,'95522c',1,4)
  for i in [0,1]:ln(-91,-31+i*39,115,-31+i*39,'a94423',1,6)
 elif a=='吊牌':
  ov(-24,-104,21,46,'fbc57b',1,4)
  boxX(0,13,158,168,'f3ca7b','b34221',9)
  ov(-24,-57,7,7,ink);crest(0,-6,.96)
  writeX('云 锦',0,58,32,'8b1b13',True)
 elif a=='锹':
  push(0,0,1,27)
  boxX(0,-32,15,214,'be681f')
  boxX(0,-132,79,21,'d88b29')
  inked('M-51 47 L51 47 Q61 106 0 147 Q-54 123 -51 47Z','577a78')
  path('M-46 67 Q-24 133 0 132 L-5 57Z','b3c9a1');pop()
 elif a=='日历':wallPage(0,0,.91,8,0)
 elif a=='光':
  for j in range(7):glow(18*sin(33*j),28*sin(j),173-j*14,'ffc53b',.57)
  starpaper(0,0,55,T0*12)
 elif a=='绳':
  for j in (-1,1):ov(j*57,0,71,45,'ffe595',1,13);ov(j*57,0,75,49,'8c2c21',1,3)
  gearX(0,0,1.17,T0*25)
 elif a=='杯':jarCup(0,0,1.39)
 elif a=='茶':kettle(0,0,1.11)
 elif a=='盆栽':potted(0,42,.86,.84,5)
 elif a=='狼':
  inked('M-88 -117 L-19 -63 L33 -66 L103 -122 L88 -7 L23 110 L-22 108 L-98 -4Z','263e54')
  for d in (-1,1):
   push();c.scale(d,1)
   path('M20 -11 L81 -31 L43 14 L13 78 L22 24Z','e9c08a')
   ov(48,-6,8,8,'d02615');pop()
  ov(0,88,23,15,ink)
 elif a=='螺钉':
  boxX(0,18,58,177,'507d87')
  for q in range(8):ln(-33,-51+q*19,33,-67+q*19,'a0d3be',1,8)
  boxX(0,-76,133,57,'708d9b',ink,11);boxX(0,-98,22,26,'18324c')
 elif a=='球':luckyBall(0,0,1.12,T0*69)
 else:propFamily(a,v)
def lightFete(j,u,poster=False):
 t=T0;alt=N==312;v=j+u
 if j==0:
  if not alt:
   layerX('train',False);rain(t,113,.73)
  starPlayer(t,'z',263,446,1.29,.08,.46,4-9*u,6-11*u,'heart',u)
  if not alt:rain(t,63,.33)
  return
 if j==1 and not poster:
  glow(273,299,254,'ffb353',.7)
  starPlayer(t,'r',263,342,.68,.72,.04,2,0,'both',u)
  for i in range(18):
   x=41+((i*157)%531);y=662+91*(i%4)
   silhouette(x,y,.86,3*sin(i+t))
   glow(x-43,y-105+42*sin(6*t+i),46,'ffd548',.8)
   starpaper(x-43,y-105+42*sin(6*t+i),11,14*i)
  return
 if j in (2,3,8) and not poster and (j!=8 or alt):
  foreX(278,668,2.16,3,1,.27+.23*cos(pi*u),.22,'z')
  h=E(2.61,3.92,v) if not alt else .04+.111*sin(t)**2
  obj('光',286,483-489*h,.74+.13*sin(t*4))
  if j==3 and not alt:
   for k in range(13):
    y=591+k*11.1
    ln(210,y,344+17*sin(k),y-67,'fbe7b4',u*.85,5)
  return
 if j==4 or j>=7 or (alt and j>=3 and not poster):
  if j in (7,8) and not alt:
   layerX('door',False)
   inked('M156 615 Q123 492 169 354 Q248 218 361 371 L408 609 L467 979 L93 965Z','ec9621')
   path('M162 490 Q245 597 374 501 L326 579 L268 556 L218 578Z','de6225')
   ln(268,557,268,890,'bc4220',1,4)
   for r in range(5):ov(282,589+48*r,5,5,'a4401c')
   push(266,464,1);agedHead(t,False,2,.1,-.2,.36,-1,-1,2,1,0);pop()
  for i in range(12):
   x=49+i%4*146;y=401+237*(i//4)
   if j in (7,8) and not alt and i in (1,2,5,6):continue
   q=E(.076*(i%4),.49+.069*(i%4),u)
   silhouette(x,y,.87,3*sin(t+i))
   if alt:
    push(x,y,.67);agedHead(t,i%2,4,.3*cos(t+i),.77,.07,0,0,2,blip(t%3,.41+.09*i),.2);pop()
    glow(x,y,144,'ffbe48',.41*q)
   else:
    push(x,y,.78,4*cos(t+i));c.scale(.1+.91*q,1);maskX(0,0,.86,.96);pop()
  if not alt and j==9:
   push(261,624,1.26)
   grownCoat(t,False,4)
   agedHead(t,False,4,0,.3,0,0,0,0,1,0)
   inked('M-78 -37 Q-3 -28 78 -37 Q81 65 0 89 Q-84 68 -78 -37Z','ffe7b6','e1a86e')
   for d in (-1,1):
    ov(37*d,-1,5,10,ink);ov(57*d,20,17,14,'da2823')
    push();c.scale(d,1);path('M20 -19 Q38 -31 60 -21','171627',1,3.25);pop()
   path('M-20 40 Q-3 63 22 40 Q6 73 -20 40','c52419');pop()
   glow(183,553,44,'ffc435',.39+.16*sin(t*4))
  return
 # 半面纸，半面血色。八秒半的变形始终在同一正面机位里。
 x=271;y=439 if not poster else 464;k=2.01 if not poster else 1.75
 p=0 if alt else (.57 if poster else u if j==5 else 1)
 push(x,y,k)
 grownCoat(t,False,4)
 agedHead(t,False,4,0,.11+.59*p,.23*(1-p),0,0,0,1-.976*flash(u,.49,.054),0)
 if p>0:
  c.save();c.clipPath(shape('M-80 -33 Q5 -40 77 -39 Q81 66 0 89 Q-86 66 -80 -33Z'),doAntiAlias=True)
  c.clipPath(s.Path.Polygon([(-101,123),(101,124),(109,131-p*235),(-101,48-p*251)],True),doAntiAlias=True)
  rect(-122,-82,246,221,'ffe7b6')
  for r in range(24):
   ln(-65+41*sin(r*9),-35+r*5,72*cos(r*3),-29+r*5,'b17049',.28,1.24)
  for d in [-1,1]:
   ov(37*d,-1,5,10,ink);ov(57*d,20,17,14,'da2823')
   push();c.scale(d,1);path('M20 -19 Q38 -31 60 -21','171627',1,3.25);pop()
  path('M-20 40 Q-3 63 22 40 Q6 73 -20 40','c52419');pop()
 pop()
 if poster:obj('光',208,683,.77)
def workShot(j,u):
 i=N;t=T0;f=j+u
 if i in (310,312):lightFete(j,u);return
 if i==280:
  for r in range(4):
   x=66+r*133
   boxX(x,201,121,172,'7a2224' if f>r*.71 else '152538','e4aa5b')
   writeX(['新','限','惠','抢'][r],x,220,54,'ffe39c',True,E(r*.71,r*.71+.3,f))
  starPlayer(t,'z',273,473,.97,.32-.61*E(2,5,f),.26,2,4)
  for r in range(18):
   v=E(.29*r,.29*r+.43,f)
   if v:obj(['鞋','盒','相机','信','手机','巾'][r%6],158+111*(r%3),701-58*(r//3)-339*(1-v),.51,21*cos(r))
  obj('车',271,727,1.53)
 elif i==281:
  x=373-225*E(3,4,f)
  push(x,359,1.34);c.scale(1-2*E(3.11,4.36,f),1);obj('旗',0,0);pop()
  if j==5:
   starPlayer(t,'h',360-181*u,407,.68,-.17,-.51,-3,-5,step=.88)
  else:
   for r in range(4):
    xx=16+100*r+134*u
    if r<3:silhouette(xx,629+41*sin(r),.71,18)
    else:starPlayer(t,'h',xx,471,.61,.35,.38,-2,7,step=.83)
 elif i==282:
  if j in (1,3):
   starPlayer(t,'h',285,421,1.62,.06,.71,0,22*u,'chin',u,closed=.8*u)
   timepiece(142,577,1.66,0,t*.017,True)
  else:
   for r in range(10):
    x=88+(r%3)*173 if r<9 else 275;y=231+159*(r//3)
    timepiece(x,y,1.43,0,17*r+floor(t*(2+r%5))/43,True)
    if floor((f*3)%10)==r:glow(x,y,101,'ffca5d',.39)
 elif i in (290,292):
  if j in (0,1,2,4):
   tableX(67);push(269,377,2);grownCoat(t,False,4);pop()
   if i==290:
    obj('吊牌',289+159*E(1,2.51,f),591+182*E(1,2.51,f),.89,-11+12*u)
    if j in (1,4):pointX(509-144*u,564+87*(j==4),1.34,-44)
   else:
    q=E(.59,2.81,f);push(231,664,1,-11)
    c.save();c.clipRect(s.Rect.MakeXYWH(-131,-126,264*q,253));paperbird(t,0,0,.59);pop();pop()
    if j in (1,2):pointX(186+128*u,682,1.12,-51)
  else:
   starPlayer(t,'z',264,371,1.32,.04,-.56,4,3,'heart',u)
   if i==290 and j>=5:obj('吊牌',335,714-154*E(5,6,f),.53,7*sin(5*t))
   if i==292:paperbird(t,312,626,.3)
 elif i==291:
  if j<3:
   starPlayer(t,'f',270,348,.71,.58,.46,2,4)
   obj('锹',137,528,1.31)
   crowdX(7,698,1.07)
  else:
   tableX(471)
   for r in range(8):
    q=E(.21*r+3,.21*r+3.37,f)
    obj('锹',68+52*r+643*q,489,.86,12)
    for k in range(4):
     if q>.87:ov(84+52*r,656-11*k,26,9,'d17722');ov(84+52*r,650-11*k,26,9,'efc04d')
   if j>4:pointX(92+308*u,633,1.29,141,1,u,'f')
 elif i==300:
  if j==0:phoneX(273,477,1.91,'明天付');pointX(512-216*u,617,1.52,-46)
  else:
   wallPage(242,449,1.87,7,0,E(1.43,2.87,f))
   if j in (2,3):
    push(388+184*E(2,3,f),458+199*E(2,3,f))
    boxX(0,0,109,58,'ffe6b2','cb8642')
    writeX('13 14',0,11,29,'b43829')
    pointX(22,14,1.21,-81);pop()
   if j==5:leaf(409,467+176*u,.93,73*u,t)
 elif i==301:
  tableX(86);ov(270,476,315,337,'10505b');ov(270,476,253,296,'ffce6b',1,4)
  for r in range(15):
   z=E(.6,2.46,f)
   x=271+169*sin(r*35)*(1-.43*z);y=349+93*cos(r*6.81)+217*z
   ov(x,y,29,22,'8e1d22');ov(x,y-3,28,19,'e43722' if r%2 else '15557b');ov(x,y-4,22,15,cream,1,3)
  if j>=3:
   y=728-315*E(3.64,5.09,f)
   obj('票',273,y,1.33,-8)
   if j<6:pointX(271,y+39,1.11,-12,1,u,'h')
   else:tint('091331',u*.49)
 elif i==302:
  if j in (0,1):
   for d in (-1,1):obj('票',270+d*(72+123*u),453+137*d,1.31,d*18)
  else:
   layerX('hills' if j%2 else 'river',True)
   rect(0,621,540,348,'224049')
   for r in (0,1):rect((t*143+284*r)%570-28,0,23,620,'17273b')
   starPlayer(t,'z' if j%2 else 'h',268,511,1.33,.42,-.79 if j%2 else .74,-2,6)
 else:workB(j,u)
def trayX(x,y,k,angle,tea=False):
 push(x,y,k)
 ov(0,0,339,162,'6a2421');ov(0,-13,341,155,'b6582d');ov(0,-13,330,146,'f9a744',1,6)
 a=angle
 for d in sorted(range(6),key=lambda i:sin(a+i*pi/3)):
  h=a+d*pi/3;xx=221*cos(h);yy=93*sin(h)
  ov(xx,yy,78,32,'6a3125');ov(xx,yy-6,78,33,'fff0c2');ov(xx,yy-9,66,25,'539698',1,4)
  if not d and tea:kettle(xx,yy-63,.82)
  else:
   for i in range(7):
    ov(xx+37*cos(i*9),yy-17+12*sin(i*9),19,12,['d24d20','e5ad2a','2a8863','efcf6a'][(d+i)%4])
 pop()
def dinnerX(j,u):
 f=j+u;t=T0
 if N in (321,352):
  eq=N==352
  if j==0 or (j==6 and not eq):
   for d in [-1,1]:
    bend=0 if eq or j==0 else 1
    starPlayer(t,'h' if d<0 else 'f',270+d*134,353+228*bend,.91,.49-.71*bend,-.73*d,4*bend,-d*(3+bend*24),'heart',u)
   tableX(639);trayX(261,801,.95,t*.42,True);return
  z=E(.45,2.91,f) if eq else E(1.4,3.66,f)
  tableX(757)
  for d in [-1,1]:
   a=270+d*(199-130*z+12*cos(t)*(j==6))
   b=(529-93*z+4*d*sin(t)) if eq else (356+90*(E(1,1.81,f)+E(2.8,3.92,f)+E(4.2,5.46,f))+73*E(1.7,2.7,f)+d*44*cos(pi*(f-1.5)))
   foreX(a+83*d,b+21,1.26,-91*d,d,.59,.05,'h' if d<0 else 'f',watch=d<0)
   jarCup(a,b,1.21,d*(6-5*z),1,eq and d>0)
   if eq and f>3.2:
    for r in range(4):ov(a+27*cos(t*5+r),b-91-(t*69+r*14)%64,3,5,'fff6d4',.6)
  return
 tea=N==342
 freeze=min(2.66,f) if not tea else f
 if j in (0,2,4,5,6):
  if j==4:
   for r in range(5):silhouette(30+123*r,348+42*cos(r),1.24)
  else:starPlayer(t,'z',271,335,.88,.39 if tea else .12-.49*E(2,4,f),.63,3,6*u)
  tableX(566);trayX(274,694,.93,freeze*.94+1.7,tea)
  for d in (-1,1):
   y=699+91*sin(freeze*6.4+d)
   for m in range(2):ln(270+281*d,y-97-15*m,270+112*d,y+m*13,'421727',1,7)
  if tea and j>=5:kettle(264,795,1.14)
  if not tea and j==6:
   jarCup(266,591+39*u,1.7);ov(248,481+241*u,6,12,'ffca63');ov(248,481+241*u,3,6,'fff5bf')
  return
 jarCup(266,618,2.29);z=E(.17,.87,u) if j==1 else 1
 foreX(153-188*(1-z),440-131*(1-z),1.92,95,1,.01,.02,'z')
 if not tea:
  kettle(476,294,1.26,-29)
  if j==1 and z<.55:ln(349,292,275,461,'ffcb65',.8,6)
def workB(j,u):
 i=N;f=j+u;t=T0
 if i in (321,342,350,352):dinnerX(j,u)
 elif i==311:
  if j==3:
   tableX(88)
   boxX(272,464,288,315,'5c2726','db9536',12)
   boxX(272,536,253,100,'9d4527','d19741',11)
   pointX(261,511-102*u,1.39,-23,1,0,'h')
  else:
   starPlayer(t,'h',266,415,1.79,.68-1.24*E(3,5,f),.32*cos(t),2*u,-3*u)
   for r in range(3):
    d=(-1)**r;z=E(3.8+r*.59,4.62+r*.64,f)
    foreX(269+d*(209+186*z),595-67*r+12*sin(8*t),1.11,-d*70,d,.26,.14,'j' if r%2 else 'f')
 elif i in (320,322):
  rescue=i==322;z=E(2,3.7,f)
  a=270+41*sin(6*t)*(1-z*rescue);b=551+58*sin(5*t)*(1-z*rescue)
  if rescue:
   a=270+152*(1-z);b=601+117*E(3.8,6.4,f)
   obj('船',a,b-111,.56+.75*E(3.5,6.7,f))
  else:
   for r in range(31):
    x=18+(r%8)*72;y=177+(r//8)*67
    boxX(x,y,36,46,'fbc140' if f*5.05>r else '18273a')
    if f*5.05>r:glow(x,y,51,'f7971e',.68)
  for d in (-1,1):
   x=270+d*301;y=639+d*26*cos(t*6)
   ln(x,y,a+d*92*(1-z)*rescue,b,'6e3421',1,18);ln(x,y,a+d*92*(1-z)*rescue,b,'eec47d',1,11)
   foreX(270+249*d,y+84,1.3,-25*d,d,.77,.02,'h' if d<0 else 'z')
  if rescue:
   if z:obj('结',a,b,.41*z)
  else:
   gearX(a,b,1.36,411*t)
   gearX(a+69,b+68,.61,-623*t,'b23522')
 elif i==330:
  crowdX(7,518,1.11)
  if j<2:foreX(82,681,1.34,53,1,.47-.4*u)
  for r in range(87):
   q=E(.024*r+2,.024*r+2.32,f) if r else E(.13,1.6,f)
   if q:
    x=267+cos(r*5.4)*(241-r*2.6);y=824-r*5
    if not r:x=269
    push(160+(x-160)*q,(-139 if r else 568)*(1-q)+y*q-sin(pi*q)*229,.89,41*cos(7*r)+q*180)
    boxX(0,0,139,77,'ffe4b0','af6c46');ln(-39,-12,42,-12,'973727',.53,4);crest(0,10,.29);pop()
  if j==5:pointX(412-141*u,516,1.3,-46)
 elif i in (331,332):
  q=E(3.31,6.25,f);on=i==331
  if on:
   push(270,467,.85+.21*q)
   boxX(0,0,404,667,'102131','eab967',21);boxX(0,0,366,526,'344f64')
   c.save();c.clipRect(s.Rect.MakeXYWH(-180,-255,360,511))
   for d in [-1,1]:starPlayer(t,'r' if d>0 else 'j',d*(107-29*q),-37+39*q,.84,.63*q-.74*(1-q),-d*.54,2,-d*(18*q+11*sin(t*7)*(1-q)),'heart' if q>.5 else 'point',q or abs(sin(t*5)))
   pop();ln(-142,298,146,298,'ffe29a',.72,3)
   ov(-130+231*((t*.58)%1)*(1-q),298,9,9,'ca2a1c');pop()
   if j>=4:
    for d in [-1,1]:foreX(270+95*d,649+12*d,1.21,-87*d,d,.39,.14,'z' if d<0 else 'h')
  else:
   starPlayer(t,'r',368,355+272*(1-q),.78,-.71+1.28*q,-.63,4,23*(1-q))
   for r in range(4):
    obj('画',91+103*r+(217-85*r)*q,734+95*sin(r*9)-215*q,.64,21*cos(r)*(1-q))
   if j<=2:obj('手机',196,441+671*E(1,2.8,f),1.49)
   else:
    starPlayer(t,'z',112,523-169*q,.82,.61,.53,3,18*(1-q),'palm',u)
    if j>=4:obj('画',271,726-217*q,.82,-7)
 elif i==340:
  q=1-.73*E(1.74,3.68,f)+.42*E(4.91,6,f)
  tableX(682);potted(273,611,1.51,q,7)
  if j in (2,3):
   push(135+(j-2)*242,441+108*u,1,-13)
   for d in (-1,1):
    push(0,0,1,d*(17+18*sin(9*t)))
    ov(72,0,32,21,'9e191e',1,9);inked('M43 -7 L-98 -7 L-19 8 L43 7Z','c2ddd1');pop()
   ov(0,0,7,7,'d69531');pop()
  if j in (3,4):
   for d in (-1,1):leaf(276+161*d,468+311*((u+j-3)*.5),1.21,421*u,t)
 elif i==341:
  starPlayer(t,'h',277,367,1.64,.27-.71*E(1,4,f),-.21,4,-4*u)
  if j>0:
   b=615+389*(1-E(1,2.67,f))
   boxX(275,b,219,106,'ffdda2','972019')
   writeX('月  薪' if j<4 else '￥ 6500',275,b+14,37,'9a1c1d',True)
   if j==1:pointX(316,b+29,1.61,-73)
   if j>=3:
    for r in range(19):rect(178+r*10,b-46,2+r%5,21,'361f28')
    ln(77,470+261*u,457,470+261*u,'fe4323',.87,4)
 elif i==351:
  if j<5:
   for r in range(6):silhouette(12+121*r,421-65*sin(6*t+r),1.19,4)
  starPlayer(t,'h',270,436,1.52,.06 if j<4 else -.66,.16,-3,-7-5*sin(t*6),'heart',u,.89*abs(sin(t*5)))
  q=E(1,3.82,f) if j<=4 else .94-.76*E(5,8,f)
  if q>0:obj('狼',271,428,1.25*q)
  if j>=2:
   for r in range(3):
    z=(t*1.41+r/3)%1
    ov(270,501,37+258*z,45+121*z,'ecba54',(1-z)*.67,4)
 elif i==360:
  if j<2:
   starPlayer(t,'z',303,465,1.27,.14,.66,4,7)
   if j==1:phoneX(173,661,.79,'睡了吗')
  else:
   for r in range(81):
    a,b=r%9,r//9;x=41+a*58;y=204+72*b
    on=f*16-31>r and (a-4)**2+(b-4)**2<=17
    boxX(x,y,46,58,'45d28b' if on else '15243b')
    if on:glow(x,y,72,'34cf85',.58)
   if j==6:glow(268,499,317,'39cf7c',.62*u)
 elif i==361:
  if j<2:
   starPlayer(t,'h',183+81*u,414,1.21,.36,.56,3,4,'watch',u)
  else:
   tableX(105);b=366+161*E(2,3.7,f)
   boxX(269,b,488,544,'652e24','d98534',7,13)
   for r in range(9):
    x=126+143*(r%3);y=b-161+158*(r//3)
    boxX(x,y,122,141,'321d24')
    if r==8:continue
    obj('螺钉',x,y,.56)
    if j>=4:
     push(x,y-39,.36);agedHead(t,True,4,0,.01,.21,1,0,0,1,0);pop()
   if j==6:pointX(414,773-83*u,1.21,-38)
 elif i==362:
  if j<2:doubleX('z','f',.59,.35,'wave','heart',.91)
  elif j in (2,5):cycleX(121+305*u,589,1.09,t*7)
  elif j in (3,4,7):
   if j==7:starPlayer(t,'b',134+247*u,499,.84,.88,.71,4,12,step=.94)
   luckyBall(153+236*u,752-246*abs(sin(5*t)),.87,156*t)
  else:
   tableX(564);trayX(261,649,1.17,t*.52,True)
