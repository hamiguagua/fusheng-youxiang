# 醒目的民间配色。大色面用石青、石绿、藤黄、朱砂、紫棠，袖沿用二方连续纹。
clothMain=['0f8888','f49a21','8e2936']
clothDeep=['075466','cc521d','541e39']
clothLit=['66c69d','ffd64a','df5635']
clothLine=['9ad892','8e2b20','fba44c']
def flatArm(a,b,c0,w1,w2,d,z=0):
 # 圆转肩肘，弯曲内侧保留衣褶，手腕用真实连接点。
 ax,ay=a;bx,by=b;cx,cy=c0
 rot=degrees(atan2(cy-ay,cx-ax))-90
 push(ax,ay,1,rot)
 q=-radians(rot)
 x=(bx-ax)*cos(q)-(by-ay)*sin(q)
 y=(bx-ax)*sin(q)+(by-ay)*cos(q)
 h=hypot(cx-ax,cy-ay)
 w=(w1+w2)/2
 arm=s.Path().moveTo(-w1,0).cubicTo(-w1,-1.2*w1,w1,-1.2*w1,w1,0).quadTo(x+w,y,w2,h).cubicTo(w2,h+.79*w2,-w2,h+.79*w2,-w2,h).quadTo(x-w,y,-w1,0).close()
 c.drawPath(arm,paint(clothMain[d]));c.drawPath(arm,paint(ink,1,1.92))
 c.save();c.clipPath(arm,doAntiAlias=True)
 p=s.Path().moveTo(-w1,-w1).quadTo(x-w*.89,y,-.99*w2,h).lineTo(-1.1*w2,h+w2).lineTo(.26*w2,h+w2).quadTo(x-w*.66,h*.61,-w*.35,h*.37).quadTo(x-w*.33,h*.35,w1*.33,h*.35).quadTo(-w*.91,h*.25,-w*.5,-w1)
 c.drawPath(p,paint(clothDeep[d]))
 p=s.Path().moveTo(w1*.45,-w1*.78).quadTo(x+w*.93,y,w2*.56,h*.89).quadTo(x+w*.66,y,w1*.45,-w1*.78)
 c.drawPath(p,paint(clothLit[d]))
 if z and d!=1:
  for r in [.39,.75]:
   petal61(x*2*r*(1-r)+w*.11,h*r,.39 if d==0 else .56,32*r,clothLine[d],cream)
 pop();pop()
def piping(x,y,k,ang,d):
 push(x,y,k,ang)
 inked('M-46 -7 Q-3 1 45 -7 L49 30 Q3 43 -49 31Z',clothDeep[d],ink,2.46)
 path('M-45 -5 Q-4 2 45 -5 L46 2 Q0 12 -45 2Z',gold if d!=1 else '124c58')
 for n in range(-3,4):
  xx=n*12;yy=20-5*(n/3)**2
  push(xx,yy,1,-4*n);path('M-5 0 L1 -5 L6 0 L1 6Z',cream if d==0 else gold)
  ov(1,0,1.93,1.93,red);pop()
 path('M-47 23 Q5 36 48 23 M-45 5 Q-1 15 44 4',gold,1,1.92);pop()
