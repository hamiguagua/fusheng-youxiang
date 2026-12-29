# 拇指、食指、笔轴三处固定，整只手围绕笔尖移动。抬笔只在笔迹停止之后。
def childHand(t,up):
 push(170,918-13*up,.965,1.92*sin(1.93*t)+.55*sin(6.12*t)+3.18*up)
 if N in (100,102) and J<3:
  c.translate(-284,-855)
  path('M1528 286 L3228 142 L3367 1193 L1528 1003Z',grad(1528,306,1541,1002,'171f22','0b1317','101418'))
  c.drawRect(s.Rect.MakeWH(1536,1024),keyedSilk('执粉笔'));pop();return
 c.translate(-238,-915)
 shapeSleeve='M1524 328 Q2018 154 2446 178 L3445 -41 L3536 1153 Q2100 1042 1525 972Z'
 path(shapeSleeve,grad(1529,336,1499,964,'903b1b','9f3f19','5d2114','391611','762d13'))
 for i in range(15):
  y=396+34*i
  stroke(1527,y,1623,y+21*sin(i*3),1740,y+34,2251,y-6,'431106',.41,11)
 c.drawRect(s.Rect.MakeWH(1536,1024),keyedSilk('写字'))
 # 袖缝用两道压线收口。
 stroke(1530,328,1513,460,1490,882,1528,972,'451408',.71,12)
 stroke(1542,328,1525,460,1503,882,1540,970,'c37b3e',.66,6)
 pop()
def penX(x,y,k=1,u=0,theta=20):
 push(x,y-3*u,.214*k,.64*(theta-19)+u*1.59);c.translate(-170,-918);childHand(T0,u);pop()
def goldTrace(points,u,colr='622329',width=3,k=.9,pen=True,theta=22):
 a=s.Path().moveTo(*points[0])
 for x,y in points[1:]:a.lineTo(x,y)
 m0=s.PathMeasure(a,False);b=s.Path()
 h=m0.getLength()*sat(u/.925)
 m0.getSegment(0,h,b,True)
 c.drawPath(b,paint(colr,1,width))
 hit=m0.getPosTan(h)
 if pen and hit:
  p=hit[0];up=E(.928,1,u)
  penX(p.x()+226*up,p.y()-109*up,k,up,theta+1.73*sin(T0*3))
# 指节绕掌指关节屈曲，指尖按远端关节的弧线收到掌心，掌根始终和袖子同位。
@lru_cache(4)
def palmInk():
 pn=s.Paint(AntiAlias=True);pn.setShader(buildSilk('手势',1));return pn
def fingerSheet(t,closure,spread):
 # 每根手指具有独立的近端、中节和末节，采样绢面仅沿指长。
 # 以下尺寸以掌相的原画为单位。
 curl=max(.0,min(.89,closure));wide=arSilk(spread)
 k=-.11+wide*.22
 for digit,(bx,by,tx,ty,root,tip) in enumerate([(213,321,110,205,43,38),(267,231,229,55,29,27),(315,221,330,9,30,23),(359,240,405,47,30,25),(410,275,485,120,29,24)]):
  d=small=sin(1.91*t+.52*digit)
  long=((tx-bx)**2+(ty-by)**2)**.5
  bent=curl*(.61+.15*digit)+.033*d
  strut=atan2(tx-bx,by-ty)
  rot=strut+(digit-2.)*(k+.026*d)-.043*curl
  baseX=bx;baseY=by
  P=[];T=[];C=[];idx=[]
  for j in range(10):
   g=j/9
   theta=(.62+.62*(g>.36)+.44*(g>.71))*bent
   if j:
    baseX+=sin(rot)*long/9*cos(theta)
    baseY-=cos(rot)*long/9*cos(theta)
   x0=bx+g*(tx-bx);y0=by+g*(ty-by)
   width=root+(tip-root)*g
   for i in range(3):
    f=(i-1)*width
    P.append((baseX+f*cos(rot),baseY+f*sin(rot)))
    T.append((x0+f*cos(strut),y0+f*sin(strut)))
    C.append(0xffffffff-65793*int(42*(1-cos(theta))))
    ix=3*j+i
    if i and j:idx.extend([ix-4,ix-3,ix,ix-4,ix,ix-1])
  vo=s.Vertices.MakeCopy(s.Vertices.kTriangles_VertexMode,P,T,C,idx)
  c.drawVertices(vo,handDigitInk(),s.BlendMode.kModulate)
def handDigitInk():return keyedSilk('手势')
def hand4(t,x,y,k,ang,d=1,close=0,spread=0,point=0,adult=False,shade=False):
 push(x,y,k,ang);c.scale(d,1)
 if shade:
  ov(-1,-46,39,52,'39121c',.21);ov(1,-95,36,27,'43131a',.23);pop();return
 # 手势选择按同一场的动作意图，避免在收手过程中切换掌相。
 ispt=bool(point)
 if ispt:
  layerSilk('手势',(735,629,1102,1213),-49,-144,96,159)
 else:
  push(0,0,.285)
  c.translate(-318,-486)
  clip0='M20 309 L197 309 L237 229 L343 211 L410 232 L528 293 L524 582 L15 582Z'
  c.save();c.clipPath(shape(clip0),doAntiAlias=True)
  c.drawRect(s.Rect.MakeLTRB(48,199,594,575),keyedSilk('手势'));c.restore()
  fingerSheet(t,close*.76,spread)
  pop()
 pop()
def foreX(x,y,k=1,theta=0,facing=1,hold=.1,spread=.16,who='',point=0,watch=False):
 q=who or lead;b=q in ('h','b','f')
 d=(5 if b else 6) if (q in ('f','m') or Y>=3 and q not in ('b','g','a')) else (2 if q=='a' else int(b))
 push(x,y,k,theta);c.scale(facing,1)
 flatArm((0,694),(14,279),(0,7),96,35,d)
 hand4(T0,0,0,1,0,1,hold,spread,point,Y>=3)
 piping(0,0,1,0,d)
 if b and watch:timepiece(0,25,.64,90,T0/48)
 pop()
