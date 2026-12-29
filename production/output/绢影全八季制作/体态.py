"""根据成年、年少和幼年骨架分别计算步态、颈部旋转、掌根和袖口。"""
_savedPlayer=starPlayer
_savedFore=foreX
_savedFamilyB=familyB
_savedDouble=doubleX
def wearable(x,y,k,t):
 push(x,y,k)
 c.save();c.clipRect(s.Rect.MakeLTRB(-38,-36,38,35))
 timepiece(0,0,.598,90,t/53)
 stroke(-38,-14,-28,-15,-18,-14,-17,-13,'150f09',.41,1.7)
 c.restore()
 pop()
def foreX(x,y,k=1,theta=0,facing=1,hold=.1,spread=.16,who='',point=0,watch=False):
 _savedFore(x,y,k,theta,facing,hold,spread,who,point,False)
 if watch and (who or lead) in ('h','b','f'):
  push(x,y,k,theta);c.scale(facing,1);wearable(0,52,1.03,T0);pop()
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
 push(x,y-3*r,r,air*9*n+2*n);c.scale(n,1)
 q=sideways*n
 shoe='M-25 -6 Q-1 2 26 -7 L31 2 Q49 12 46 22 Q34 34 -19 28 Q-28 23 -25 -6Z'
 inked(shoe,rainbow(-19,-6,11,26,'150f0a','161314','252527','080909'),'0f0d0d',1.52)
 path('M-24 19 Q-7 26 24 23 Q38 22 46 18 L46 24 Q33 34 -21 30 Q-24 29 -24 19Z',rainbow(0,22,0,31,'251a15','846a48','4f402f','261e14'))
 stroke(-4,4,8,4,21,2,29,9,'a89473',.23,1.7);stroke(8,15,19,11,32,11,37,17,'f1d8aa',.26,1.6)
 pop()
def legsForBody(t,stage,boy,drive,travel,phase,h,footX=None):
 adult=stage>=3;size=1 if adult else .739
 width=(38 if boy else 35) if adult else 34
 # 先落脚的一侧承重，同时将另一侧脚跟提起。后跟落地时速度趋近零。
 legz=[]
 for n in (-1,1):
  s0=n*sin(phase);fw=n*cos(phase)
  air=max(0,s0)**1.32*travel
  advance=(1 if n>0 else -1)*cos(phase)*travel
  r=size*(1+.071*advance)
  x=n*(width+4+4*travel)-drive+(7*advance+3*air)*size
  if footX:x=footX[n]-drive+air*19*n
  y=h-22*r-39*size*air+13.2*size*advance
  hipX=n*width
  hipY=303 if adult else 208
  knee=(L(hipX,x,.51)+n*(3+9*air)+11*air*size,L(hipY,y,.485)-6*air)
  legz.append((advance,n,x,y,air,r,knee,hipX,hipY))
 for off,n,x,y,air,r,knee,hipX,hipY in sorted(legz):
  ov(x+5*n,h+1+13*r*off,47*r,9*r,'0e0d0e',.19*(1-air))
  ov(x+8*n,h+9*r*off,30*r,4*r,'0e0b09',.42*(1-air))
  legSilk(n,(hipX,hipY),(x,y),knee,r,air,boy)
def segment(t,a,b,d,width,tip,lift=0):
 u,v=a;x,y=b
 dx=x-u;dy=y-v
 s0=max(1.,(dx*dx+dy*dy)**.5)
 flatArm(a,((u+x)*.5+dy*lift/s0,(v+y)*.5-dx*lift/s0),b,width,tip,d)
def sideDress(t,role):
 q='M-39 62 Q-26 44 -2 62 Q25 43 39 58 L41 83 C69 97 86 99 95 119 L80 268 L95 359 Q-5 382 -92 362 L-81 264 L-95 117 Q-82 96 -42 83Z'
 tones=['211319','55262a','743a39','68312e','391c20','191418'] if role=='r' else ['171615','3a3931','504f3c','3b3b2f','24261f','131613']
 inked(q,rainbow(-90,128,94,119,*tones),'281911',1.41)
 c.save();c.clipPath(shape(q),doAntiAlias=True)
 for i in range(10):
  for j in range(6):
   xx=-88+j*36+18*(i%2);yy=80+31*i
   stroke(xx-4,yy+2,xx-11,yy-7,xx,yy-11,xx+6,yy+4,'d9a267',.29,1.12)
   ov(xx+2,yy-3,2.7,1.3,'c79756',.33)
 path('M-41 57 Q-24 54 2 65 Q16 54 41 57 L42 84 Q14 99 -43 81Z','241319',.41)
 path('M-39 59 Q-21 52 0 68 L3 107 Q18 147 89 148 M2 68 Q18 54 38 56','d9a264',.83,2.5)
 for j in range(4):
  x=2+8*j*j;y=82+17*j
  stroke(x-9,y,x-15,y-4,x+14,y-5,x+10,y+1,'db9d52',.86,2.7)
  ov(x,y,2.9,3.1,'e2b46d')
 c.restore()
