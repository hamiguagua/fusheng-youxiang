# 分集题签与片尾。字形单独排印，剧照使用各集自己的镜头和道具。
def scriptSilk(q,x,y,h,a=1):
 f=s.Font(typeface('STXINGKA'),float(h));f.setSubpixel(True);f.setHinting(s.FontHinting.kNone)
 for j,ch in enumerate(q):
  xx=x+(j-(len(q)-1)*.5)*(.958*h)
  push(xx,y+2.83*sin(j*3.46),1,-3+3.4*sin(j*4.7))
  l=-.5*f.measureText(ch)
  c.drawString(ch,l+1.8,2.74,f,paint('311306',.79*a))
  ink=grad(l,-h*.96,l+h,-.05*h,'874c16','f0b248','ffe19a','da9035','ffe29c')
  c.drawString(ch,l,0,f,paint(ink,a))
  c.drawString(ch,l+.435,0,f,paint(ink,.43*a));pop()
def trimSilk():
 for side in (-1,1):
  push(270,0);c.scale(side,1)
  line='M256 92 L256 11 L139 11 M250 53 L250 33 L213 33 L213 18 L234 18 L234 47 L216 47 L216 39 L250 39 L250 18 L241 18 L241 58 L263 58 M203 19 L175 19 Q172 8 181 9 M257 71 Q242 72 241 85'
  path(line,'9c692f',.74,2)
  stroke(228,31,172,30,200,1,150,17,'be7937',.63,1.5)
  pop()
def footerSilk():
 d=Dct
 return d['series']+'   ·   '+d['cat']+'  第'+'〇一二三四五六七八九'[d['ep']]+'集'
def cover(e):
 # 按原始独立意象置景，保留每一集自己的道具和时代信息。
 if N==10:
  board(2.3,0);baby(3.3,280,416,1.35,.1,.16,.91,0,-3.4)
  push(26,335,.89);holderSet(6,1,0);pop()
 elif N==11:
  board(1.35,1);scatters(2.41,1,.95);sister(43.02,269,509,1.29,.18,0,.06,1);scatters(.71,7,.61)
 elif N==12:
  board(1,2);cradle(1,.7,False,.91,0);leaf(406,382,.99,42,1,False)
 else:
  posterArt(e)
 rect(-12,-25,575,431,grad(0,0,0,406,('0b0d0f',.92),('0c0d0f',.69),('0b0d0f',.32),('0b0d0f',0)))
 rect(-12,686,571,298,grad(0,686,0,958,('0b0c0d',0),('100d0d',.38),('0e0b0b',.88)))
 trimSilk()
 label('浮生有相',270,49,20,'e9c27c',1,9,'STKAITI',True)
 for side in (-1,1):
  ln(270+side*91,40,270+side*132,40,'ac7743',.86,.93)
  ov(270+side*82,40,2,2,'f3ae55',.94)
 q=Dct['title'];h=min(183,141 if len(q)>1 else 184,464/len(q))
 scriptSilk(q,270,87+.763*h,h)
 if len(q)>5:
  leaf(271,212,.43,-11,0,False)
 label(footerSilk(),270,906,19.5,'eac283',1,2,'STKAITI')
 for sd in [-1,1]:
  ln(270+sd*15,928,270+sd*76,928,'b67c38',.75,1.1)
  ov(270+sd*6,928,1.7,1.7,'e9b461',.88)
def showTitle(t,e,y=798):
 a=E(.42,1.25,t)*E(4.68,3.89,t)
 if a<=.001:return
 rect(-12,y-237,564,503,grad(0,y-237,0,y+129,('150f0f',0),('110d10',.54),('0b0c0f',.86)),a)
 label(footerSilk(),270,y-93,16.7,'efd59b',a,2.4,'STKAITI')
 scriptSilk(Dct['title'],270,y+12-10*a,min(94,447/len(Dct['title'])),a)
def endcard(t,e):
 board(t,e)
 tint('100d0d',.77 if e<2 else .66)
 a=E(.01,.74,t)
 label('浮生有相',270,321,22,'e3b673',a,8,'STKAITI')
 q=Dct['title']
 scriptSilk(q,270,485,min(117,454/len(q)),a)
 for sd in (-1,1):
  ln(270+sd*9,542,270+sd*(23+46*a),542,'d59c47',a,.97)
  ov(270+sd*4,542,1.4,1.4,'e0a146',a)
 label(footerSilk(),270,604,19,'ffdda6',a,2.5,'STKAITI')
 label(Dct['section'],270,653,16,'d6ac7c',a,6,'STKAITI')
