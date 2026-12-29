# 掌心骨骼。源图像素用于标记各指横截面、定位指根、近端和远端关节。
# 掌指关节、近侧指间关节、远侧指间关节分别累积屈伸角和纵深，再投影到摄影机。
phalanges=[
 [(607,172,254),(576,160,244),(544,149,228),(517,139,215),(467,130,196),(429,121,184),(396,117,178),(363,118,173),(339,117,167),(318,121,156),(310,127,148),(307,134,140)],
 [(590,269,356),(551,264,354),(529,259,345),(501,251,337),(444,237,323),(417,230,314),(395,228,309),(340,232,308),(283,238,307),(252,241,313),(213,251,319),(190,258,321),(173,262,320),(161,267,317),(149,277,309),(144,286,300),(143,290,296)],
 [(538,358,459),(516,362,451),(474,361,446),(423,356,443),(365,352,437),(339,353,439),(294,361,441),(230,371,446),(188,377,452),(132,391,458),(109,396,457),(93,402,453),(81,410,445),(76,417,438),(74,423,431)],
 [(547,477,574),(518,484,574),(478,492,580),(417,501,585),(388,505,592),(345,519,599),(287,538,612),(250,548,621),(221,559,626),(188,572,627),(171,582,623),(162,590,616),(159,597,608)],
 [(742,601,719),(714,606,728),(692,617,736),(680,633,741),(651,656,754),(603,682,773),(571,692,780),(544,704,791),(504,735,812),(483,758,822),(473,773,823),(466,789,817),(464,800,807)]]
mainPalm='M172 607 L249 590 Q258 592 267 582 L339 526 Q352 542 363 526 L450 515 Q470 534 484 517 L574 527 C577 574 589 651 612 688 L645 682 L733 703 Q718 770 684 819 Q662 850 642 878 C564 968 526 971 550 1189 Q620 1180 653 1356 L761 1774 L35 1774 L125 1517 Q182 1311 288 1250 C324 931 250 983 226 843 Q206 761 188 667 Q186 640 172 607Z'
# 袖口是斜裁面，两侧有袖边的实色轮廓
mainPalm=mainPalm.replace('Q620 1180 653 1356 L761 1774 L35 1774 L125 1517 Q182 1311 288 1250','Q586 1201 600 1248 Q650 1395 767 1760 L42 1760 Q111 1586 144 1449 Q155 1328 288 1250')
@cache(2)
def handMaterial(key):
 return pinShader(still(key+'.png').makeShader(s.TileMode.kClamp,s.TileMode.kClamp,linearSample))
@cache(64)
def triangles(N,W):
 return [z for j in range(N-1) for i in range(W-1) for h in [j*W+i] for z in (h,h+1,h+W,h+1,h+1+W,h+W)]
def mesh(positions,uv,colors,cells,material):
 verts=s.Vertices.MakeCopy(s.Vertices.kTriangles_VertexMode,positions,uv,colors,cells)
 c.drawVertices(verts,paint(material),s.BlendMode.kModulate)
def spreadFinger(t,j):
 rest=phalanges[j];thumb=j==4
 start=[15.94,15.75,15.63,15.79,15.69][j];end=[17.77,17.58,17.38,17.29,17.05][j]
 pull=S(start,end,t)
 curl=1-pull+.21*S(18.41+.09*j,20.97,t)
 # 四指及拇指各有不同的张开时间和外展角度
 az=radians(([8.4,3.1,-.2,-9.3,-7.4][j]*curl+.55*sin(2.32*t+.6*j)+[0,0,1,2,-.5][j]*F(t,end,.51)))
 ang0=radians([25,23,18,16,8][j]*curl+3)
 ang1=radians([26,28,28,25,11][j])*curl
 ang2=radians([12,12,15,15,8][j])*curl
 y0=rest[0][0];x0=(rest[0][1]+rest[0][2])*.5
 P=[];T=[];C=[];out1=[];out2=[]
 x,y,z=x0,y0,0.
 uu=radians(j*7-12)
 for i,(sy,sl,sr) in enumerate(rest):
  mid=(sr+sl)*.5;rad0=.5*(sr-sl)
  f=(y0-sy)/(y0-rest[-1][0])
  bend=ang0+ang1*E(.31,.54,f)+ang2*E(.64,.81,f)
  if i>0:
   vx=mid-lx;vy=sy-ly
   # 进深由骨段长度决定，指端屈曲时自然遮挡近端
   x+=vx*cos(az)-vy*sin(az)
   y+=(vy*cos(az)+vx*sin(az))*cos(bend)
   z+=-vy*sin(bend)
  for u in range(9):
   # 视线方向与自身遮挡由椭圆形横截面控制
   side=sin((u/8-.5)*pi)
   v=sqrt(max(0,1-side*side))
   rr=rad0*(1-.017*sin(f*pi))
   Z=z+rr*v*cos(bend)
   scale=1/(1-Z/4890.)
   ox=(x-x0+rr*side)*scale+x0
   oy=(y-y0+rr*v*sin(bend)*.39)*scale+y0
   P.append((ox,oy));T.append((mid+side*rad0,sy))
   shading=1-.31*abs(sin(bend))*(.41+.59*f)+.09*v*sin(f*pi)-.046*F(t,end+.5,.7)*side
   m=int(min(255,max(100,shading*255)))
   C.append(0xff000000|(m<<16)|(int(m*.988)<<8)|int(m*.975))
  lx=mid;ly=sy
  out1.append(P[-9]);out2.append(P[-1])
 mesh(P,T,C,triangles(len(rest),9),handMaterial('展掌'))
 rim=s.Path.Polygon(out1+out2[::-1],False)
 p(rim,'461f13',.88,1.83)
 curve=s.Path.Polygon(out1,False)
 p(curve,'fcb950',.78,2.3)
 p(curve,'fff2be',.48,.83)
 for v in (.26,.39,.54):
  xx=round(v*len(out1));x1,y1=out1[xx];x2,y2=out2[xx]
  if j!=4 and abs(y1-y2)<4:
   bez(x1+6,y1,(x1+x2)*.5,y1-5,(x1+x2)*.5,y2+8,x2-9,y2,'bc623c',.26,1.51)
 return s.Path.Polygon(out1+out2[::-1],True)
