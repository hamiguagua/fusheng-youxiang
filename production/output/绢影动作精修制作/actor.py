def signalArm(value,n,pose):
 a=sat(value)
 # 不同手的峰值略微错开，抓握、牵手保持原触点。
 if pose in ('fear','both','wave','hand','point','chin','pin','palm','watch','heart'):
  a+=((.035 if n<0 else -.052)-.027*liveTrack.force)*sin(pi*a)
 return a
def handAngle(rest,target,n,a,pose):
 # 掌心朝上并向外的动作沿同侧绕过肘尖。掌心朝内取直达角。
 if pose in ('wave','hand','point','both'):
  if n<0:target+=360.
 elif n>0 and pose in ('fear','hold'):target+=360.
 elif pose=='waltz':
  return target
 q=a-.058*sin(pi*a)
 return rest+(target-rest)*q+n*3.6*sin(2.*pi*a)*a*(1-a)
def starPlayer(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
 state=liveTrack.shoulder(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 liveTrack.drift=state[1]
 try:
  return _movingActor(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 finally:liveTrack.leave()

def legSilk(n,thigh,heel,knee,r,air,boy,sideways=0):
 # 小腿的深色褶线与裤脚随膝盖压缩。鞋底围绕地面接触点转动。
 xx,yy=thigh;u,v=knee;x,y=heel
 a=39*r;b=31.6*r;d=25.1*r
 own='M%.2f %.2f Q%.2f %.2f %.2f %.2f Q%.2f %.2f %.2f %.2f L%.2f %.2f L%.2f %.2f Q%.2f %.2f %.2f %.2f Q%.2f %.2f %.2f %.2f Z'%(xx-a,yy,xx-a-6*r,yy*.68+.32*v,u-b,v,u-b*.79,v*.65+.35*y,x-d,y-9*r,x+.4*r,y-4*r,x+d,y-8*r,u+b,v*.41+.59*y,u+b,v,xx+a+3*r,yy*.32+.68*v,xx+a,yy)
 inked(own,rainbow(min(xx,u,x)-a,yy,max(xx,u,x)+a,yy+11,*(['111720','333941','282c32','161d23','232931','0f1419'] if boy else ['100e0d','343032','272527','211f21','171718','0f0e0e'])),'16110f',1.27)
 c.save();c.clipPath(shape(own),doAntiAlias=True)
 for j in (-1,1):
  stroke(xx+j*a*.66,yy,xx+j*a*.47,yy+.28*(v-yy),u+j*b*.77,v-11*r,x+d*j*.61,y,'ae8c61' if j==-1 else '09090b',.18 if j==-1 else .52,1.48*r)
 stroke(xx-a*.47,yy+9*r,u+b*.63,v-47*r,u+b*.36,v-14*r,u-b*.93,v+6*r,'0e0b0a',.46,3.36*r)
 for i in range(3):
  z=v+9*r*i
  stroke(u-29*r,z,u-18*r,z-4*r,u+8*r,z+7*r,u+26*r,z-4*r,'8f7855' if i==0 else '080a0c',.19 if i==0 else .44,1.8*r)
 stroke(x-d,y-18*r,x-5*r,y-7*r,x+17*r,y-14*r,x+d,y-12*r,'8d775b',.54,1.65*r)
 c.restore()
 push(x,y-3*r,r,air*(7*n-4*sideways)+1.3*n+2.4*sideways);c.scale(n*(1.-.095*abs(sideways*n-sideways)),1)
 q=sideways*n
 shoe='M-25 -6 Q-1 2 26 -7 L31 2 Q49 12 46 22 Q34 34 -19 28 Q-28 23 -25 -6Z'
 inked(shoe,rainbow(-19,-6,11,26,'150f0a','161314','252527','080909'),'0f0d0d',1.52)
 path('M-24 19 Q-7 26 24 23 Q38 22 46 18 L46 24 Q33 34 -21 30 Q-24 29 -24 19Z',rainbow(0,22,0,31,'251a15','846a48','4f402f','261e14'))
 stroke(-4,4,8,4,21,2,29,9,'a89473',.23,1.7);stroke(8,15,19,11,32,11,37,17,'f1d8aa',.26,1.6)
 pop()

def wristTo(t,sx,sy,x,y,elbowOut,n,adult,d,wa,angle,grip,spread,point,boy,watch,narrow=1.,skip=False):
 # 两段臂长固定。以肩和腕为圆心，取人身外侧的肘点。
 dx=x-sx;dy=y-sy;r=max(.01,(dx*dx+dy*dy)**.5)
 l1,l2=(146,125) if adult else (102,83)
 # 允许手臂有向镜头的透视，避免抬手时肘关节翻面
 dist=sat(r/(l1+l2))
 d2=1.-dist*dist
 bend=sqrt(.5*(d2+sqrt(d2*d2+.0025)))
 ext=abs(arSilk(r/(l1+l2)))
 middle=(sx+dx*.53,sy+dy*.53)
 ex=middle[0]+n*bend*(51 if adult else 35)*elbowOut
 ey=middle[1]+bend*(91 if adult else 62)*elbowOut
 fold=.5*(sqrt(dy*dy+100.)-dy)
 ex+=n*31.*tanh(fold/104.)
 ey+=45.*tanh(fold/143.)
 eb=(ex,ey)
 segment(t,(sx,sy),eb,d,(29.4 if adult else 22.5),(24 if adult else 19),n*6)
 segment(t,eb,(x,y),d,(24 if adult else 19),wa*34.4,-n*2.5)
 if not skip:
  push(x,y,wa,angle)
  c.scale(narrow,1)
  hand4(t,0,0,1,0,-n,grip,spread,point,adult)
  pop()
 dirw=degrees(atan2(ey-y,ex-x))-90.
 piping(x,y,wa,dirw,d)
 if watch:
  push(x,y,wa,dirw);wearable(0,48,1,t);pop()

def _savedPlayer(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
 if person=='p':person=lead
 if person=='o':person='h' if lead=='z' else 'z'
 if person in ('f','m','a','s'):
  if person=='s':bigSister(t,x,y,k,max(0,emotion),max(0,-emotion),turn,0,tilt);return
  if person!='a' and y+k*363<957:
   push(x,y,k,tilt+1.2*sin(t*2.11))
   if person=='m':
    inked('M-134 286 L125 286 L166 640 Q0 671 -175 637Z','9c2926')
   for d0 in (-1,1):
    push(d0*69,317,1,-tilt*.65)
    boxX(0,179,91,357,'1b354d','12192d',6)
    shoe(0,346,1.2,-6,True);pop()
   pop()
  older4(t,{'f':1,'m':2,'a':0}[person],x,y,k,tilt,talk,person=='f',closed,down,max(0,-emotion),max(0,emotion));return
 if age is None:age=1 if person in 'gb' else Y
 boy=person in ('h','b','j');d=(5 if boy else 6) if age>=3 else int(boy)
 v=.58+.42*sin(2*t);joy=max(0,emotion);pain=max(0,-emotion)
 pace=t*6.86;rise=-abs(sin(pace))*6*step;poseV=motion
 push(x,y+rise+2.38*sin(t*2.21)*k,k)
 c.translate(0.,175.);c.rotate(.69*liveTrack.force+.22*liveTrack.drift);c.scale(1.-.032*liveTrack.force**2,1.);c.translate(0.,-175.)
 h=392 if age==1 else 440 if age==2 else 633 if age==3 else 678
 ov(0,h,116,17,'351824',.23)
 if age<=2:
  push(0,221);c.scale(1,(h-221)/171);c.translate(0,-221)
  kidLegs5(t,boy,pace,step,False);pop()
 else:
  for sign in (-1,1):
   u=sin(pace)*sign*step
   push(51*sign,310,1,-3*sign+4*u)
   c.scale(sign,(h-310-26*max(0,u))/360)
   inked('M-47 0 L45 0 L47 166 L31 322 L-36 325 L-46 147Z','233a52')
   path('M-46 31 L-6 94 L-18 188 L-30 145 L-16 322 L-37 323Z M28 122 L19 250 L10 220Z','14233a')
   inked('M-37 315 L27 315 L40 329 Q84 339 77 359 L-37 359Z','12172a')
   ln(-36,350,73,350,'ffdb96',1,5);pop()
 adult=age>=3
 def forearm(sign):
  n=1 if sign>0 else -1;v=signalArm(poseV,n,pose)
  sx=n*(86 if adult else 66);sy=124 if adult else 113
  length=1.35 if adult else 1
  elbow=(n*(112 if adult else 103),sy+83*length)
  wrist=(n*(125 if adult else 101),sy+(148+13*step*sin(pace)*n)*length)
  rot=178-6*n;curl=.46;spread=.16
  if pose in ('heart','fear','chin','pin','wave','hand','both','hold','palm','point','watch') and (sign==-1 or pose in ('fear','both','hold')):
   tx,ty,a0={'heart':(-33,185,52),'chin':(-49,126,19),'pin':(-108,5,11),'fear':(n*48,176,-n*26),'wave':(-168,49,-21),'both':(n*146,103,n*22),'hand':(-156,72,-12),'palm':(-66,187,70),'point':(-135,161,-63),'watch':(-25,171,92),'hold':(n*54,195,-n*54)}[pose]
   if adult and ty>100:ty+=24
   wrist=(L(wrist[0],tx,v),L(wrist[1],ty,v))
   elbow=(L(elbow[0],n*max(112,abs(tx)+11),v),L(elbow[1],(sy+ty)/2+(64 if adult else 55),v))
   wrist=(wrist[0]+n*(24.2 if adult else 17.5)*sin(pi*v),wrist[1]-(7.+7.*v)*sin(pi*v))
   rot=handAngle(rot,a0,n,v,pose)
   curl=L(.44,.16 if pose!='hold' else .59,v);spread=L(.16,.42 if pose in ('hand','wave','both') else .09,v)
  wa=.52 if adult else .442
  point=-E(.095,.83,v) if pose=='point' and n<0 else 0.
  reach=v if pose in ('heart','fear','chin','pin','wave','hand','both','hold','palm','point','watch') and (n<0 or pose in ('fear','both','hold')) else 0.
  wristTo(t,sx,sy,*wrist,.65+.18*reach,n,adult,d,wa,rot,curl,spread,point,boy,boy and n==-1 and U>=9 and person!='b',.65+.35*reach)
 if adult:grownCoat(t,boy,age)
 else:coat61(t,boy,.67*sin(1.57*t))
 for sign in (1,-1):
  if not (pose in ('pin','chin') and sign==-1):forearm(sign)
 eye=blip(t%8,.51+I*.16,3.71,4.13,6.74)*(1-closed)
 agedHead(t,boy,11 if person in ('r','j') or person=='g' and N not in (62,92) else age,turn,joy,pain,down,turn*4.06,tilt+.84*sin(t*1.73),eye,talk,tears)
 if pose in ('pin','chin'):forearm(-1)
 pop()

def _movingActor(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
 if person=='p':person=lead
 if person=='o':person='h' if lead=='z' else 'z'
 role=person
 if age is None:age=1 if person in 'gb' else Y
 elder=person in ('a','m','f')
 if person=='s' and (not step or Y>2):return _savedPlayer(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 if elder:age=8 if person=='a' else 6
 adult=age>=3
 boy=person in ('h','b','j','f')
 stage=age
 if person in ('r','j'):
  stage=12 if age>=3 else 11
 if person in 'gs' and N not in (62,92):stage=11
 if elder:stage=10 if person=='a' else 9
 # 已拍摄的脸部大特写保持定妆，下面重新计算中景、全身和配角镜头。
 if k>=1.7 and J not in globals().get('variableSilk',set()) and role not in ('r','j','f','m','a') and pose not in ('waltz',):
  return _savedPlayer(t,role,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 far=1-E(.94,1.70,k)
 ph=6.18*t+(.64 if boy else .0)
 travel=arSilk(step)
 footX,ph,travel,direction=stride(t,person,x,y,k,ph,travel,adult,boy)
 dance=pose=='waltz'
 if dance:
  ph=3.08*t+(.29 if boy else 0);travel=.46
 h=392 if age==1 else 440 if age==2 else 633 if age==3 else 678
 drive=8.86*travel*sin(ph-.23)
 if dance:drive*=1.81
 lift=-(sin(ph)**2*6.38)*travel
 bob=1.5*sin(t*2.11+int(boy))
 lean=-2.95*direction*travel+(.73*sin(t*1.86+(.7 if boy else 0))+1.81*travel*sin(ph)+.31*tilt)
 if dance:lean=.76*tilt+1.58*sin(ph)
 else:lean+=.51*liveTrack.force+.205*liveTrack.drift
 push(x,y,k)
 c.translate(drive,0)
 if dance:footX=None
 if dance:footX={sign:((270+(1 if boy else -1)*111-x)/k+sign*41) for sign in (-1,1)}
 legsForBody(t,age,boy,drive,travel,ph,h,footX)
 pelvis=303 if adult else 214
 c.translate(0,pelvis+lift);c.rotate(lean);c.translate(0,-pelvis+bob*.66)
 torsoYaw=0. if dance else liveTrack.force
 c.scale(1.0-(.064 if adult and not boy else .015)*far-.099*abs(direction)-.038*torsoYaw**2,1)
 c.translate(torsoYaw*3.4,0.)
 d=(5 if boy else 6) if adult else int(boy)
 # 缩放在颈根处，面部旋转绕颅底进行。
 scale=L(1.,(.641 if boy else .642) if adult else (.654 if age==2 else .705),far)
 if age==3:scale*=1.035
 if elder:scale*=.977
 neck=70 if adult else 66
 c.save();c.translate(0,neck)
 c.scale(1,1+.0042*sin(t*2.18));c.translate(0,-neck)
 path('M-23 21 L22 21 L25 83 Q3 109 -25 85Z',rainbow(-23,41,23,45,'67331c','c0804b','b87747','774121'))
 if adult and not boy and role in ('m','r','a'):sideDress(t,role)
 else:bodySilk(t,boy,adult)
 c.restore()
 watch=boy and U>=9 and person=='h'
 def arm(n):
  sy=(121 if adult else 99)+1.8*sin(t*2.18+.45*n)
  sx=n*(82 if adult else 62)+9*direction+2.7*torsoYaw
  sy+=1.9*n*torsoYaw
  swing=-n*travel*sin(ph+.14)
  ex=n*((109 if adult else 89)+6.1*travel)+4.1*sin(t*1.8+n)+swing*direction*(48 if adult else 31)
  ey=sy+(217 if adult else 145)+12*swing-23*abs(swing*direction)
  rot=180+n*6+swing*7+direction*swing*9
  a=0
  q=.62;spread=.06;point=0.;out=.67
  tw=(.568 if adult else .442)
  if pose=='waltz':
   handSide=(n==(-1 if boy else 1))
   if handSide:
    tx=motion[0]-drive
    ty=motion[1]-pelvis-lift
    ang=lean*pi/180
    px=(tx*cos(ang)+ty*sin(ang))/(1.-(.064 if adult and not boy else .015)*far)
    py=pelvis-bob*.66-tx*sin(ang)+ty*cos(ang)
    tgt=(px,py,90*n,.93)
    a=1.;q=.73;spread=.03;out=.87
   else:
    tgt=(n*(148+17*sin(ph)),277+24*cos(ph),n*150,.68)
    a=1.;q=.31;out=.51
  elif pose in ('heart','fear','chin','pin','wave','hand','both','hold','palm','point','watch') and (n<0 or pose in ('fear','both','hold')):
   a=signalArm(motion,n,pose)
   tgt={'heart':(-34,197,45,.84),'chin':(-44,112,18,.96),'pin':(-78,52,8,.81),'fear':(n*46,194,-n*29,.93),'wave':(-168,84,-19,.75),'both':(n*158,123,n*18,.81),'hand':(-149,76,-13,.76),'palm':(-59,196,65,.81),'point':(-142,144,-43,.91),'watch':(-35,185,81,1.),'hold':(n*51,203,-n*52,.98)}[pose]
   q=L(.62,.13 if pose!='hold' else .58,E(.054,.93,a))
   spread=L(.06,.4 if pose in ('wave','both','hand') else .13,a)
   point=-E(.09,.83,a) if pose=='point' and n<0 else 0.
  if a>0:
   tx,ty,rot0,b=tgt
   if not adult:tx*=.817;ty*=.794
   ex=L(ex,tx,a);ey=L(ey,ty,a)
   if not dance:
    arc=sin(pi*a)
    ex+=n*(21.7 if adult else 16.9)*arc
    ey-=(8.+(6.8 if adult else 4.9)*a)*arc
   rot=handAngle(rot,rot0,n,a,pose)
   out=L(out,b,a)
  narrow=.57+.43*a-.072*abs(direction)
  if dance:narrow=.69
  wristTo(t,sx,sy,ex,ey,out,n,adult,d,tw,rot,q,spread,point,boy,watch and n==-1,narrow,dance and handSide)
 for n in (1,-1):
  if not(n==-1 and pose in ('pin','chin')):arm(n)
 blink=blip(t%8,.51+I*.16,3.71,4.13,6.74)*(1-closed)
 pitch=(tilt-lean)*.81-direction*1.28+.55*sin(t*1.76)+travel*.54*cos(ph)
 push(0,neck-5-23*far+bob*.32,1,pitch)
 c.scale(scale,scale);c.translate(0,-65)
 hSilk(t,boy,stage,turn+.255*direction,max(0,emotion),max(0,-emotion),down,turn*4.06,.18*pitch,blink,talk,tears)
 pop()
 if pose in ('pin','chin'):arm(-1)
 pop()
