# 肩、腰、提腕与水袖悬链。颜料铺在曲面上，以各自的纵深、重量与滞后运动。
@cache(10)
def blackGround(name):
 rt=s.RuntimeEffect.MakeForShader("""uniform shader art;
 half4 main(float2 uv) {
  half4 p=art.eval(uv);
  half a=smoothstep(0.008,0.11,max(max(p.r,p.g),p.b));
  return half4(p.rgb*a,a);
 }""")
 b=s.RuntimeShaderBuilder(rt)
 b.setChild('art',handMaterial(name))
 return pinShader(b.makeShader())
def cutout(name,section=None):
 if section:clip(section)
 rect(0,0,1024,1536,blackGround(name))
 if section:V()
def armAngle(t,d):
 return 1.4+25.1*sin(1.633*t+d*.92)+15.2*sin(.749*t+1.14*d)-4*F(t,6.78,.47)
def cloth(t,d,base):
 # 以袖口方向给初速度，波峰相继传至绸缎末端，中心线由弧长积分得出
 roll=radians(base)
 x=140;y=408
 wrist=(410,457)
 X=410+(x-410)*cos(roll)-(y-457)*sin(roll)
 Y=457+(x-410)*sin(roll)+(y-457)*cos(roll)
 P=[];T=[];C=[];width=13
 nx,ny=X-22,Y+3
 for i in range(34):
  u=i/33
  delay=t-.99*u
  rate=armAngle(delay+.019,d)-armAngle(delay-.019,d)
  a=radians(5*sin(6.18*delay+d)+16*sin(2.62*delay+1.12*d)+rate*15.4+10*u*cos(t*3.1-8*u))
  a*=.43+.57*u
  if i:
   ln=25.68+1.7*cos(3*t+d)
   nx+=sin(a)*ln
   ny+=cos(a)*ln
  spread=(61+11*sin(5*u+t*1.1))*min(1,1.24-.76*E(.77,1,u))
  for j in range(width):
   r=j/(width-1)
   v=(2*r-1)
   fold=sin(r*18.2+u*3.41-t*1.32)
   px=nx+v*spread*cos(a)+fold*3+34*u*u
   py=ny-v*spread*sin(a)+7*cos(r*9+2*u)+u**5*(79*r)
   P.append((px,py))
   T.append((77+56*r+19*u,463+713*u+8*cos(r*3)))
   w=.87+.063*fold+.03*sin(3.61*t-u*5)+.058*cos(r*33+3*u)
   C.append(0xff000000|(int(255*w)<<16)|(int(251*w)<<8)|int(252*w))
 mesh(P,T,C,triangles(34,width),handMaterial('戏台人'))
 p(s.Path.Polygon(P[::width],False),'fff1a9',.94,2.4)
 p(s.Path.Polygon(P[width-1::width],False),'b57335',1,3)
 for j in [1,3,7,10]:
  p(s.Path.Polygon(P[j::width],False),'fff7d3' if j%3 else '713318',.52,2.3)
def opera(t,x=270,y=592,k=1):
 g=t-5.5;a=sin(g*1.58)
 U(x+3*sin(g*1.05),y,k*.176)
 c.translate(-512,-1501)
 fog(517,1495,467,69,'241314',.83)
 fog(502,1497,260,35,'100f12',.89)
 # 落脚处为根骨，气息和水袖按不同相位传至腰与肩
 cutout('戏台人','M313 1320 L701 1320 L694 1530 L310 1530Z')
 pivot(507,1331,2.56*a)
 cutout('戏台人','M402 583 L620 583 L743 1407 L264 1406Z')
 pivot(513,589,2.94*sin(g*1.58-.4))
 for d in [-1,1]:
  if d>0:U(1024,0,-1,0,1)
  else:U()
  angle=armAngle(t,d)
  cloth(t,d,angle)
  pivot(410,457,angle)
  cutout('戏台人','M98 401 L384 338 L448 350 L442 499 L329 650 L186 705 L175 695 L139 501 L92 459Z')
  # 金丝回折处的绣线
  bez(138,405,151,464,181,583,171,698,'ffdc86',.82,3)
  V();V()
 cutout('戏台人','M386 368 Q441 348 468 303 L552 279 L651 388 L620 566 L641 629 L380 633 L405 541Z')
 pivot(512,298,-7.8*sin(1.587*g+.77)-3.37*sin(g*.86))
 cutout('戏台人','M291 0 L719 0 L711 339 L546 294 L479 304 L361 350 L306 336Z')
 for d in [-1,1]:
  for j in [0,1]:
   xx=510+d*(98+29*j);yy=206+20*j
   u=xx+9*sin(t*5.3+1.2*j)
   bez(xx,yy,xx+4,yy+38,u,303,u,343,'f4c35f',1,3.45)
   o(u,343,5,11,'f9c358')
  gleam(512+93*d,111,.45+.44*cos(t*3+d),32)
 V();V();V();V()