def flowerCuff(t,x,y,k,theta,who,extend=False):piping(x,y,k,theta,who)
def coat61(t,boy,wind=0):
 d=int(boy)
 p='M-84 118 Q-78 93 -36 81 L-21 66 L22 69 L46 84 Q83 94 86 118 L76 176 L99 266 Q24 284 -99 264 L-76 177Z'
 inked(p,clothMain[d],ink,2.03)
 c.save();c.clipPath(shape(p),doAntiAlias=True)
 path('M-90 91 Q-82 157 -22 152 Q-69 160 -69 173 L-60 218 Q-62 196 0 207 Q-69 199 -64 238 L-64 282 L-118 264Z M64 124 Q66 161 40 174 Q66 171 70 156 L85 255 L98 216 L89 127Z',clothDeep[d])
 path('M-80 143 Q-69 131 -40 134 Q-67 149 -73 161Z M75 94 Q81 124 42 151 Q73 111 75 94Z',clothLit[d])
 if not boy:
  for r in range(4):
   for a in [-1,0,1]:
    x=a*59+10*cos(3*r)
    petal61(x,137+31*r,.33+(r%2)*.076,22*r,clothLine[d],cream)
 path('M-98 251 Q13 269 99 252 L110 285 L-110 287Z',clothDeep[d])
 path('M-94 256 Q12 272 95 256',gold,1,1.5)
 pop()
 rect(-22,56,44,51,'f09454',1,6)
 if boy:
  inked('M-48 80 Q-11 97 0 96 Q30 93 44 77 L55 93 L6 114 L6 267 L-6 267 L-6 114 L-56 95Z','074a5d',ink,1.78)
  path('M-48 86 L0 106 L47 86 M0 107 L0 265',gold,1,1.1)
  for j in range(4):frog4(0,130+33*j,.91,True)
  path('M23 155 L63 155 L63 180 Q41 199 23 182Z','e6721d')
  path('M23 156 L63 156 M27 179 L36 171 L42 176 L54 166 L60 171','10455a',1,2.73)
 else:
  inked('M-47 84 Q0 100 35 76 L54 86 L69 165 L82 262 L72 263 L55 125 L40 102 Q-5 112 -48 95Z','114658',ink,1.1)
  path('M47 92 Q65 123 76 256',gold,1,1.32)
  for j in range(3):frog4(59+j*7,145+j*40,.78,False)
  # 围巾回笔，随转头稍滞后。
  inked('M-54 72 Q-11 88 39 69 L57 80 Q33 106 -19 104 L-57 91Z',red,'771324',1.87)
  push(-27,94,1,wind*8.6-5.3+3.2*sin(t*3))
  path('M-6 0 C-39 18 -30 58 -67 83 Q-38 87 -20 69 L-28 87 Q-11 81 -7 54 Q-8 36 8 9Z','731228',1,1.8)
  path('M-6 0 C-39 18 -30 58 -67 83 Q-38 87 -20 69 L-28 87 Q-11 81 -7 54 Q-8 36 8 9Z',red)
  path('M-7 5 Q-14 12 -27 49 Q-16 14 5 8Z','af1831')
  path('M-11 14 Q-20 22 -30 54 M-48 68 L-38 72 M-42 61 L-33 67','ffcf36',1,1.7);pop()
  inked('M-40 84 Q-26 77 -14 86 L-17 104 Q-31 112 -43 99Z','f4341a','902022',1.43)
  path('M-38 90 Q-31 83 -20 88 M-11 96 Q26 93 45 82','ffad34',1,2.12)
def liquid(t,x,y,k,water,shake):
 push(x,y,k)
 st='M-29 -94 L-28 -70 C-29 -49 -61 -57 -62 -24 L-62 58 Q-62 82 -28 82 L32 82 Q62 82 62 58 L62 -24 C61 -54 28 -50 28 -71 L29 -94Z'
 c.save();c.clipPath(shape(st),doAntiAlias=True)
 path(st,'11495f',.49)
 path('M-64 -60 L-40 -39 L-42 79 L-62 72Z M48 -48 L64 -21 L65 72 L52 76Z','5fc2bc',.56)
 path('M-41 16 L21 -47 L41 -34 L-45 44Z M-47 61 L36 -23 L39 -14 L-40 71Z','c9fbcd',.12)
 v=68-151*water
 wave=wave5(t,-76,76,v,1.6+shake*3.81,long=17)
 poly(wave+[(78,96),(-78,96)],'26aca9',.91)
 poly(wave,'c1ffdb',1,1.47)
 ov(0,70,57,9,'0c6a83',.81)
 path('M-54 57 Q-31 78 46 64 Q11 79 -38 72Z','53dfc8')
 for j in range(3):
  x0=-47+38*j+7*cos(2.41*t+j);y0=v+6+j*3+sin(t*3+j)
  ln(x0,y0,x0+16,y0-.64,'e2ffd9',.98,1.54)
 pop()
 path(st,'0b2437',1,4.3);path(st,'8bdfc8',1,2.5)
 path('M-53 -18 C-50 -48 -23 -45 -19 -66 Q-18 -47 -39 -37 Q-46 -31 -46 -18Z M-53 -10 L-46 -15 L-48 27 L-54 32Z M54 -25 C63 54 55 67 43 70 L51 54Z','eaffd4')
 path('M-47 73 Q-1 84 47 73','b3f2d1',1,2.11)
 ov(0,-94,32,8,'103c55');ov(0,-94,32,8,'aaf5db',1,3.36)
 path('M-29 -95 Q-12 -90 -1 -91 Q-19 -87 -29 -95','fffec8')
 path('M-27 -75 Q-8 -71 20 -75 L32 -76','bc2320',1,4.84)
 path('M-27 -77 Q1 -72 27 -77','ff531e',1,1.6)
 push(25,-76,1,-8+8.4*sin(3.4*t)+10*shake)
 path('M0 0 Q27 -19 11 0 L0 0 Q8 7 10 26','e63316',1,1.94)
 starpaper(9,29,11,4,.96);pop();pop()