def wristTo(t,sx,sy,x,y,elbowOut,n,adult,d,wa,angle,grip,spread,point,boy,watch,narrow=1.,skip=False):
 # 两段臂长固定。以肩和腕为圆心，取人身外侧的肘点。
 dx=x-sx;dy=y-sy;r=max(.01,(dx*dx+dy*dy)**.5)
 l1,l2=(146,125) if adult else (102,83)
 # 允许手臂有向镜头的透视，避免抬手时肘关节翻面
 dist=sat(r/(l1+l2))
 bend=(max(0,1-dist*dist))**.5
 middle=(sx+dx*.53,sy+dy*.53)
 ex=middle[0]+n*bend*(51 if adult else 35)*elbowOut
 ey=middle[1]+bend*(91 if adult else 62)*elbowOut
 if dy<0:
  ex+=n*min(-dy,110)*.31;ey+=min(-dy,150)*.34
 eb=(ex,ey)
 segment(t,(sx,sy),eb,d,(29.4 if adult else 22.5),(24 if adult else 19),n*6)
 segment(t,eb,(x,y),d,(24 if adult else 19),wa*34.4,-n*2.5)
 if not skip:
  push(x,y,wa,angle)
  c.scale(narrow,1)
  hand4(t,0,0,1,0,-n,grip,spread,point,adult)
  pop()
 dirw=degrees(atan2(ey-y,ex-x))-90
 piping(x,y,wa,dirw,d)
 if watch:
  push(x,y,wa,dirw);wearable(0,48,1,t);pop()