def quietStage(t):
 g=S(5.53,8.72,t)
 cam(268+cos(t*1.21)*3,429+15*g,2.55-.86*g)
 stage(t)
 lightspot(269,366,160,.19)
 V()
 fog(260,1028,485,306,'0c0b0e',.66)
 flecks(t,57,.43)
BACKBOB='M253 1104 Q271 1005 315 893 C373 761 551 772 602 904 Q632 954 647 1067 C707 1163 625 1246 511 1222 L379 1221 Q220 1240 253 1104Z'
def benches(t):
 a=E(8.42,11.05,t)
 layout('面向戏台',470+4*cos(t),769+39*a,1.34-.277*a)
 source('面向戏台')
 # 楼上灯火与台下的手灯不同步
 opera(t,469,731,.496)
 for j,(x,y) in enumerate([(122,417),(822,423),(184,469),(760,471),(127,606),(817,604)]):
  lightspot(x,y,112,.34+.18*sin(t*3.61+2*j))
 # 前排听众持灯，抬手有先后。举灯的剪影被头肩遮挡。
 for row in range(3):
  for j in range(14):
   seed=row*16+j
   x=j*72+17*sin(seed*94.52)+row*22+8*sin(t*3.73+j)
   if row and 262<x<656:continue
   if row==0 and 424<x<493:continue
   m=E(8.26+.29*row+.34*sin(seed*2.93),9.46+.34*row+.35*cos(1.4*seed),t)
   if m<=.025:continue
   y=772+row*68-85*m-36*m*(1+sin(j+t*1.8+row))
   k=.162+row*.058
   if y>768 and row==0:continue
   l(x,y,x+10,y+95,'482b16',.95,2.45)
   bez(x+23,y+112,x+19,y+104,x+11,y+91,x+3,y+49,'23170f',m,10+row*4)
   o(x+3,y+41,5+row*.95,11,'7a4620',m)
   driftLeaf(t+seed,x,y,k,29*sin(t*1.42+seed*.91),m,True)
 clip(BACKBOB);source("面向戏台");V()
 lightspot(471,619,211,.16)
 screen(482,840,275,105,'f5ae37',.19*m)
 V()
 flecks(t,58,.56)
def marchChild(t,x,y,k):
 # 每条腿独立摆动。落地先压低重心，斗篷和书包再回摆。
 phase=(t-41.03)*pi/.66
 slow=E(43.96,43.38,t)
 swing=cos(phase)*slow;lift=sin(phase)*slow
 U(x+2.2*lift,y,k*.389)
 c.translate(-511,-1497)
 for d in (1,-1):
  U(522+87*d+12*swing*d,1493-49*(1-d*swing)-90*max(0,lift*d),1.02+.044*d*swing,d*3.8*lift)
  c.translate(-419,-1497)
  cutout('雨衣','M310 1058 L463 1060 L492 1172 L495 1260 L475 1326 L489 1514 L348 1506 L326 1294Z')
  V()
 U(0,12*cos(2*phase)*slow-21*abs(lift))
 pivot(510,881,2.23*lift)
 cutout('雨衣','M59 280 L968 281 L977 1056 L675 1133 L595 1122 L546 1105 L503 1110 L468 1101 L449 1089 L393 1083 L348 1097 L306 1135 L67 1100Z')
 pivot(511,351,-2.19*swing)
 cutout('雨衣','M263 0 L759 0 L759 385 L550 363 L519 387 L371 367 L268 333Z')
 V();V();V();V()
def childDoor(t):
 entrance(t)
 if 40.63<t<43.93:
  screen(262,613,108,319,'a3bdd0',.063+.013*cos(t*3.23))
