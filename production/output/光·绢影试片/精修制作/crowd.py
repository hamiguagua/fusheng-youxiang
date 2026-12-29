# 纸面回头。按圆柱朝向投影眼、颊与口，转到侧面时另一半脸藏入头发。
def turnHead(t,x,y,k,r,Y=0,seed=0,hero=False,d=1):
 u=Y;ang=pi*(1-u)
 U(x+sin(ang)*d*10*k,y+sin(ang)*14*k,k,r+5*sin(ang)*d)
 h=(seed*13+5)%5
 hair=lin(-139,0,157,-136,'1b171a','0e0d10','201815')
 if h==1 and not hero:
  o(-51+65*cos(ang),-182,78,82,hair)
  bez(-101+65*cos(ang),-157,-157+65*cos(ang),-273,18,-298,4,-187,'b48247',.31,3)
 if hero:
  edge(BOB,hair,DARK,3.5)
 else:
  z=['M-169 11 Q-181 -187 17 -204 C172 -206 201 -27 123 138 L93 158 Q0 184 -99 155Z',
     'M-145 46 C-191 -54 -133 -193 -2 -191 C126 -199 193 -54 141 61 C140 198 125 155 99 264 L-121 254 Q-190 123 -145 46Z',
     'M-161 102 C-163 29 -205 1 -161 -83 Q-136 -177 -79 -170 Q-38 -222 21 -190 Q76 -207 121 -174 Q193 -136 168 -48 Q184 36 148 91 L114 156 L-120 160Z',
     'M-187 172 Q-221 73 -178 -80 C-146 -226 83 -249 142 -118 Q203 -31 174 64 L184 171 Q68 227 -187 172Z',
     'M-153 57 Q-206 -116 -94 -185 Q-59 -203 7 -188 Q123 -208 150 -113 Q177 -56 144 68 L106 154 Q0 180 -101 150Z'][h]
  edge(z,hair,'0a0b0f',3.5)
  for i in range(4):
   v=i*26
   bez(-158+v,-49,-144+v,-142,-41+v,-207,55+v,-146,'976a47',.28,2.23)
  if h==2:
   edge('M-182 -110 Q-138 -237 -16 -222 Q134 -225 183 -113 Q106 -90 -181 -91Z','2a2521','0e1013',4.3)
   p('M-168 -126 Q-3 -96 165 -126','b5874c',.57,4)
   o(-17,-219,16,13,'512824')
 if h==0 and not hero:
  for j in range(2):bez(47+14*j,-170,97+14*j,-148,107+15*j,-139,134+11*j,-87,'ac8155',.35,2)
 if hero:
  for i in range(24):
   v=i*17
   bez(-25,-244,-260+v,-208,-274+v,121,-172+i*13,158,'c18b4e',.12+.09*cos(i),1.64)
 if u>.1:
  U(0,0,d,0,1)
  c1=min(pi/2,ang+1.19);c0=min(pi/2,ang-1.19)
  if c0<c1-.013:
   # 投影各圈子的外轮廓
   left=[];right=[]
   for i in range(18):
    j=i/17;Y0=-95+296*j
    r1=1-.59*j**3.9-.095*E(.19,0,j)
    s0=1.17*(1-.71*j**5.3)
    left.append((151*r1*sin(min(pi/2,ang-s0))+sin(ang)*17*(.5-j),Y0))
    right.append((151*r1*sin(min(pi/2,ang+s0)),Y0))
   top=[(mix(right[0][0],left[0][0],i/14),-95-14*sin(i*pi/14)+6*sin(2*pi*i/14)) for i in range(1,14)]
   outline=s.Path.Polygon(left+right[::-1]+top,True)
   edge(outline,lin(-149,0,143,0,'c09363','f4d7a2','d3ac78'),'261515',2.8)
   clip(outline)
   for di in (-1,1):
    a=ang+di*.471
    if a<pi/2:
     xx=151*sin(a);b=cos(a)
     o(xx,1,7.6*b,14,'1b1214')
     bez(xx-33*b,-26,xx-12*b,-48,xx+13*b,-45,xx+35*b,-26,'2a1716',1,5)
    a=ang+di*.68
    if a<pi/2:o(148*sin(a),65,39*cos(a),31,'bb281a')
   if ang<1.91:
    U(126*sin(ang),121,max(.08,cos(ang)*.96),0,1)
    p('M-48 -12 Q1 32 47 -12 Q28 32 0 32 Q-27 32 -48 -12Z','af1f15');V()
   V()
  V()
 if hero:
  if u>.475:
   clip(BOB)
   b=E(.455,.996,u)
   U(122*(1-b),-19*(1-b),.38+.62*b,0,1)
   cr(-248,-299,530,296)
   p(BANGS,hair)
   if b>.13:crown(t,0)
   V();V();V()
  px=134*cos(pi*u)-117*sin(pi*u)
  if u<.32 or u>.54:
   v=1-E(.065,.32,u) if u<=.32 else E(.54,.93,u)
   clipPair(t,px,-139+18*sin(ang),max(.02,v),40*cos(ang),.5*F(t,52,.49))
 V()
