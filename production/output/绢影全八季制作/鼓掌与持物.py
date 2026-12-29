"""拍手时掌根先合，四指依次落下。持物时拇指压前，余四指兜后。"""
def palmMeet(t,x=270,y=521,k=1,q=1,redness=0):
 push(x,y,k)
 #  --  预备，短暂的接触，手腕回弹  --
 close=1-(1-q)**1.53
 reach=max(0,min(1,(q-.71)/.29))
 for d in (1,-1):
  h=123.-97.4*close
  a=3.2-13*(1-close)-3.52*reach
  push(h*d,77+d*5+7*sin(t*2.08),1.455,d*a)
  c.scale(d,1)
  co=6 if I==0 else 5
  flatArm((153,480),(52,189),(1,1),72,21,co)
  # 位于掌侧的光源
  met='M-15 12 C-21 -8 -22 -39 -19 -71 Q-16 -90 -2 -94 Q20 -90 25 -68 C28 -41 25 -18 16 10Z'
  inked(met,rainbow(-21,-51,26,-54,'562b19','a2512c','e09c5f','f3bd87','c88a53','65301c'),'361c12',1.08)
  # 从短小指依次到食指，指节自然弯折
  for j,(dx,h0,wd) in enumerate([(15,124,11),(9,145,13),(-1,150,14),(-11,139,13)]):
   z=(1-close)*sin(t*6.1+.32*j)
   push(dx,-69,1.,(j-1.4)*(.84+1.36*(1-close))+1.17*z)
   c.scale(wd/14,(h0-69)/75)
   coord='M-6 0 Q-8 -19 -6 -33 Q-7 -51 -5 -68 Q-4 -77 2 -75 Q8 -75 8 -66 C9 -54 7 -52 8 -39 Q9 -29 7 -21 L7 9Z'
   path(coord,rainbow(-7,-10,8,-10,'78371e','bf7744','f0b775','d89053','78331a'))
   stroke(-6,-2,-8,-17,-6,-45,-5,-66,'512112',.77,.8)
   stroke(-5,-66,-5,-77,8,-82,8,-65,'4f2216',.96,.85)
   stroke(8,-65,9,-46,8,-19,7,-6,'753620',.77,.74)
   stroke(6,-51,7,-57,7,-67,4,-70,'ffd8a0',.73,.97)
   for yi in (-52,-33,-7):
    for m in [0,2.4]:stroke(-6,yi+m,-2,yi+m+2,2,yi+m-1,4,yi+m,'7a301a',.48,.62)
    stroke(-5,yi+3,-2,yi+6,2,yi+2,4,yi+4,'f7bc7f',.49,.52)
   path('M-4 -68 Q-3 -71 -1 -72 Q3 -74 5 -69 L4 -62 Q0 -59 -4 -61Z',rainbow(-4,-65,5,-65,'a95d39','e6a370','fbd194','bb764a'),.81)
   pop()
  c.save();c.clipPath(shape(met),doAntiAlias=True)
  path(met,rainbow(-19,-77,18,-28,('d9915a',0),('cb8347',.63),('ecad6a',.63),('6c341b',.25)),.67)
  for n in range(3):
   stroke(-20,-69+n*4,-7,-60+n*4,4,-56+n*3,25,-76+n*3,'703519',.58,.65)
  for n in range(2):
   stroke(-6+n*2,-16,-2,-21,10,-23,19,-36+n,'7a361d',.59,.81)
  if redness:
   path(met,rainbow(-15,-72,2,0,('d42c1a',.32),('bd2c17',.82),('a82a1a',.04)),redness*.86)
  c.restore()
  # 拇指绕虎口收拢
  thumb='M-16 -18 Q-21 -41 -14 -60 Q-11 -67 -10 -79 C-9 -91 -1 -91 2 -84 Q4 -78 3 -70 Q2 -60 12 -49 Q19 -34 13 -22Z'
  push(0,-1.9*reach,1,-1.5*reach)
  path(thumb,rainbow(-15,-75,10,-25,'6d3118','eca965','df9356','d18243','bc6734','a35428'))
  stroke(-15,-20,-23,-52,-12,-58,-10,-80,'623019',.8,1.07)
  stroke(-10,-80,-9,-93,4,-92,3,-78,'68321a',.9,.93)
  stroke(3,-78,0,-50,28,-42,10,-21,'713017',.81,.84)
  path('M-7 -83 Q-4 -87 0 -84 Q2 -79 -1 -73 Q-5 -71 -8 -74Z',rainbow(-9,-78,2,-78,'cc7043','ffd498','e99662'))
  for n in [-1,1.5]:stroke(-10,-64+n,-6,-64+n,-4,-61+n,2,-62+n,'773117',.63,.76)
  if redness:path(thumb,rainbow(0,-78,0,-20,('ff5440',.12),('be1d19',.58),('b12615',.33)),redness*.86)
  pop()
  for m in range(2):stroke(-16,-6+m*3,-10,-3+m*3,7,-6+m*3,19,-9+m*3,'661f12',.6,.64)
  piping(1,1,.61,-9,co)
  pop()
 pop()
