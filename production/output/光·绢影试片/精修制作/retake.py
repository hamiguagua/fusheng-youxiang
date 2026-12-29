# 《光》回眸。戏台、前后排、镜位都在同一个空间。角度以回首的定妆时刻为零度。
# 分层：舞台、观众、旋转的肩带、转头的头颈、滞后的发梢、纸面、前景。
bobBase='M199 1100 C192 1176 239 1217 338 1225 Q374 1228 412 1202 L491 1237 L538 1225 C638 1236 686 1200 666 1071 Q651 917 598 856 Q567 802 513 790 C439 745 319 788 276 897 Q250 958 235 1014Z'
bodyBase='M121 1520 Q169 1411 211 1375 Q226 1353 248 1341 Q244 1306 280 1283 L290 1233 Q305 1222 321 1220 L327 1202 L380 1177 L413 1014 L527 1047 L518 1217 L512 1268 L554 1306 L557 1320 Q633 1353 649 1493 L664 1542 L505 1630 L298 1640 L214 1544Z'
she='M133 1503 Q150 1421 190 1381 L245 1342 C245 1307 256 1304 282 1283 Q287 1244 324 1232 L329 1208 Q363 1197 388 1201 L380 1174 L524 1173 L505 1251 L510 1281 Q547 1299 550 1321 Q606 1338 619 1400 L632 1471 L660 1546 L527 1656 L306 1642 L245 1555Z'
def mono(y):return 0xff000000+int(sat(y)*255)*65793
def housePlate(t):
 source('回首')
 audienceTurn(t)
 # 头肩下方的暗座。只在回头时透出靠背两端。
 for a in (bobBase,bodyBase):
  p(a,'150f0c',1,11)
  clip(a)
  rect(97,716,668,951,lin(416,751,380,1551,'281a10','110e0d','100e0e'))
  for xx,yy,rr in [(258,988,55),(364,832,47),(450,827,42),(562,833,52),(626,920,64),(300,1154,78),(580,1091,72),(622,1408,93),(207,1395,116)]:
   o(xx,yy+rr,rr*1.7,rr*1.34,'140f0e')
   o(xx,yy,rr,rr*1.13,rad(xx+rr*.39,yy,rr*1.41,'151211','161210','1d1510','5e3517'))
   bez(xx-rr,yy,xx-rr,yy-rr*.7,xx-rr*.36,yy-rr*1.3,xx+rr*.088,yy-rr*1.104,'b8742f',.49,1.48)
  V()
 settling(t)
 rim=E(46.46,48.85,t)
 rect(-22,702,1019,773,lin(30,704,42,1106,('0f090b',0),'0f090b','0e090c'),.56*(1-rim))
def shoulders(t,a):
 # 肩膀先带出重量，红围巾和近侧衣领都固定在锁骨。
 w=1-a
 pivot(405,1438,-1.13*w+.18*sin(t*2))
 U(399+31*w,1272+11*w+.87*breath(t),1+.18*w,0,1)
 c.translate(-399,-1272)
 clip(she);source('回首');V()
 # 颈部和衣领分离。头先转，颈筋后跟。
 neck='M384 1196 L376 1086 L536 1094 L522 1174 Q515 1213 502 1248 Q476 1204 384 1196Z'
 p(neck,lin(398,1202,511,1169,'c27e42','95552d','713613','452511'))
 clip(neck)
 source('回首',.64)
 rect(366,1036,173,180,lin(410,1172,397,1200,'23120c',('612912',0)))
 V()
 V();V()