def glassGrip(t,x,y,k,water,shake=0):
 push(x,y,k)
 for side in [-1,1]:hold5(t,side,.96,False,True)
 liquid(t,0,0,1,water,shake)
 for side in [-1,1]:hold5(t,side,.96,True,True)
 pop()
def luckyBall(x,y,k,rot):
 push(x,y,k)
 ov(0,0,77,77,red);ov(0,0,77,77,ink,1,2.32)
 c.save();c.clipPath(s.Path().addCircle(0,0,77),doAntiAlias=True)
 path('M-76 -12 Q-46 94 68 21 L90 34 L80 92 L-94 91Z','b51921')
 push(0,0,1,rot)
 path('M-90 -51 Q17 -108 92 -14 L85 9 Q10 -74 -95 -26Z M-84 6 Q-27 70 91 46 L69 67 Q-28 82 -87 12Z','ffb325')
 path('M-90 -43 Q22 -97 85 -7 M-89 13 Q-15 84 79 53','fff289',1,2.11)
 path('M-51 -64 Q-95 -10 -36 63 M53 -57 Q80 18 38 71','8f1524',1,1.8)
 ov(3,-1,23,23,'ffbd2e');ov(3,-1,19,19,'b52624')
 path('M9 -16 C-9 2 5 11 18 3 Q8 22 -7 11 Q-21 -6 9 -16Z','ffe066')
 pop();pop()
 path('M-64 -21 Q-46 -66 -6 -63 Q-40 -54 -56 -24Z','fff4b3');pop()
# 手部沿用通过核对的腕指结构，改为不透明水粉配色。
rainbow=grad
def grad(x,y,X,Y,*cs):
 if cs and isinstance(cs[0],str):
  palm={'f9b470':'dd804e','ffdb91':'f0a25b','f4bb73':'f7ae65','ffe09a':'ffbf78','d87d50':'ffcd88','e58a50':'ffca84','ffe0a1':'ffd187','d27648':'ffca81','ac533a':'f8af70'}
  if cs[0] in palm:return palm[cs[0]]
 return rainbow(x,y,X,Y,*cs)