def handSkin(t):
 clip(mainPalm);source('展掌')
 fog(520,859,230,263,'8a3e21',.21)
 V()
 paths=[path(mainPalm)]
 for i in [0,1,2,3,4]:paths.append(spreadFinger(t,i))
 # 关节的掌面阴影，随着手指松开而收短
 for i,(x,y) in enumerate([(221,609),(311,548),(412,526),(534,528)]):
  a=1-S(15.66+i*.08,17.53,t)
  fog(x,y+11,54,56+42*a,'793d21',.38*a)
 p('M189 656 Q206 764 226 843 Q243 917 270 949 M540 1081 Q543 1005 572 968','682711',.49,1.74)
 p('M193 662 L213 763 M235 854 L264 924','ffd686',.71,2.19)
 # 纸纹只向指尖走，不跨越指缝或衣物。
 q=E(16.85,20.44,t)
 if q>.015:
  w=1388-1622*q
  mixpath=s.Path()
  for part in paths:mixpath.addPath(part)
  mixpath.setFillType(s.PathFillType.kWinding)
  clip(mixpath)
  clip('M30 -160 L951 -140 L965 1334 L549 1186 Q455 1152 277 1255 L-48 1380Z')
  shape=movingRag(t,w,.275,13,916,440,1.18)
  p(shape,'633015',.46,10);p(shape,'ffe7bc',.97,6.2)
  clip(shape)
  rect(0,0,951,1370,paperPaint(1.25))
  # 纸纹下还留着淡淡的掌纹
  for j in range(30):
   y=206+j*32
   bez(99,y,298,y-50*sin(j),579,y+70*cos(j),812,y+130,'976739',.24,1.71)
   bez(98,y-2,298,y-3-50*sin(j),579,y-3+70*cos(j),811,y+129,'fff9cb',.34,1.66)
  fog(617,928,246,337,'883b1a',.36)
  fog(214,577,91,523,'ffd47c',.54)
  p('M218 742 Q381 646 456 593 M335 780 Q423 657 561 633 M454 924 Q420 727 533 652 M295 1021 Q394 979 499 982','9a622d',.24,2.35)
  V()
  tassels(t,413,w,.275,132,1.39)
  V();V()
 return paths
def spill(t):
 a=S(15.56,17.49,t);v=E(17.68,20.89,t)
 cam(268,440-24*v,1.29-.21*v)
 stage(t)
 tint('0a0d16',.43)
 V()
 for i in range(18):
  x=(i*81.3+16*sin(t*1.28+i))%574-11;y=877-((t*73+i*131)%719)
  driftLeaf(t+i,x,y,.102+.064*sin(i),32*sin(t+i),.8,True)
 x=263+11*sin(t*2)-13*a-17*v
 y=617-89*a+124*v+6*sin(2.41*t)
 k=.506+.011*a-.048*v
 tilt=-14.2+8.9*a+5.6*v+1.95*sin(2.24*t)
 U(x,y,k,tilt);c.translate(-426,-723)
 handSkin(t)
 u=E(16.34,20.34,t)
 lightspot(456,627-318*u,658,.67*(1-u))
 screen(401,399,239,421,'f29826',.24*(1-u))
 V()
 X=x+(272-x)*u+49*sin(u*pi*2)*sin(pi*u)
 Y=(y-41)*(1-u)+323*u-206*sin(pi*u)
 driftLeaf(t,X,Y,1.72-1.62*u,17+u*216,1-E(19.91,20.44,t),True)
 if 16.43<t<20.68:
  for j in range(88):
   g=(j*.733+t*.913)%1
   w=7+54*g
   o(X+w*sin(j*13.27+g*3),Y+g*(96+73*v),1.11+.66*cos(j*7),1.74+.69*sin(j*5),'ffd778',sin(g*pi)*W(t,16.8,20.39,.18))
 flecks(t,84,.57)