def starPlayer(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
 if person=='p':person=lead
 if person=='o':person='h' if lead=='z' else 'z'
 role=person
 if age is None:age=1 if person in 'gb' else Y
 elder=person in ('a','m','f')
 if person=='s':return _savedPlayer(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 if elder:age=8 if person=='a' else 6
 adult=age>=3
 boy=person in ('h','b','j','f')
 stage=age
 if person in ('r','j'):
  stage=12 if age>=3 else 11
 if person=='g' and N not in (62,92):stage=11
 if elder:stage=10 if person=='a' else 9
 # 已拍摄的脸部大特写保持定妆，下面重新计算中景、全身和配角镜头。
 if k>=1.7 and J not in globals().get('variableSilk',set()) and role not in ('r','j','f','m','a') and pose not in ('waltz',):
  return _savedPlayer(t,role,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 far=1-E(.94,1.70,k)
 ph=6.18*t+(.64 if boy else .0)
 travel=arSilk(step)
 dance=pose=='waltz'
 if dance:
  ph=3.08*t+(.29 if boy else 0);travel=.46
 h=392 if age==1 else 440 if age==2 else 633 if age==3 else 678
 drive=10.2*travel*sin(ph-.35)
 if dance:drive*=1.81
 lift=-(abs(sin(ph))**1.65*5.4)*travel
 bob=1.5*sin(t*2.11+int(boy))
 lean=(.73*sin(t*1.86+(.7 if boy else 0))+1.81*travel*sin(ph)+.31*tilt)
 if dance:lean=.76*tilt+1.58*sin(ph)
 push(x,y,k)
 c.translate(drive,0)
 footX=None
 if dance:footX={sign:((270+(1 if boy else -1)*111-x)/k+sign*41) for sign in (-1,1)}
 legsForBody(t,age,boy,drive,travel,ph,h,footX)
 pelvis=303 if adult else 214
 c.translate(0,pelvis+lift);c.rotate(lean);c.translate(0,-pelvis+bob*.66)
 c.scale(1.0-(.064 if adult and not boy else .015)*far,1)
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
  sx=n*(82 if adult else 62)
  swing=-n*travel*sin(ph+.23)
  ex=n*((109 if adult else 89)+6.1*travel)+4.1*sin(t*1.8+n)
  ey=sy+(217 if adult else 145)+12*swing
  rot=180+n*6+swing*7
  a=0
  q=.62;spread=.06;point=False;out=.67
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
   a=sat(motion)
   tgt={'heart':(-34,197,45,.84),'chin':(-44,112,18,.96),'pin':(-78,52,8,.81),'fear':(n*46,194,-n*29,.93),'wave':(-168,84,-19,.75),'both':(n*158,123,n*18,.81),'hand':(-149,76,-13,.76),'palm':(-59,196,65,.81),'point':(-142,144,-43,.91),'watch':(-35,185,81,1.),'hold':(n*51,203,-n*52,.98)}[pose]
   q=L(.47,.13 if pose!='hold' else .58,a)
   spread=L(.06,.4 if pose in ('wave','both','hand') else .13,a)
   point=pose=='point' and n<0 and a>.2
  if a>0:
   tx,ty,rot0,b=tgt
   if not adult:tx*=.817;ty*=.794
   ex=L(ex,tx,a);ey=L(ey,ty,a)
   a1=rot0%360
   rot=rot+(a1-rot)*a
   out=L(out,b,a)
  narrow=.57+.43*a
  if dance:narrow=.69
  wristTo(t,sx,sy,ex,ey,out,n,adult,d,tw,rot,q,spread,point,boy,watch and n==-1,narrow,dance and handSide)
 for n in (1,-1):
  if not(n==-1 and pose in ('pin','chin')):arm(n)
 blink=blip(t%8,.51+I*.16,3.71,4.13,6.74)*(1-closed)
 pitch=(tilt-lean)*.81+.55*sin(t*1.76)+travel*.54*cos(ph)
 push(0,neck-5-23*far+bob*.32,1,pitch)
 c.scale(scale,scale);c.translate(0,-65)
 hSilk(t,boy,stage,turn,max(0,emotion),max(0,-emotion),down,turn*4.06,.18*pitch,blink,talk,tears)
 pop()
 if pose in ('pin','chin'):arm(-1)
 pop()
def doubleX(left='z',right='h',a=.17,b=.31,pose='rest',pose2='rest',size=.96):
 q=E(.13,.81,V)
 for h,role,em,p in [(-1,left,a,pose),(1,right,b,pose2)]:
  tall=role in ('f','m','a') or Y>=3 and role in 'phzojr'
  k=size*(.88 if tall else 1.)
  y=450-(101 if tall else 0)
  starPlayer(T0,role,270+h*132,y,k,L(-.06,em,q),-.66*h,-1.74 if not tall else 2.5,6*(-h)*q,p,q,voiceX() if h<0 else 0)

def familyB(j,u):
 if N!=402 or j<=2:return _savedFamilyB(j,u)
 t=T0
 phase=t*3.08
 centerX=271+11.3*sin(phase+.33)
 dist=103+11*cos(phase)
 jointY=432-29*sin(phase-.27)
 # 牵手的腕点固定在两人中间，脚下每半拍换重心。
 for d in (-1,1):
  k=.73 if d<0 else .764
  x=centerX+d*dist;y=810-678*k
  tilt=-d*3.8*cos(phase)
  a=(centerX-x)/k+36*d;b=(jointY-y+4)/k
  starPlayer(t,'z' if d<0 else 'j',x,y,k,.78,-d*.83,1.5,tilt,'waltz',(a,b),step=.6)
 # 两手齐抵同一锚点后交握，右手四指压在左手指背
 push(centerX,jointY,1,4*sin(phase))
 for sign in [-1,1]:
  push();c.scale(sign,1)
  path('M15 -6 Q24 -11 34 -9 L38 -3 Q31 10 29 15 Q20 9 12 11Z',rainbow(21,-9,24,11,'77351a','ca7844','d08b52','914721','6d361b'))
  pop()
 inked('M-30 -8 Q-12 -18 -2 -10 L16 -2 L4 11 Q-7 16 -28 8',rainbow(-3,-12,-2,12,'6f3118','d99057','eeaa6d','ae5b31'),'592313',1.1)
 inked('M26 -9 Q15 -13 -2 -7 Q-16 -3 -10 5 Q1 14 25 8',rainbow(4,-9,9,12,'a35a31','dc955a','9d4c25'),'4d2416',1.)
 for i in range(4):
  knuckle(t,9+i,-5.2+i*3.7,4.6,19-i,3+i*.71,1,i)
 knuckle(t,14,-9,7,21,-9,.55,3)
 pop()
 for r in range(11):leaf((84*r+38*t)%579-18,(t*68+123*r)%965,.45+.16*cos(r),92*t+91*r,t)
