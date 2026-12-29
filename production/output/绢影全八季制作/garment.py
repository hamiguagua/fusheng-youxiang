# 衣身、衣袖、扣袢。两段袖片沿肘腕组成的空间曲线弯折。
clothMain[:]=['982f18','213946','66352a','192a2e','963a1b','202d36','29312b']
clothDeep[:]=['42120e','101b20','301816','0f1417','471713','121b23','131712']
clothLit[:]=['cc622e','56717d','9f6444','345249','cd6329','566161','566349']
clothLine[:]=['d49d52','bb975c','c09150','ad894b','c5823e','aa8957','be8647']
def bodySilk(t,boy,adult,arms=False,style=0):
 boy=int(bool(boy))
 X=[337,920][boy];Y=46 if adult else 680
 screenL=221 if adult else 168;H=(311 if adult else 194)
 m=H/(560 if adult else 505)
 dx=screenL/(342 if adult else 330)
 push(0,60 if adult else 58)
 c.scale(dx,m)
 c.translate(-X,-Y)
 if not arms:
  body='M-81 -3 L86 -3 L114 44 L161 78 Q173 112 157 215 L140 319 L146 421 L151 582 L-160 582 L-145 437 L-141 265 Q-174 197 -161 82 L-108 48Z'
  c.save();c.translate(X,Y)
  c.clipPath(shape(body),doAntiAlias=True);c.translate(-X,-Y)
 c.drawRect(s.Rect.MakeLTRB(X-257,Y-18,X+253,Y+H/m+13),keyedSilk('衣身'))
 if not arms:c.restore()
 pop()
def grownCoat(t,boy,age):bodySilk(t,boy,True)
def coat61(t,boy,wind=0):bodySilk(t,boy,False)
def torso(t,boy,wind=0):bodySilk(t,boy,False)
def older4(t,who,x,y,k,tilt,talk=0,liang=False,doze=0,down=0,grave=0,mate=0):
 boy=who==1;age=10 if who==0 else 9
 push(x,y+1.71*sin(2.11*t+who),k,tilt*.49+1.053*sin(1.66*t+who))
 bodySilk(t,boy,True,True)
 hSilk(t,boy,age,.12*sin(t*.87+who)-.27*max(-1,min(1,(x-266)/124)),mate*.7,grave,down,0,tilt*.51,blip(t%7,.93+.42*who,4.11,6.12)*(1-doze),talk,0)
 pop()
def family(t,who,x,y,k,tilt,talk=0,liang=False,doze=0,down=0):
 older4(t,who,x,y,k,tilt,talk,liang,doze,down,.16 if I!=2 else 0,.72 if I==2 else .21)
def bigSister(t,x,y,k,joy,lower,gaze=0,say=0,tilt=0):
 push(x,y+1.3*sin(2.56*t),k,tilt*.81)
 rect(-72,223,144,146,'312324')
 bodySilk(t,False,False,True)
 hSilk(t,False,11,.14*gaze,joy,lower,2*lower,gaze,.52*tilt,blip(t%7,.61,2.8,6.),say,0)
 pop()
def sideFace4(t,x,y,k,tilt,adult=False,blink=1,blow=0,grin=0,look=0):
 push(x,y,k,tilt)
 hSilk(t,True,9 if adult else 1,1.,grin,.16,look,6,0,blink,blow,0)
 pop()
def piping(x,y,k,ang,d):
 push(x,y,k,ang)
 r=37.8
 rect(-r,-3,2*r,38,grad(-r,0,r,0,clothDeep[d],clothMain[d],clothLit[d],clothMain[d],clothDeep[d]),1,3)
 for h,u in ((1,2),(6,1.3),(29,1.4)):
  stroke(-r,h,-13,h+3,14,h+3,r,h,clothLine[d],.79,u)
 pop()
@lru_cache(5)
def rollPaint(z):
 pn=s.Paint(AntiAlias=True);pn.setShader(buildSilk('衣身',1))
 return pn
def flatArm(a,b,c0,w1,w2,d,z=0):
 boy=d in (1,3,5);young=d<=1
 ox=[412,988][boy];top=870 if young else (398 if boy else 241)
 if young and not boy:ox=409
 if d==4:top=870;ox=403;young=True
 if d==2:top=870;ox=403;young=True
 verts=[];uv=[];cols=[];idx=[]
 n=8
 for j in range(n):
  q=j/(n-1);r=1-q
  X=a[0]*r*r+2*r*q*b[0]+c0[0]*q*q
  Y=a[1]*r*r+2*r*q*b[1]+c0[1]*q*q
  u=r*(b[0]-a[0])+q*(c0[0]-b[0]);v=r*(b[1]-a[1])+q*(c0[1]-b[1])
  scale=max(.01,(u*u+v*v)**.5);u/=scale;v/=scale
  W=(w1*r+q*w2)*(1+.047*sin(11*q))
  for h in range(5):
   value=.5*h-1
   verts.append((X+value*W*v,Y-value*W*u))
   uv.append((ox+4*q+value*25,top+q*(235 if young else (145 if boy else 241))))
   m=(.679,.972,1,.865,.51)[h]
   cols.append(0xff000000+int(m*255)*65793)
   if j and h:
    i=j*5+h;idx.extend((i-6,i-5,i,i-6,i,i-1))
 c.save()
 c.clipPath(s.Path().addCircle(a[0],a[1],w1*.999),doAntiAlias=True)
 c.drawImageRect(texSilk('衣身'),s.Rect.MakeXYWH(ox-27,top,55,64),s.Rect.MakeXYWH(a[0]-w1,a[1]-w1,2*w1,2*w1),lintex)
 c.restore()
 vo=s.Vertices.MakeCopy(s.Vertices.kTriangles_VertexMode,verts,uv,cols,idx)
 c.drawVertices(vo,rollPaint(1),s.BlendMode.kModulate)
 if a[0]<0:
  c.drawPath(s.Path.Polygon([verts[i] for i in range(0,len(verts),5)],False),paint('f6ad54',.4,.91))