# 纵向剖面，发束沿头模的圆周和变截面移动。沿剪影的金线由背后的台灯照亮。
# 原画中后脑的纹理采样范围与侧面的亮线独立，鬓发留有跟随时间。
hairRows=[(776,444,1,799,463,1),(777,444,17,801,463,14),(780,444,37,802,463,26),(789,444,63,808,462,51),(803,446,92,816,461,73),(823,447,122,837,460,105),(850,447,148,862,460,129),(887,448,173,897,460,148),(931,448,188,935,460,162),(977,448,199,979,460,173),(1029,443,213,1030,459,185),(1083,437,226,1084,459,202),(1128,436,229,1128,459,204),(1164,434,216,1164,459,198),(1186,433,195,1186,459,179),(1200,430,170,1200,459,163),(1210,429,131,1210,459,132),(1216,429,87,1213,459,105),(1218,428,1,1215,459,63)]
@cache(2)
def bobSurface():
 n=73
 yy=np.concatenate((np.linspace(776,812,26,endpoint=False),np.linspace(812,1184,102,endpoint=False),np.linspace(1184,1218,32)))[:,None]
 from scipy.interpolate import PchipInterpolator
 row=np.asarray(hairRows);R=PchipInterpolator(row[:,0],row[:,1:])(yy[:,0])
 x0,r,ty,tx,tr=[i[:,None] for i in R.T]
 theta=np.linspace(-pi/2,pi/2,n)[None,:]
 return n,yy,x0,r,ty,tx,tr,theta
def bob(t,a,angle,lag):
 n,yy,cx,r,ty,tx,tr,theta=bobSurface()
 hh=np.clip((yy-899)/319,0,1)
 q=np.sin(theta)
 dip=hh**2.6
 sway=lag*dip
 xx=cx+(1-a)*10+(r*(1-.053*(1-a))) * q + sway - 17*sin(pi*a)*hh
 y=yy+0*q+dip*(4*(1-a)-34*a*np.exp(-((q+.06)/.39)**2)-.15*lag*q-14*(q-.07)**2) + 3*np.sin(17*theta+angle)*dip**2
 # 柱面 UV 环绕。高光留在背光一侧，金卡另画，禁止在头发上留下重影。
 fold=theta-angle*.86+np.clip(lag*.006,-.22,.22)*hh
 u=tx+tr*(.486*q+.035*np.sin(4.55*fold+hh*2.35)+.523*(a-.5)-.059)
 u=530+np.minimum(0,u-530)+29*np.tanh(np.maximum(0,u-530)/29)
 u+=.45*np.sin(17*theta+yy*.014)
 v=861+(ty-799)*.802+np.cos(3.3*fold)*np.sin(hh*pi)*7
 X=np.stack([xx,y],-1).reshape(-1,2)
 UV=np.stack([u,v],-1).reshape(-1,2)
 luma=(.891+.064*np.sin(5.74*fold+hh*3)+.031*np.sin(19*theta)+.046*np.cos(32*fold))*np.ones_like(y)
 C=(0xff000000+np.uint32(np.clip(luma,0,1)*255)*65793).flatten().tolist()
 mesh(list(map(tuple,X.tolist())),list(map(tuple,UV.tolist())),C,triangles(len(yy),n),handMaterial('面向戏台'))
 silhouette=s.Path.Polygon(list(map(tuple,X[::n].tolist()+X[n-1::n][::-1].tolist())),True)
 clip(silhouette)
 # 绢丝边缘。左后方长明灯的反射随转身掠过发顶、移到发尾。
 for k in [0,2,4,7,10,14,19,24,30,37]:
  xx0=xx[:,0]+k*np.sqrt(np.maximum(0.,r[:,0]/220))
  pts=np.column_stack((xx0,y[:,0]+k*.35))
  p(s.Path.Polygon(list(map(tuple,pts[:-3].tolist())),False),'f09532',.58*exp(-k/13),3.53+.27*k)
 for j in range(129):
  th=theta[0,0]+j*.023
  arc=th+.07*sin(j*2.49)+.058*np.sin(yy[:,0]*.033+j*.17+angle*.85)-.084*a
  x=cx[:,0]+10*(1-a)+sway[:,0]+r[:,0]*(1-.053*(1-a))*np.sin(arc) - 17*sin(pi*a)*hh[:,0]
  y0=yy[:,0]+4.24*sin(31*j)+2.9+dip[:,0]*(5*(1-a)-3)
  coords=np.column_stack([x,y0])
  p(s.Path.Polygon(list(map(tuple,coords.tolist())),False),'ffb748' if j%5 else '31150d',(.12+.82*exp(-.093*j))*(.35+.46*abs(sin(j*21.52))),.63+.62*sin(j)**2)
 V()
 p(s.Path.Polygon(list(map(tuple,X[::n][:-5].tolist())),False),'ec942d',.84,1.21)
 # 发梢逐层蜷入，末端落在领口上方。
 for j in range(104):
  v=(j*47.7)%1.57
  yy0=1083+56*sin(j*313.)**2
  R=int(np.searchsorted(yy[:,0],yy0))
  i=int(v/1.57*n*.472)
  x1=xx[R,i]+3*cos(17.81*j)
  x2=xx[-18,i]+13+5.7*sin(j*.32)+29*v
  y2=y[-14,i]+4.3*sin(3.21*j)+3+6*sin(v*1.7)
  sp=.55+.42*cos(128*j)
  bez(x1,yy0,x1-26+sin(j*.7)*8,1152,x1+11+20*v,y2-3,x2,y2,'e4963c' if j%4 else '1e130d',sp*(.05+.74*exp(-v*4.2)),.51+.91*sp)
 # 从耳后到下巴的远侧发卷。此层贴着头骨，在纸面之后。
 rim=sin(pi*sat(a))**1.9
 if rim>.001:
  col=lin(510,1010,638,1170,'211710','18110e','170e0b','110d0e')
  hair=s.Path().moveTo(490,938).cubicTo(642,938,646,1079,630+4*rim,1141).cubicTo(618,1211,580,1225,495,1184).close()
  clip('M582 1013 Q644 1049 696 1098 L695 1257 L509 1231 L511 1167 Q582 1129 582 1013Z')
  p(hair,col,rim*.17);V()
  for j in range(50):
   u=j/50;ch=3.7*sin(j*11)
   bez(568-u*53,958,624-27*u,1041,690-107*u,1194+ch,527-16*u,1208-47*u+ch,'d48134' if j%3 else '100909',(.05+.05*sin(39*j))*rim,1.27)
 return xx,y