_scenePoster=globals().get('scenePoster')
def ringSilk(x,y,r,a=1):
 ov(x,y,r+6,r+6,'190e09',.57*a,12)
 ov(x,y,r+5,r+5,'ba7837',a,4.5)
 ov(x,y,r-4,r-4,'f3c574',a*.87,1.5)
 for j in range(18):
  w=(j+.27)*pi/9;xx=x+r*cos(w);yy=y+r*sin(w)
  ov(xx,yy,2.1,2.1,'d39743',a)
def shadeHeroSilk(x,y,n=1,tilt=0):
 push(x,y,n,tilt)
 for side in [-1,1]:
  stroke(0,-81,18*side,-119,116*side,-93,113*side,1,'130f0c',.14,43)
 pop()
def scenePoster():
 if N in (310,312,720,721,722):_scenePoster();return
 # 故事里的物件是构图重心。十二种镜位之间再按章节、年龄与场景改变人物距离与取景。
 roomX(setting,amb=.21 if I!=2 else .022)
 w=(U*5+Y*2+7*I)%12;z=(-1)**(U+I+Y);t=T0+.31*U
 role=lead
 r=sin(N*1.718);good=I==2;feel=.65+.21*r if good else currentMood-.14+.11*r
 prop=propX
 if prop in ('锹','钓竿','话筒','画笔','秤','钟','风筝','椅','长凳','画架','走马灯','自行车','伞','桥','汽车','车','课桌','山门','素宅','绳'):factor=.81
 elif prop in ('手机','票','信','日历','名片','契','相机','巾','旗','标签','画','画架','榜','体检单','光','路','吊牌','格','卷','书','牌','方码'):factor=.911
 else:factor=1.
 def hero(x,y,k,look,turn,act='rest',emotion=None):
  if not good:
   glow(x-99*k,y-71*k,182*k,'f9b559',.21)
  starPlayer(t,role,x,y,k,feel if emotion is None else emotion,look,3.8+r*2.2,turn,act,.93,0,None,0,0)
 def emblem(x,y,k,spin=0):
  ov(x,y+94*k,k*113,k*18,'130d09',.38)
  glow(x,y,177*k,'ffbb4d',.122 if not good else .18)
  obj(prop,x,y,factor*k,spin)
 if w in (0,7,10):
  x=266+z*(50+21*r)
  hero(x,414+21*r,1.76+.23*r,-.84*z,-4.41*z,'rest' if w!=7 else 'heart')
  rect(-11,609,571,375,grad(0,609,0,962,('090807',0),('0a0a0a',.46),('080709',.91)))
  emblem(260-z*86,711+15*r,1.19,-9*z)
 elif w in (1,9):
  x=270+95*z
  hero(x,454+39*r,1.16,-.7*z,5.3*z,'rest' if w==1 else 'heart')
  tableX(751,I!=2)
  emblem(266-109*z,660,1.01,-2.5*z)
 elif w in (2,5,11):
  ox=270+23*r;oy=431
  rad=208+7*r
  rect(-22,0,587,980,grad(0,109,0,936,('130f0b',.82),('16110c',.58),('110d0d',.88)))
  c.save();c.clipPath(s.Path().addCircle(ox,oy,rad),doAntiAlias=True)
  stageSilk(bySilk.get(setting.lstrip('+-'),1),T0,.036,good)
  if w==2:hero(ox+44*z,427,1.63,-z*.83,2.6*z)
  else:hero(ox,437,1.47+abs(r)*.2,z*.75,-3.8*z)
  c.restore();ringSilk(ox,oy,rad)
  for i0 in range(8):
   a=(i0+N*.22)*.783
   leaf(ox+248*cos(a),oy+255*sin(a),.44+.17*sin(i0),N+51*i0,.3*U,False)
  emblem(270-24*z,742,1.12,-4*z)
 elif w in (3,8):
  hero(269+11*r,443,1.57,-.12+z*.36,r*4.1)
  tableX(765,I!=2)
  emblem(266,706,1.25,1.78*r)
 else:
  # 取景经过近处的门棂，留一束视线和落光。
  hero(270-79*z,454+19*r,1.41,z*.91,5.1*z,'heart' if w==4 else 'rest')
  push(270,0);c.scale(z,1)
  rect(-300,0,74,962,grad(-300,0,-226,0,'0e0b0a','1a100d','4e2815','27150e'))
  ln(-232,0,-232,965,'cc8f47',.81,1.47)
  ln(-221,0,-221,965,'3b2419',.87,5.4)
  for a0 in range(10):rect(-275,47+93*a0,48,71,'150d09',.55)
  pop()
  emblem(270+119*z,709,1.03,6.72*z)
 for j in range(44):
  xx=(j*178.71+N*11)%556;yy=(j*134.95+N*13)%957
  ov(xx,yy,.58+.41*(j%4),1.1+.52*(j%3),'ffe4aa',.24+.18*sin(N+j))
