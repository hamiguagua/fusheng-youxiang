# 末季收拾纸箱。手的动作与被提起的物件共用同一运动轨迹。
if 'boxLast' in globals():
 def boxLast(j,u):
  t=T0;f=j+u
  tableX(86);boxX(272,482,498,616,'733122','d47c31',21,11)
  boxX(272,480,448,570,'481f22','af571e',7)
  boxX(272,482,373,451,'f4db9f','a35a28')
  brushBird(276,455,1.31,1)
  for r in range(2):
   push(161+13*r,643+21*r,1,-23)
   boxX(0,0,126,11,'ffda65','873a23',5)
   ov(-56,0,8,8,'ffe881');pop()
  for r,(a,x,y) in enumerate([('名片',127,429),('书',268,444),('喜',212,387),('巾',334,639),('尺',251,534),('盒',216,484)]):
   q=E(5-r,5.99-r,f)
   if q>=1:continue
   side=(r%2)*2-1
   arc=sin(q*pi);tx=x+side*591*q;ty=y-149*q-41*arc
   if j==5-r and j<6:
    # 掌根围绕拿起的位置转动，手指收紧后才将物件提走。
    grasp=E(0.,.204,V)
    ax=tx+side*(119+(1.-grasp)*397+11*arc)
    ay=ty+94+(1.-grasp)*189+13*arc
    theta=side*(-45-6*arc+3.4*(1.-grasp)+1.22*sin(t*2.08))
    foreX(ax,ay,1.067,theta,-side,.19+.39*grasp,.29-.18*grasp,'z')
   obj(a,tx,ty,1.26,16*cos(42*r)+21*q+3.*arc)
  if j==6:
   leave=(1-E(.0,.167,V))+E(.788,.998,V)
   pointX(231-41*u+7*sin(pi*u)+123*leave,716-63*u-4*sin(pi*u)+501*leave,1.09,-27+1.46*sin(2*pi*u)-7*leave)
  if j>=7:
   glow(148,616,69,'ffda69',.57*(E(0.,.3,V) if j==7 else 1.))
   if j==8:leaf(463-144*u,185+511*u-241*(1-E(.0,.23,V)),.92,247*u,t)
