"""重绘笔尖轨迹。每次只存在一只执笔的手，笔尖既驱动手腕也决定纸上落墨的长度。"""
if N>=60:
 def inkCurve(points):
  path=s.Path().moveTo(*points[0])
  for i,(x,y) in enumerate(points[1:-1],1):
   x0,y0=points[i-1];x1,y1=points[i+1]
   a=min(.155,7.5/max(1.,((x0-x)**2+(y0-y)**2)**.5))
   b=min(.155,7.5/max(1.,((x1-x)**2+(y1-y)**2)**.5))
   path.lineTo(x+(x0-x)*a,y+(y0-y)*a)
   path.quadTo(x,y,x+(x1-x)*b,y+(y1-y)*b)
  path.lineTo(*points[-1])
  return s.PathMeasure(path,False)
 def inkPair(z,a,b,palette,width,size,clock,yaw=20):
  start,touch,lift,land,last,end=clock
  f=E(touch,lift,z);g=E(land,last,z)
  def drawone(points,q,w):
   curve=inkCurve(points);h=curve.getLength()*q
   if h>.0001:
    segment=s.Path()
    curve.getSegment(0,h,segment,True)
    c.drawPath(segment,paint(palette[(1 if points is b else 0)] if isinstance(palette,tuple) else palette,1,w))
   tip=curve.getPosTan(h)[0]
   return tip.x(),tip.y()
  x1,y1=drawone(a,f,width[0]);x2,y2=drawone(b,g,width[1])
  if z<=start or z>=end:return
  if z<touch:
   x,y=x1,y1;raised=1-E(start,touch,z)
   x+=raised*603;y-=raised*143+17*sin(raised*pi);up=raised
  elif z>last:
   x,y=x2,y2;raised=E(last,end,z)
   x+=raised*621;y-=raised*182+22*sin(raised*pi);up=raised
  else:
   q=E(lift,land,z)
   x=L(x1,x2,q)+18*sin(pi*q);y=L(y1,y2,q)-29*sin(pi*q)
   up=.98*sin(pi*q)
  w=E(lift,land,z)
  penX(x,y,L(size[0],size[1],w),up,yaw+1.29*sin(T0*2.77)+3.81*up)
 def wingStrokes(t):
  pts=[(-28,-98),(-55,-151),(-131,-196),(-175,-249),(-111,-237),(-46,-205),(-29,-155)]
  inkPair(t,[(x,y+16) for x,y in pts],[(x+42,y-16) for x,y in pts],'20706a',(6,6),(.92,.92),(22.53,23.39,29.40,30.04,35.74,36.74),17)
 def chalkSign(points):
  inkPair(V,points,[(244,239),(267,294),(323,355),(358,371)],'fff6cb',(8,9),(.87,.84),(-.22,-.01,.421,.562,.85,1.05),22)
 def brushSign(sj):
  inkPair(V if sj==4 else 1.14,[(214,355),(207,432),(173,494),(121,537)],[(210,414),(240,478),(299,527)],'232035',(10,11),(.97,.93),(-.22,-.01,.412,.549,.821,.999),22)

 def inkSolo(pts,z,clock,hue,width,k,theta):
  begin,touch,lift,finish=clock
  draw=inkCurve(pts)
  a=sat((z-touch)/(lift-touch))
  # 在长线段中间保持落笔速度，起笔收笔各留一小段加减速。
  flex=.165
  d=(.5*a*a/flex if a<flex else (1-flex-.5*(1-a)**2/flex if a>1-flex else a-.5*flex))/(1-flex)
  h=draw.getLength()*sat(d)
  if h>.001:
   segment=s.Path();draw.getSegment(0,h,segment,True)
   c.drawPath(segment,paint(hue,1,width))
  if not begin<z<finish:return
  up=1-E(begin,touch,z)+E(lift,finish,z)
  point=draw.getPosTan(h)[0]
  penX(point.x()+526*up,point.y()-153*up-13*sin(pi*up),k,up,theta+1.43*sin(3*T0)+3*up)
 def inkLake(t):
  inkPair(t,[(31,555),(106,411),(164,457),(259,321),(329,378),(397,264),(491,376)],[(462,535),(389,502),(287,558),(264,589),(297,605),(349,609)],('246561','48918c'),(7,9),(.92,.84),(23.34,24.22,32.53,33.68,37.71,38.47),21)
 def inkChoices(j,words):
  total=4 if N==271 else 5
  u=E(.163,.721,V)
  for n0,word in enumerate(words[:total]):
   if j<n0:break
   w=9.7*len(word);y=27*n0-43
   if n0==j:
    if u<=.001:continue
    c.save();c.clipRect(s.Rect.MakeLTRB(-99.,y-24.,-26+L(-w,w,u)+2.,y+12.))
   writeX(word,-26,y,19,'142444',True)
   if n0==j:pop()
  if j>=5:return
  w=9.7*len(words[j]);x=-26+L(-w,w,u);y=27*j-43
  if j==4 and N==271:x=-46+83*u
  up=E(.726,.999,V);q=E(.0,.161,V)
  join=J+1<len(boards) and boards[J+1]==str(j+1) and j+1<total
  if join:
   x=L(x,-26-9.7*len(words[j+1]),up)+18*sin(pi*up)
   y+=27*up-21*sin(pi*up)
  else:
   x+=283*up;y-=92*up
  if J==0 or boards[J-1]!=str(j-1):
   x+=242*(1-q);y-=67*(1-q)
  penX(x,y,.68,(sin(pi*up) if join else up),20+1.87*sin(T0*1.92))