def baby(t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
 a=sin(3.13*t)
 push(x,y+a*1.26,k,twist+.91*sin(t*1.23)+(1.03*sin(11*t)*cry))
 ov(0,117,127,244,'1c0e0c',.42)
 push(0,0,.312)
 c.scale(1+.009*a,1+.007*a);c.translate(-472,-340)
 c.drawRect(s.Rect.MakeWH(941,1672),keyedSilk('襁褓'))
 # 下眼睑保持贴住眼球，睁眼时睑裂从睫毛线延展。
 for i in [-1,1]:
  push(472+80*i,340);c.scale(i,1)
  op=max(.0,min(1,blink*(1-.88*cry)))
  if op>.009:
   ph=s.Path().moveTo(-38,1).cubicTo(-19,3-29*op,19,7-32*op,38,-2).cubicTo(16,9+9*op,-12,7+12*op,-38,1).close()
   c.drawPath(ph,paint(grad(-7,-17,3,15,'4d2719','c09062','dbaa7a','764126')))
   c.save();c.clipPath(ph,doAntiAlias=True)
   ix=arSilk(gaze*.17)*i*13.;iy=1.2-3*a
   ov(ix,iy,19,20,grad(ix,-12,ix,18,'150e0a','261512','67391b'))
   ov(ix,iy-1,12,14,'100c09');ov(ix-5*i,iy-5,3.8,3.41,'fff0c5',.8)
   c.restore();stroke(-38,1,-19,3-29*op,19,7-32*op,38,-2,'391b10',1,4.51)
  pop()
 if cry>.006:
  r=(.55+.43*sin(12*t))*cry
  ov(476,441,28+9*cry,3+34*r,grad(467,419,485,466,'421409','32100b','7d221e','ce6541'))
 if emotion>.04:
  stroke(439,440-11*emotion,457,438+10*emotion,485,443+11*emotion,513,440-11*emotion,'731e0c',min(1,emotion),3.45)
 pop();pop()
windowChild=baby
def elder61(t,x,y,k,turn,smile=0):
 older4(t,0,x,y,k,turn,0,0,0,0,0,smile)
def forefather(t):
 cam(270,455,1.36+.18*E(0,5,t))
 stageSilk(7,t,.17,False)
 push(254,461+5*sin(.77*t),1.26,2-6*E(.2,3.7,t))
 bodySilk(t,True,True,True)
 hSilk(t,True,10,-.084,.0,.38,4,-1,3,blip(t,1.17,3.72),0,0)
 pop()
 oldhand(t,345-69*E(.2,4.75,t),745+43*E(.3,5.43,t),.998,13+4*cos(.91*t))
 glow(98,576,287,'ff9934',.23+.044*cos(4.1*t));pop()
def kidCloth(boy):
 d=int(bool(boy))
 return clothDeep[d],clothMain[d],clothLit[d],clothDeep[d]
def backHair(t,angle):
 push(0,.8*sin(1.9*t),1,angle)
 ov(0,-18,105,105,grad(-99,-60,58,47,'412311','221711','150f0c','130d0c'))
 for j in range(87):
  h=sin(j*36.36); q=96*h
  stroke(19*h,-116+7*cos(j*2.67),q,-111,q*1.17,-39,q*.87,66-34*h*h+6.5*cos(j*4.317),'ae7340' if j%4 else '0e0d0c',.12+.05*sin(j),1.45)
 pop()
# 同桌、小妹、少年同伴的发型与主角分开。继续沿用每个镜头已标定的足底和腕部位置。
if 'starPlayer' in globals():
 import inspect
 actorText=inspect.getsource(starPlayer)
 actorText=actorText[:actorText.index(" if person=='j':")]+actorText[actorText.rindex(" if pose in ('pin','chin'):forearm(-1)"):]
 actorText=actorText.replace("agedHead(t,boy,age,turn,joy","agedHead(t,boy,11 if person in ('r','j') or person=='g' and N not in (62,92) else age,turn,joy")
 exec(compile(actorText,'腕部与群演','exec'),globals())