# 额头、弯曲的纸壳、耳廓、下颌和翘起的纸下巴。
# 各行分别有自己的弧心和半径，切线以外的部分由头骨遮挡。
faceRings=[
 (824,481,528,444,118,-1),(838,460,555,444,131,-3),(859,448,574,447,149,-3),
 (882,444,597,450,161,-1),(908,441,607,449,172,0),(927,438,616,447,178,0),(946,423,619,447,179,0),
 (969,386,629,446,186,1),(998,369,629,446,187,1),(1020,353,631,445,187,3),
 (1047,341,632,445,188,4),(1062,338,632,445,188,6),(1073,337,632,445,188,8),
 (1083,338,632,445,188,7),(1098,345,630,445,186,4),(1115,358,627,445,183,3),
 (1125,369,622,449,174,8),(1134,385,618,454,165,19),(1138,402,614,459,156,26),
 (1148,408,609,467,146,31),(1158,417,604,474,137,37),(1172,431,594,484,122,48),
 (1187,450,583,498,103,63),(1199,476,573,512,83,81),(1211,502,561,525,63,96),
 (1217,517,555,535,39,113),(1221,530,551,541,26,124),(1223,539,547,543,10,136)]
@cache(1)
def paperGrid():
 from scipy.interpolate import PchipInterpolator
 R=np.asarray(faceRings);ys=np.arange(824.,1223.1,2.7)
 ys=np.append(ys,1223.)
 L=PchipInterpolator(R[:,0],R[:,1:])(ys)
 lo,hi,cx,r,depth=[x[:,None] for x in L.T]
 n=53
 tx=lo+(hi-lo)*np.linspace(0,1,n)[None,:]
 ph=np.arcsin(np.clip((tx-cx)/r,-.9999,.9999))
 ty=ys[:,None]+np.zeros_like(ph)
 return n,tx,ty,cx,r,depth,ph
