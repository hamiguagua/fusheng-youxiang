# 日光与夜景布光分层。镜头平移时背景与人物有纵深差。
setSilk=['四时居室','门庭','江南四时','旧城街巷','学堂','天地','世事','聚散']
bySilk={'bed':0,'room':1,'bright':2,'rain':3,'clinic':4,'corridor':5,'door':6,'ancestor':7,'tree':8,'moon':9,'courtyard':10,'garden':10,'riverland':11,'night':12,'street':13,'lane':14,'store':14,'clock':15,'class':16,'board':16,'school':17,'desk':18,'window':19,'brook':20,'river':21,'dock':21,'park':22,'hills':23,'office':24,'lift':25,'train':26,'city':27,'newyear':28,'stage':29,'flat':30,'families':1,'house':30,'shelf':15,'green':31}
earlySilk={10:4,11:6,12:2,20:2,21:7,22:1,30:2,31:1,32:9,40:14,41:10,42:8,50:0,51:5,52:1}
def stageSilk(n,t,amb=.1,day=False,still=False):
 name=setSilk[n//4]
 im=texSilk(name)
 w=im.width()/2;h=im.height()/2
 # 背景不越过分格线，运动期间给两边和上下檐分别留裁切量。
 sw=w-12;sh=h-16;l=6+w*(n%2);top=8+(n%4//2)*h
 j=J+I+N;u=sin(.206*t+j*1.71);v=cos(t*.147+N)
 size=1.117+.055*u+.032*sin(j*10.71)
 z=max(540/sw,960/sh)*size
 W=sw*z;H=sh*z
 dx=270-W*.5+min((W-540)*.32,19)*cos(t*.23+j*3)
 dy=480-H*.5+min((H-960)*.34,41)*v
 c.drawImageRect(im,s.Rect.MakeXYWH(l,top,sw,sh),s.Rect.MakeXYWH(dx,dy,W,H),lintex)
 alpha=.047+amb+(.13 if I!=2 else -.041)
 if alpha>.002:tint('090d12' if I<2 else '30170a',alpha)
 if day and I==2:
  glow(136,212,302,'ffcd6d',.18+.021*u)
 elif n in [3,4,5,7,9,12,13,18,26]:
  glow(289+91*v,239+55*u,226,'ffc565',.114+.033*cos(t*2.66))
 rect(-12,688,570,295,grad(0,691,0,988,('130d10',0),('130d10',.21),('0c1014',.49)))
def roomX(st,light=None,amb=.1):
 st=st or 'room'
 if st.startswith('+'):light=True;st=st[1:]
 elif st.startswith('-'):light=False;st=st[1:]
 if light==None:light=I==2
 if light and st in ('room','bed'):st='bright'
 if light and st=='class':st='window'
 if light and st=='street':st='lane'
 if light and st=='house':st='green'
 n=bySilk.get(st,1)
 stageSilk(n,T0,amb,light)
 if N in (100,102) and J<3 and not stillX:
  rect(17,139,505,304,grad(28,167,496,445,'4c3221','996332','342216'),1,4)
  rect(27,149,485,282,grad(38,161,472,428,'10251f','22332c','11221e'))
  ln(34,418,508,418,'412e1e',1,7)
  ln(391,412,417,412,'e2d6ac',1,5)
 if st in ('garden','hills','tree','park','river','dock','bright','courtyard','flat','school','green'):
  for j in range(6):
   x=(N*7+j*153+T0*14+49*sin(j+T0*.7))%641-50;y=(T0*(28+j*2)+j*131)%1060-65
   leaf(x,y,.19+j%3*.091,64*j+26*T0,j+T0,True)
 if st=='rain':rain(T0,89,.64)
def board(t,e,zone=0):
 if N<60:
  num=earlySilk[N];num=({10:4,11:1,12:2,20:1,21:5,22:1,30:1,31:7,32:1,50:3,51:5,52:2}).get(N,num) if zone else num
  stageSilk(num,t,.048,I==2)
 else:roomX(setting,amb=.128)
def quietMoon(t):stageSilk(0,t,.082,False)
def shineSilk(t):
 for j in range(22):
  x=(j*89.62+13*sin(t*.47+j)+1.3*t)%557-8
  y=(j*123.2-(12+j%5)*t+14*cos(j*.72+t))%987-13
  ov(x,y,.46+j%3*.32,.57+j%4*.23,'fdd082',.26+.23*cos(j*1.23+t*1.44))
def tableX(y=645,wood=1):
 rect(-11,y,562,993-y,grad(0,y,0,967,'744428','59341e','351e17','1b1211') if wood else grad(0,y,0,967,'c19860','976739','522f21'))
 for j in range(31):
  a=y+3.02+j**1.431*1.83
  stroke(-8,a,114,a-4.21*sin(j),351,a+7.2*cos(j),560,a+5*sin(j*2.01),'190f0e' if j%2 else 'e1a95d',.142,1.21)
 ln(0,y,544,y,'f2bc75',.62,2.14)
def clothtop(t,warm=0):
 rect(-341,-284,1350,1710,grad(-150,30,639,945,'27160e','693d1e','392410','20100c'))
 for j in range(170):
  y=-12+j*6.25
  stroke(-40,y,28+107*cos(j*2),y-3,371,y+3,609,y-7*cos(.155*j),'c28b4e' if j%4 else '23180f',.09,1.16)
 ov(271,479,312,470,grad(95,115,392,803,'6d401a','dc9151','b6703e','4a2414'))
 for j in range(23):ov(271,480,303-j*1.6,460-1.38*j,'21130f',.44+sin(j*8.1)*.21,1.1)
 ov(271,469,277,435,grad(38,273,501,733,'552e1e','bc8553','b57539','4c2212'))
