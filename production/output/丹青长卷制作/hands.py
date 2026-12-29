# 以物件接触点为基准的动作。正反面分两层投影，落笔时笔锋和笔画共用坐标。
def penX(x,y,k=1,u=0,theta=20):
 push(x,y-4*u,.211*k,theta+u*2.3)
 c.translate(-170,-918)
 childHand(T0,u);pop()
def foreX(x,y,k=1,theta=0,facing=1,hold=.1,spread=.16,who='',point=0,watch=False):
 q=who or lead
 b=q in ('h','b','f')
 d=(5 if b else 6) if (q in ('f','m') or Y>=3 and q not in ('b','g','a')) else (2 if q=='a' else int(b))
 push(x,y,k,theta)
 c.scale(facing,1)
 inked('M-38 3 Q-62 81 -76 707 L89 707 Q62 83 37 3Z',clothMain[d])
 path('M-44 44 Q-26 61 37 45 L-34 63 L-64 555 L-78 620Z',clothDeep[d])
 if not b:
  for j in range(6):petal61(21*(-1)**j,81+67*j,.61,j*21,clothLine[d])
 hand4(T0,0,0,1,0,1,hold,spread,point,Y>=3)
 piping(0,0,1,0,d)
 if b and watch:timepiece(0,25,.64,90,T0/48)
 pop()
def pointX(x,y,k=1,theta=-55,side=1,press=0,who=''):
 q=who or lead
 push(x,y,k,theta)
 c.scale(side,1)
 foreX(36.7,129-2.1*press,1,0,1,.035+.04*press,.01,q,.93-.08*press,q=='h' and U>=9)
 pop()
def restPalm(x,y,k=1,theta=0,d=1,grip=.12,who=''):
 push(x,y,k,theta)
 c.scale(d,1)
 q=who or lead;boy=q in ('b','h')
 j=int(boy) if Y<=2 else 5 if boy else 6
 inked('M-19 51 L-34 444 L58 444 L42 44Z',clothMain[j])
 palmDown(T0,0,0,1,0,1,grip,Y>2)
 piping(10,68,.75,0,j)
 pop()
def goldTrace(points,u,colr='622329',width=3,k=.9,pen=True,theta=22):
 a=s.Path().moveTo(*points[0])
 for x,y in points[1:]:a.lineTo(x,y)
 m0=s.PathMeasure(a,False);b=s.Path()
 h=m0.getLength()*sat(u)
 m0.getSegment(0,h,b,True)
 c.drawPath(b,paint(colr,1,width))
 hit=m0.getPosTan(h)
 if pen and hit:
  p=hit[0];up=E(.955,1,u);penX(p.x()+244*up,p.y()-97*up,k,up,theta+2*sin(T0*3))
def embraceX(x,y,k,draw,rot=0,grip=.88):
 push(x,y,k,rot)
 for d in [-1,1]:sheetHand(T0,106*d,37,1.03,d,False,grip,Y>=3,True)
 draw()
 for d in [-1,1]:sheetHand(T0,106*d,37,1.03,d,True,grip,Y>=3,True)
 pop()