def maskLife(t,a,angle):
 n,tx,ty,cx,r,depth,ph=paperGrid()
 # 以颈椎为轴旋转，弧面切线是侧脸的外边。下颌向上收，转过正侧时自然放松。
 ang=np.minimum(ph+angle,pi*.5)
 xx=445+(cx-445)*cos(angle)+depth*sin(angle)+r*np.sin(ang)
 xx+=np.minimum(1.,np.maximum(0.,(ty-945)/64))*np.clip((1143-ty)/37,0,1)*sin(angle)*9
 # 将侧面纸壳自然卷向下颌，视角变化时轮廓切线从耳垂连续行至颏部。
 from scipy.interpolate import PchipInterpolator
 low=xx[:,0];high=xx[:,-1];sY=ty[:,0]
 H=E(.055,.912,angle)
 li=np.interp([1120.,1127.,1134.,1223.],sY,low)
 l0,l1,le,end=li
 cap=E(1.92,1.22,angle)
 side=E(.09,.97,angle)*E(1.86,1.44,angle)
 le=mix(le,l1+10.,side)
 half=min(9.,.5*(high[-1]-low[-1]))
 chin=mix((low[-1]+high[-1])*.5, min(613.,high[110]-12),side)
 chin-=3*side
 offset=max(0.,chin-le)
 ylist=[1120,1127,1134,1141,1163,1189,1209,1219,1223]
 xlist=[l0,l1,le,le+.039*offset,le+.177*offset,le+.48*offset,le+.737*offset,le+.906*offset,chin-half]
 jaw=PchipInterpolator(ylist,xlist)(np.maximum(sY,1120))
 L=np.where(sY>=1120,mix(low,jaw,H),low)
 # 侧面额头和口鼻都被同一张薄纸盖住，鼻梁只在轮廓上留一个小弧。
 prof=[882,921,963,998,1024,1048,1065,1078,1084,1092,1109,1126,1140,1154,1175,1193,1209,1218,1223]
 surf=[597,611,624,630,633,635,637,639,638.5,636,634,631,629,628,626,624,622,620,616]
 sx=PchipInterpolator(prof,surf)(np.maximum(sY,882))
 op=E(.014,.79,angle)*E(1.95,1.34,angle)
 # 三分之二侧脸时保留尖收的下颌，正侧面时由额头向下循弧。
 delta=chin+half-616
 sx+=delta*np.clip((sY-1129)/94,0,1)**2
 R=mix(high,sx,np.clip((sY-882)/54,0,1)*op)
 # 颊侧有厚度。侧对镜头时发际线向后退，面前的空气延伸到鼻尖。
 volume=E(.18,1.31,angle)*E(1.99,1.61,angle)
 rise=np.clip((sY-907)/110,0,1)
 spread=np.clip((sY-956)/116,0,1)*(1-np.clip((sY-1132)/91,0,1)**1.27)
 L=L-volume*spread*29
 R=R+volume*rise*(15-7*np.clip((sY-1186)/37,0,1)**2)
 L+=volume*np.clip((sY-1172)/51,0,1)**1.5*8
 # 将相切区域还原为零面积，防止转到后面时仍有一条脸悬空。
 vis=np.clip((high-low)/12,0,1)
 w=np.maximum(0,R-L)
 rel=(xx-low[:,None])/np.maximum(.00001,(high-low)[:,None])
 xx=L[:,None]+rel*w[:,None]*vis[:,None]
 yy=ty+sin(angle)*(3.6*np.cos(ph)+1.26*np.sin(ph)-13*np.clip((ty-1130)/87,0,1))
 lim=E(1.98,1.352,angle)
 yy-=np.maximum(0,ty-1106)*(1-lim)*.25
 amt=E(.08,1.7,angle)
 # 面具和后脑壳之间有侧颈。耳下轮廓由近端的发尾遮住。
 support=E(1.79,1.28,angle)*E(.03,.92,angle)
 if support>.0001:
  start=np.where(sY>=1108)[0][0]
  jaw=[(x+.9,y-1.4) for x,y in zip(xx[start:,0],yy[start:,0])]
  endx,endy=jaw[-1]
  jaw.extend([(endx-9,endy-1),(endx-41,endy-9),(endx-70,endy-16),(endx-115,endy-14),(endx-121,endy-39),(endx-115,endy-86),(endx-82,endy-99)])
  grad=lin(endx-86,endy-18,endx+18,endy-71,'190f0d','301c12','744323','502b19')
  p(s.Path.Polygon(jaw,True),grad,support*.9)
  for j in range(39):
   r=j/39
   bez(endx-98+24*r,endy-99,endx-34+14*r,endy-73,endx-82,endy-34,endx-112+43*r,endy-2-21*r,'160e0d',support*(.125+.109*cos(j*39)),1.25)
 # 从侧面进入光线，远眼在切线前不出现。
 lum=1-amt*(.088+.26*np.sin(ang)**4+.036*np.cos(ty/54))-E(1.34,1.81,angle)*.37
 C=(0xff000000+np.uint32(np.clip(lum,0,1)*255)*65793).flatten().tolist()
 pts=np.stack((xx,yy),axis=2).reshape(-1,2).tolist()
 uv=np.stack((tx,ty),axis=2).reshape(-1,2).tolist()
 mesh(list(map(tuple,pts)),list(map(tuple,uv)),C,triangles(len(ty),n),handMaterial('回首'))
 # 薄壳边缘隐约吃到一线台灯光，轮廓随视线出现，穿过侧面后隐去。
 k=E(.23,1.02,angle)*E(1.72,1.37,angle)
 if k>.002:
  edge=[(x,y) for x,y,d in zip(xx[:,-1],yy[:,-1],xx[:,-1]-xx[:,0]) if d>1 and y>946]
  if len(edge)>3:p(s.Path.Polygon(edge,False),'f5b261',.67*k,1.21)