young=marchChild
Seats=[
 (87,871,45,50,1,-7),(245,857,36,41,1,5),(204,990,51,56,1,-6),(70,831,24,31,1,-9),(157,817,25,33,1,10),(127,766,18,25,1,-7),
 (317,818,27,34,1,8),(211,782,22,28,1,-14),(29,789,23,26,1,10),(102,789,20,24,1,-4),(272,769,21,26,1,12),
 (707,876,43,46,-1,12),(841,876,41,36,-1,9),(841,1024,54,64,-1,9),(755,1098,47,52,-1,6),(766,801,28,34,-1,-7),
 (668,783,23,30,-1,-7),(612,803,24,30,-1,4),(702,776,20,27,-1,5),(879,767,19,23,-1,-13),(820,758,17,21,-1,8),
 (628,751,16,20,-1,-4),(915,790,23,31,-1,6),(363,772,19,25,1,3),(446,776,20,25,1,-9),(508,766,21,28,-1,8),(557,787,23,25,-1,-5),
 (390,749,14,18,1,9),(321,754,15,18,1,-7),(572,754,16,19,-1,-11),(470,749,13,18,1,5)]
def shell(t,x,y,w,h,d,tilt,m,seed):
 if m<.066:return
 # 遮挡由背向转为半侧，最远处的脸颊在越过侧面前不可见。
 bend=(1-m)*2.86+.305+.06*sin(seed*71)
 v=E(.082,.375,m)
 if bend>2.79:return
 U(x+d*w*(.032+.071*sin(bend)),y+h*(.113-.075*sin(bend)),d*w*.0102,tilt*(.4+.6*m),h*.0106)
 # 原本帽子下的鬓角和小髻
 fog(0,-2,102,116,'160e0e',.51*v)
 start=[];finish=[]
 for j in range(31):
  f=j/30
  hh=-78+166*f
  half=1.141-.29*E(.23,0,f)-.92*E(.72,1,f)
  r=85-18*E(.31,0,f)-31*E(.52,1,f)
  a=min(pi/2,bend-half);b=min(pi/2,bend+half)
  start.append((r*sin(a),hh));finish.append((r*sin(b),hh))
 # 下颌弧线和额头
 bottom=[(mix(start[-1][0],finish[-1][0],i/10),88+6*sin(i*pi/10)) for i in range(1,10)]
 top=[(mix(finish[0][0],start[0][0],i/10),-78-16*sin(i*pi/10)+3*sin((i/10)*pi*2+seed)) for i in range(1,10)]
 cur=s.Path.Polygon(start+bottom+finish[::-1]+top,True)
 p(cur,'381913',1,2.1)
 p(cur,paperPaint(.48))
 clip(cur)
 rect(-118,-98,241,222,lin(-76,0,82,0,'301514','803b15','c9863a','633010'),.59)
 fog(-30,-26,164,149,'ffd795',.06)
 for sd in [-1,1]:
  ang=bend+.466*sd
  if ang<pi/2:
   xx=82*sin(ang);b=cos(ang)
   o(xx,-13,6.98*b,10.85,'271410')
   bez(xx-24*b,-36,xx-9*b,-52,xx+14*b,-52,xx+25*b,-37,'3a2017',.94,3.07)
  ang=bend+.694*sd
  if ang<pi/2:o(78*sin(ang),26,17.15*cos(ang),14.7,'a52e16',.93)
 if bend<pi*.549:
  U(59*sin(bend),50,max(.022,cos(bend)),0,1)
  inkSmile(0,1,.516);V()
 p(cur,'783710',.29,7)
 V()
 # 发际留在脑后，金色细线沿耳边向上
 if m>.26:
  zz=sin(bend)
  r=1-E(.27,.82,m)
  for i in range(4):
   bez(-63+45*zz+i*4,-64,-78+zz*63,-28,-77+zz*71,19,-46+zz*64,54+i*6,'2b160e',.72*r,1.86)
 V()
def settling(t):
 for i,(x,y) in enumerate([(124,419),(819,422),(183,468),(762,469),(124,601),(819,609)]):
  lightspot(x,y,106,.21+.1*cos(t*3.49+i))
 lightspot(472,589,105,.21+.09*sin(t*2))
def askance(t):
 left=t<23.63
 a=E(21,23.64,t) if left else E(23.61,26.01,t)
 X=220-41*a if left else 741+13*a
 Y=795+69*a if left else 820+28*a
 z=2.41+.29*a if left else 2.66-.081*a
 layout('面向戏台',X,Y,z)
 source('面向戏台')
 settling(t)
 opera(t,469,731,.487)
 for i,u in enumerate(Seats):
  if left:
   start={1:20.77,4:21.23,0:21.92,7:22.47,2:22.39}.get(i,50)
  else:
   start={16:23.10,11:23.18,12:23.82,15:24.2,13:24.56,17:23.69,18:23.84}.get(i,50)
  if start<t:shell(t,*u,S(start,start+1.27,t),i)
 if not left:
  clip('M759 822 Q828 863 912 830 L929 814 L894 758 L795 738Z');source('面向戏台');V()
 clip(BACKBOB);source('面向戏台');V()
 rect(0,390,941,965,lin(300,462,311,1260,'1a1010',('1a0f14',0),'170c14'),.26)
 V()
 flecks(t,49,.53)