def elder61(t,x,y,k,turn,smile=0):
 push(x,y,k,turn)
 st='M-104 112 Q-102 85 -42 60 L43 62 Q99 76 111 133 L147 580 L-217 607Z'
 inked(st,clothMain[2],ink,2.1)
 path('M-100 107 Q-86 178 -53 186 Q-82 194 -84 220 L-104 417 L-123 407Z M91 126 Q65 212 8 232 Q57 233 85 221 L102 509 L128 483Z',clothDeep[2])
 for i in range(5):
  for j in range(3):
   px=-85+j*68+23*sin(i*27);py=156+52*i
   petal61(px,py,.46,43*j,'e77047','ffca60')
 path('M-49 61 L10 96 L46 65 L55 82 L19 114 L12 441 L7 442 L9 115 L-58 78Z','5f1f34')
 path('M-49 68 L14 107 L49 74 M14 107 L10 457','ed9d42',1,1.49)
 for i in range(5):
  push(13,131+i*47,1)
  path('M-17 0 Q-12 -9 -5 0 Q-12 9 -18 0 L15 0 Q9 8 6 1 Q9 -8 15 0','ffa74c',1,1.62)
  ov(0,0,3.7,3.8,gold);pop()
 path('M-23 34 L-23 79 L11 96 L25 83 L25 27Z','e78655')
 # 发髻和簪花
 ov(-75,-88,46,43,ink);ov(-79,-96,34,31,'49506a')
 path('M-114 -96 Q-88 -148 -53 -105 Q-83 -127 -114 -96 M-111 -81 Q-76 -131 -58 -92 Q-79 -108 -111 -81','b7bfa9')
 ov(-4,-39,97,88,ink)
 for d in [-1,1]:
  ov(d*76,8,15,22,'f9a560')
  ln(80*d,21,80*d,40,'ff9c27',1,2)
  ov(80*d,23,4,4,'ffcf39')
  ov(80*d,41,5.1,7.5,ink);ov(80*d,41,4.17,6.43,'60d7a5');ov(80*d-1,39,1.69,1.7,cream)
 p='M-72 -39 Q-17 -94 66 -51 C84 -28 83 11 64 45 Q37 79 14 83 Q-6 87 -33 66 Q-71 43 -73 15Z'
 inked(p,'ffbd7b','722527',1.73)
 path('M-72 4 Q-56 62 13 83 Q-38 80 -72 22Z','d45d32')
 path('M-84 12 Q-70 -9 -58 -38 C-18 -38 12 -51 22 -76 Q36 -39 61 -35 L78 0 Q100 -125 -12 -124 Q-106 -118 -84 12Z',ink)
 path('M-87 -19 Q-102 -93 -41 -111 Q-6 -121 38 -99 Q3 -105 -9 -98 Q-46 -90 -59 -68 Q-43 -81 -31 -82 Q-78 -54 -87 -19 M30 -93 Q74 -94 81 -49 Q53 -83 30 -93','727583')
 path('M-85 -31 Q-66 -79 1 -74 Q-51 -68 -85 -31 M-77 -28 Q-54 -58 -3 -63 Q-51 -49 -77 -28 M-68 -17 Q-55 -38 -12 -47 Q-49 -32 -68 -17 M37 -88 Q73 -80 79 -29 Q66 -71 37 -88','c3b9a1')
 ln(-123,-76,-49,-103,ink,1,4.81);ln(-123,-76,-49,-103,gold,1,2.64)
 petal61(-89,-76,1.28,9,'ee3921','ffdf3f');petal61(-115,-79,.69,32,'f6a43e','ffdf3f')
 for d in [-1,1]:
  push(14+33*d,4+2*smile,.93,-4*d);c.scale(d,1)
  rouge(9,21,19,16,-19,.65)
  path('M-21 -16 Q-21 -22 -11 -23 Q5 -30 20 -29 Q-2 -25 -15 -17Z','472127')
  path('M-19 6 Q-4 -12 14 0 Q21 3 26 -3 Q24 6 14 4 Q-7 -5 -19 6Z',black)
  path('M15 8 L25 13 M13 11 L21 17 M-13 12 Q-1 19 10 12','99382c',.76,1.33)
  pop()
 path('M14 11 Q20 26 23 27 L14 29 M-11 36 Q-20 40 -18 51 M35 33 Q44 38 44 45 M-8 -31 Q12 -37 28 -32 M3 -26 Q14 -29 25 -26','ad442b',.78,1.3)
 push(14,41+2*smile,1,-5)
 path('M-22 0 Q3 12 24 -3 Q4 24 -22 0Z','99202a')
 path('M-10 7 Q0 7 11 8 Q2 15 -10 7Z','f4442a');pop();pop()