def enamel(t,a,angle):
 # 两枚卡子固定在同一侧鬓发，掠过轮廓时各自缩短并被遮住。
 for j in range(2):
  pts=[]
  for i in range(20):
   f=i/19
   y=884+j*16+39*f
   x=373-j*11+59*f
   rad0=169+.34*(y-886)
   ph=asin((x-447)/rad0)+angle
   if ph>pi/2:continue
   X=447+10*(1-a)+sin(ph)*(rad0*(1-.053*(1-a))+.8) - 17*sin(pi*a)*max(0,(y-899)/319)
   pts.append((X,y+6.9*(1-a)))
  if len(pts)<2:continue
  shape=s.Path.Polygon(pts,False)
  z=E(1.875,1.535,angle)
  p(shape,'1d100e',z,8.35)
  p(shape,lin(pts[0][0],pts[0][1],pts[-1][0],pts[-1][1],'9a5b21','efb849','a6651d','f6c964'),.96*z,5.83)
  p(shape,'ffe194',.58*z,1.44)
  if len(pts)>10:gleam(*pts[len(pts)//2],.6*F(t,52.12,.11),25)
def phaseAt(t):
 # 起意、向后听、平稳过肩、轻微回正、停住。
 s0=.72*E(49.08,52.37,t)+.28*E(49.56,52.44,t)
 return s0-.024*F(t,49.37,.26)+.014*F(t,52.34,.27)
def finale(t):
 reveal=S(46.5,48.91,t);arrive=S(48.62,52.38,t);away=S(52.32,55.04,t)
 scale=1.094+.185*reveal+.463*arrive-.616*away
 layout('回首',464-8*reveal+22*arrive-13*away,849+55*reveal+78*arrive-116*away,scale)
 housePlate(t)
 a=phaseAt(t);angle=(1-a)*2.567
 shoulder=E(49.12,52.72,t)
 lag=-78*(a-phaseAt(t-.139))+7*F(t,52.46,.296)
 shoulders(t,shoulder)
 nod=sin(pi*a)
 U(16*(1-a)+6*nod,9*(1-a)+6*nod+1.6*breath(t))
 pivot(443,1173,-1.6*(1-a)+2.51*nod-.85*F(t,52.39,.252))
 bob(t,a,angle,lag)
 maskLife(t,a,angle)
 enamel(t,a,angle)
 V();V()
 # 两侧近景挡住围巾的下缘，和台灯一起保持在原来的位置。
 clip('M-1 1225 Q49 1191 100 1245 Q152 1282 117 1426 L93 1468 Q318 1507 291 1675 L-1 1675Z');source('回首');V()
 clip('M941 1196 Q799 1176 747 1334 Q742 1375 772 1396 L795 1452 L834 1530 Q660 1492 516 1592 L463 1673 L942 1674Z');source('回首');V()
 lightspot(301+60*(1-a),909,143,.17+.042*cos(3.44*t))
 V()
 flecks(t,83,.51)