def rowsOfEyes(t):
 a=S(46.5,50.35,t)
 layout('面向戏台',471+2*cos(t),886-58*a,1.343-.272*a)
 source('面向戏台')
 settling(t)
 for i,u in enumerate(Seats):
  x,y,w,h,d,r=u
  b=46.455+(y-730)*.006+.407*sin(i*27.336)
  shell(t,*u,S(b,b+1.19,t),i)
 clip(BACKBOB);source('面向戏台');V()
 lightspot(344,881,177,.36)
 V()
 flecks(t,61,.44)
def finale(t):
 if t<50.18:rowsOfEyes(t);return
 if t<52.0333:porcelainTurn(t);return
 a=E(52.033,54.94,t)
 layout('回首',449+13*a,952-98*a,1.227-.172*a)
 source('回首')
 settling(t)
 V()
 flecks(t,91,.61)
# 纸面以有弧度的面具壳投影到实际场景，转身时只画镜头可见的一面。
porcelain=[(872,489,583,475,180),(907,427,609,472,186),(942,421,618,475,178),(969,414,621,475,170),(1013,401,622,473,166),(1054,396,625,474,165),(1094,397,623,479,154),(1119,400,616,479,148),(1136,407,610,486,144),(1158,420,603,493,135),(1187,453,583,509,105),(1211,505,561,524,74),(1221,532,553,531,38),(1224,543,548,539,16)]
def porcelainTurn(t):
 a=S(50.13,52.0,t)
 ang=2.461*(1-a)
 layout('回首',457+28*a,1032-26*a,1.939-.194*a)
 source('回首')
 # 颈后线、侧轮廓、轮廓光与独立转动的发丝
 pivot(460,1203,.16*(1-a)-.63*sin(pi*a))
 hair='M318 929 Q365 815 475 812 Q623 805 640 1032 Q676 1199 539 1225 Q468 1204 423 1165 C348 1172 303 1131 318 929Z'
 p(hair,lin(351,989,651,1041,'1d120e','100c0c','1c100e'))
 clip(hair)
 # 深色发髻纹理，随摆头转过轮廓光
 src=s.Rect.MakeLTRB(325,858,549,1203)
 dest=s.Rect.MakeLTRB(298,793,680,1231)
 c.drawImageRect(still('面向戏台.png'),src,dest,linearSample,paint('ffffff',.92))
 for j in range(99):
  v=(j*79.35)%310
  bez(412+v*.28,808,373+v,891,336+v+29*sin(ang),1044,427+v*.5,1232+23*cos(j),'e79542' if j%3==0 else '664125',.087+.084*sin(j*318.2),.67+abs(sin(j)))
 V()
 if a<.36:
  g=E(.046,.356,a)
  U(576+61*g,927+8*g,max(.001,1-g),9*g,1)
  clipPair(t,0,0,1,36);V()
 # 横向剖面决定不同高度的额头宽度、下颌和下巴半径，隐藏远侧。
 P=[];T=[];C=[]
 for y,lo,hi,ox,r in porcelain:
  for i in range(27):
   u=i/26;X=lo+(hi-lo)*u
   th=asin(max(-.999,min(.999,(X-ox)/r)))
   v=min(pi*.5,th+ang)
   px=ox+sin(v)*r
   yy=y+sin(ang)*(3+5*sin(u*pi))
   P.append((px,yy));T.append((X,y))
   lum=1-.265*min(1,ang*.84)*abs(sin(v))**2
   C.append(0xff000000|int(255*lum)*65793)
 mesh(P,T,C,triangles(len(porcelain),27),handMaterial('回首'))
 # 两枚发卡随着头转过来
 g=E(.52,.874,a)
 if g>0:
  U(343+51*g,912-2*g,g,0,1)
  clipPair(t,0,0,1,34,.36*F(t,51.74,.17));V()
 if a>.45:
  f=E(.46,.99,a)
  for j in range(14):
   x0=583-175*f+1.7*j
   bez(x0+53,890,x0+16,955,x0-43+1.4*j,1078,x0-16+j,1133+19*sin(j),'211310',.71*f,1.11)
 tinyhair(t,[(316,943,282,1016,236,1166,298,1189),(584,851,675,943,672,1107,645,1153)],.65)
 V()
 lightspot(307,916,141,.17+.15*cos(3.44*t))
 V();flecks(t,43,.38)