def embraceX(x,y,k,draw,rot=0,grip=.88):
 push(x,y,k,rot)
 dist,h={421:(69,29),372:(92,29),511:(103,22),551:(101,33),601:(101,12),552:(111,25)}.get(N,(106,37))
 for d in [-1,1]:sheetHand(T0,dist*d,h,1.03,d,False,grip,Y>=3,True)
 draw()
 for d in [-1,1]:sheetHand(T0,dist*d,h,1.03,d,True,grip,Y>=3,True)
 pop()
def sheetHand(t,x,y,k,d,layer,force=.7,adult=False,extend=False):
 push(x,y,k);c.scale(d,1)
 tension=sat(force)
 adultFilm=Y>=3
 older=Y>=7
 if not layer:
  hand='M-48 5 C-51 -19 -26 -30 0 -34 Q29 -39 35 -10 Q44 6 34 39 L35 68 L-15 74 Q-18 46 -36 36Z'
  inked(hand,rainbow(-40,-22,35,45,'692f19','daa168','b66839','e09c63','8d4c2c'),'572616',1)
  # 手指在画外侧略微弯曲，最短的小指在下
  for i in (3,2,1,0):
   push(27+sin(2*t+i),-34+i*17,1-i*.047,6-i*5)
   c.scale(.98,1.11)
   knuckle(t,0,0,17,61+i-9*(i==3),0,tension,i)
   path('M-6 -8 C7 -11 12 2 4 8 Q1 10 -9 8Z',rainbow(0,-9,0,10,'884724','d08751','df955e','bb6d3e','7a311c'))
   stroke(-9,-8,7,-11,12,4,4,8,'582914',.69,1.02)
   stroke(-7,-5,-1,-6,3,-5,3,-1,'edb17e',.61,1.21)
   pop()
  if extend:
   cloth=(5 if I==1 else 6) if adult else (1 if I==1 else 0)
   flatArm((143,691),(72,303),(12,65),66,26,cloth)
   piping(12,53,.86,-11,cloth)
  else:piping(11,52,.86,-9,5 if adult else 1)
 else:
  push(2+3*(1-tension),6-.76*sin(t*2.23),1,5-9*tension)
  st='M12 39 Q4 32 -7 29 Q-18 25 -21 12 Q-24 3 -39 -8 Q-52 -21 -39 -29 Q-30 -35 -18 -26 L1 -14 Q15 -6 20 8 Q27 24 12 39Z'
  c.save();c.clipRect(s.Rect.MakeLTRB(-65,-52,0,45));edgeShade(st,1.8,3.26,.42);c.restore()
  path(st,rainbow(-36,-5,7,-32,'75381f','c97641','e7a168','eeb77b','a55f32','67321b'))
  path('M-5 30 Q-18 25 -21 12 Q-24 3 -39 -8 Q-52 -21 -39 -29 Q-30 -35 -18 -26 L1 -14 Q15 -6 20 8 Q22 14 20 21','532615',.93,1.03)
  path('M-9 11 Q0 7 16 2 Q21 8 18 25 Q14 41 11 43 Q-1 35 -8 31Z',rainbow(6,8,8,44,('e19a5e',.06),('da9155',.83),('c37c4a',.55),('ae572e',.26)))
  nail(-32,-17,14.26,16.37,-48,older,.85)
  for i in [0,2.4,4.3]:
   stroke(-22+i,0,-16+i,-1,-14+i,-6,-13+i,-9,'7a361b',.56,.74)
  for i in [0,3]:
   stroke(-6+i,21,0,19,1,14+i,6+i,17,'7c371d',.57,.7)
  if older:
   for j in range(7):
    a=sin(j*1.31);b=cos(j*1.98);ov(4+13*a,6+13*b,1+abs(a),1+abs(b),'62361a',.39)
  stroke(-43,-19,-46,-32,-29,-34,-17,-23,'ffda9c',.72,1.36)
  stroke(-14,-22,-8,-19,5,-11,11,-6,'ffd39b',.71,1.28)
  pop()
 pop()