def watcher(t,x,y,k,u,seed,hero=False,d=1):
 U(x,y,k)
 color=['243034','372625','222832','313531','41281e','2c3133','212032'][seed%7]
 edge('M-282 723 Q-272 359 -217 266 Q-183 238 -91 212 Q-86 207 -85 115 L87 115 L96 209 Q213 231 246 306 Q271 363 295 723Z',lin(-206,218,236,364,'0b111a','21403d' if hero else color,'12141a'),'0c0b10',3)
 p('M-195 269 Q-161 243 -79 241 M107 246 Q185 264 211 284 M-139 363 Q-125 407 -130 503','bb8e59',.27,2.51)
 edge('M-103 164 Q-7 188 99 148 L115 238 Q20 306 -115 223Z','1c2124','0d0e11',3.2)
 p('M-103 171 Q22 181 101 161','ab7547',.65,3.62)
 if hero:
  edge('M-114 181 Q-171 190 -160 275 Q-126 358 23 348 Q173 341 161 249 Q158 197 112 181 Q-8 244 -114 181Z',lin(-145,226,171,276,'602220','ab321e','77221c'),'351213',3.2)
  p('M-142 237 Q-13 348 145 233 M-153 262 Q-92 339 41 325','e7753e',.79,3.8)
  p('M-143 205 Q-92 289 121 239 Q-70 320 -143 205','53191a',.85)
  if u>.63:
   U(117,252,E(.62,.92,u))
   edge('M-6 29 Q-44 129 -57 248 L45 281 L17 5Z','90261c')
   edge('M-58 10 Q-35 -62 29 -27 Q64 -3 29 51 Q-8 41 -58 10Z','ab3b1e')
   p('M-41 8 Q0 -16 27 47 L9 28 L-32 11Z','471817');V()
 turnHead(t,0,0,1,(seed%7-3)*1.44+sin(t*1.46+seed)*.44*(1-u),u,seed,hero,d)
 V()
def rows(t,finish=False,lanterns=0,sel=0):
 for row,(ys,k,space,stagger) in enumerate([(606,.124,57,.5),(650,.171,76,0),(711,.238,103,.5),(801,.335,147,0),(941,.461,206,.5)]):
  if row>sel and sel>0:break
  for j in range(-7,8):
   i=89+21*row+j;dx=(j+stagger)*space
   hero=row==3 and j==0
   if abs(dx)>343:continue
   x=270+dx+5*sin(i*24.9);y=ys-abs(dx)*.187+8*cos(i*79)+2.4*sin(t*1.75+i)
   u=0
   if finish:
    start=46.84+row*.805+.41*sin(i*3.79)-.39*abs(dx/300)
    if hero:start=50.2
    u=S(start,start+1.71,t)
   watcher(t,x,y,k,u,i,hero,d=(-1 if dx>0 else 1))

   if lanterns and not hero and row<4 and (i%4 or row==0):
    m=E(6.66+row*.46+.44*sin(i*2.2),8.39+row*.55+.6*sin(i*2.2),t)
    if m<=0:continue
    h=334+65*(i%3)+77*sin(1.35*t+i*6.58)
    u=x+(191+41*sin(i+1.3*t))*k;v=y+k*(116-h*m)
    bez(x+97*k,y+358*k,u+114*k,y+210*k,u+42*k,v+149*k,u,v+34*k,'14141a',1,93*k)
    l(u,v+80*k,u,v+19*k,'e69b47',.81,7*k)
    firefly(t,u,v,k*.98,18*sin(t*1.5+i),m)
  if row==1 or row==2:
   fog(256,ys+87,394,140,'453327',.25)
def audience(t):
 z=2.04-.98*S(5.6,10.64,t)
 a=S(5.6,10.64,t)
 cam(274-8*a,447+30*a,z)
 stage(t)
 rows(t,False,1)
 V()
def reverse(t):
 cam(270+37*sin(1.27*(t-21)),710-42*E(21,26,t),2.14+.37*E(21,26,t))
 stage(t)
 rows(t,False,0,1)
 tint('17111a',.36)
 for j in range(5):
  x=78+99*j;y=647+6*cos(j*24)
  u=S(21+j*.43,22.9+j*.43,t) if j in [1,3] else 0
  watcher(t,x,y,.224,u,j+37,False,1 if j<2 else -1)
 for j in range(4):
  x=66+143*j;y=723+13*cos(j*7)
  u=S(22.59+.73*j,24.21+.73*j,t) if j==1 or j==2 else 0
  watcher(t,x,y,.31,u,j+54,False,-1 if j>1 else 1)
 V();motes(t,32,.49)
def turnAll(t):
 a=S(46.5,53.9,t)
 cam(270+3*sin(t),499+278*a,1.07+1.13*a)
 stage(t,True)
 rows(t,True,0,3)
 if a<.62:
  for i in [0,1]:
   watcher(t,4+529*i,917,.46,S(49.62+.4*i,51.3+.4*i,t),48+i,False,1-i*2)
 V()
 motes(t,61,.51)
 light(270,32,509,'d6924a',.18)
