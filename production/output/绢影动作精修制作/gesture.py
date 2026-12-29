# 依每根指骨的长度、弯曲角及纵深投影，不在手抬到一半时更换手形。
handAxes=[(215,320,106,211,42,36),(266,236,230,53,30,24),(318,224,333,11,30,22),(365,239,405,48,29,24),(413,274,489,119,27,23)]
@lru_cache(1)
def jointIndices():
 ix=[]
 for j in range(1,13):
  for i in (1,2):
   h=j*3+i;ix.extend([h-4,h-3,h,h-4,h,h-1])
 return ix
def naturalDigits(t,close,wide,point):
 grip=sat(close)
 spread=arSilk(wide)
 for d in (4,3,2,1,0):
  bx,by,tx,ty,root,tip=handAxes[d]
  t0=t-.031*(4-d)
  wig=sin(1.81*t0+.56*d)+.19*sin(3.94*t0+.67*d)
  bend=sat(grip*(.57+.115*d)+.019*wig)
  if point>0:
   m=E(.0,.88+.022*d,point)
   bend=L(bend,[.68,.018,.985,.992,1.0][d],m)
  reach=((tx-bx)**2+(ty-by)**2)**.5
  strut=atan2(tx-bx,by-ty)
  rot=strut+(d-2.)*(-.103+.21*spread+.011*wig)-.038*grip
  if point>0:rot=L(rot,[.04,.037,-.065,.044,.13][d],point)
  pn=[];tex=[];col=[]
  baseX=bx;baseY=by
  for j in range(13):
   u=j/12.;phi=rot+(.032*(d-2)+.024*wig)*bend*u
   th=bend*(.625+.734*E(.322,.508,u)+.674*E(.623,.828,u))
   if d==0:th*=.77;phi+=.65*bend*u
   if j:
    baseX+=sin(phi)*(reach/12)*cos(th)
    baseY-=cos(phi)*(reach/12)*cos(th)
   x0=bx+u*(tx-bx);y0=by+u*(ty-by)
   width=L(root,tip,u)*(1.+.026*cos(6*pi*u)*bend)
   ink=int(min(66.,(1.-cos(th))*37.))
   for i in (-1,0,1):
    f=i*width
    pn.append((baseX+f*cos(phi),baseY+f*sin(phi)))
    tex.append((x0+f*cos(strut),y0+f*sin(strut)))
    col.append(0xffffffff-65793*ink)
  vo=s.Vertices.MakeCopy(s.Vertices.kTriangles_VertexMode,pn,tex,col,jointIndices())
  c.drawVertices(vo,handDigitInk(),s.BlendMode.kModulate)
  if d>=2 and bend>.76:
   wt=E(.76,.98,bend)
   ov(baseX,baseY+1.,tip*.83,tip*.63,'763218',wt*.54)
   ov(baseX-1.,baseY+2.2,tip*.71,tip*.47,'d29158',wt*.78)
   stroke(baseX-tip*.42,baseY+1,baseX-tip*.23,baseY-7,baseX+tip*.15,baseY-5,baseX+tip*.46,baseY-1,'f6bf7d',wt*.74,2.4)
def hand4(t,x,y,k,ang,d=1,close=0,spread=0,point=0,adult=False,shade=False):
 push(x,y,k,ang);c.scale(d,1)
 if shade:
  ov(-1,-46,39,52,'39121c',.21);ov(1,-95,36,27,'43131a',.23);pop();return
 if point>0:
  # 道具特写的指尖保持在按键上，轻微屈伸以指尖为心。
  push(-37,-127,1.,.59*sin(t*1.91)*(1-sat(point)))
  c.scale(1.+.026*(1.-sat(point)),1.-.026*(1.-sat(point)))
  c.translate(37.,127.)
  layerSilk('手势',(735,629,1102,1213),-49,-144,96,159);pop()
 else:
  push(0,0,.285)
  c.translate(-318,-486)
  clip0='M20 312 L196 312 L238 231 L343 213 L403 235 L534 300 L524 582 L15 582Z'
  c.save();c.clipPath(shape(clip0),doAntiAlias=True)
  c.drawRect(s.Rect.MakeLTRB(48,199,594,575),keyedSilk('手势'));c.restore()
  naturalDigits(t,close,spread,max(0.,-point))
  pop()
 pop()
if 'holdAtRim' in globals():
 baseKnuckle=knuckle
 def knuckle(t,x,y,h,length,a,m,index,pressing=False):
  # 掌根钉住茶盏，力传到指端后有极轻的压扁和回弹。
  pulse=sin(2.24*t+.27*index+N*.37)
  pressure=sat(m+.027*pulse)
  flex=sin(t*1.77+.66*index)*(.18+1.1*(1.-pressure))
  baseKnuckle(t,x,y,h*(1.+.028*pressure),length*(1.-.014*pressure),a+flex,m,index,pressing)
 prevSheet=sheetHand
 def sheetHand(t,x,y,k,d,layer,force=.7,adult=False,extend=False):
  weight=.042*sin(2.05*t+d*.55)+.015*sin(3.14*t+d)
  strength=sat(force+weight)
  prevSheet(t,x+d*(.56-.71*strength),y+.32*weight,k,d,layer,strength,adult,extend)
 def embraceX(x,y,k,draw,rot=0,grip=.88):
  phase=T0*1.8+N*.47
  load=sin(phase); settle=E(.35,.91,V)
  if N==670:
   # 欠条的重量落在手腕。纸张和两手共同移动，掌指分层夹住纸边。
   t=sat((V-.11)/.76)
   x+=4.6*sin(t*pi)+1.3*sin(phase)
   y+=1.74*load-3.7*sin(t*pi)**2+1.43*settle
   rot+=.42*cos(phase)+1.25*sin(pi*t)*sin(2*pi*t)
   grip=.705+.19*E(.061,.616,V)+.035*load
  else:
   y+=.89*load;rot+=.24*cos(phase)
  push(x,y,k,rot)
  dist,h={421:(69,29),372:(92,29),511:(103,22),551:(101,33),601:(101,12),552:(111,25)}.get(N,(106,37))
  for d in [-1,1]:sheetHand(T0,dist*d,h,1.03,d,False,grip,Y>=3,True)
  draw()
  for d in [-1,1]:sheetHand(T0,dist*d,h,1.03,d,True,grip,Y>=3,True)
  pop()
 previousPalmMeet=palmMeet
 def palmMeet(t,x=270,y=521,k=1,q=1,redness=0):
  contact=sat(q)
  rebound=E(.82,.993,contact)
  previousPalmMeet(t,x+.96*sin(2.08*t),y-2.05*rebound,k,contact+(.018*sin(pi*contact)),redness)
