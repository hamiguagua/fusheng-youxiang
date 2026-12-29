"""镜头上的独立表演处理。所有位置和表情从各自的原分镜求值。"""
import inspect as _inspect
def reblock(name,changes,ref=None):
 if name not in globals():return
 text=_inspect.getsource(globals()[name])
 if ref is not None:text=text.replace('def '+ref+'(','def '+name+'(',1)
 for old,new in changes:
  if old not in text:raise ValueError((name,old[:50]))
  text=text.replace(old,new)
 exec(compile(text,'重排分镜/'+name,'exec'),globals())
def recoveryRun(far,q,ph,t,scale,x,U):
 if N not in (101,71) or scale<.1:return U
 # 支撑区间中，鞋底相对地面不动。脚离地后从上次足印沿弧线到下次着地处。
 hz=1.52 if N==101 else 1.32
 a,b=shotClock[J:J+2]
 def pos(d):
  h=(T0+d/hz-a)/(b-a)
  return -66.+729.*E(.11,.87,h) if N==101 else -335.+791.*E(.11,.86,h)
 if q<=.41:heel=pos(.205-q)
 else:
  r=(q-.41)/.59
  heel=L(pos(.205-q),pos(1.205-q),r*r*r*(10+r*(6*r-15)))
  heel-=8.*scale*sin(pi*r)**2
 delta=(heel-x)/scale
 speed=abs(pos(.135)-pos(-.135))
 # 起跑和出画处减小幅度。避免起跑后手臂先突然抡向背面。
 if abs(delta)>68.:delta=motionMath.copysign(68.+19.*tanh((abs(delta)-68.)/19.),delta)
 return L(U*.28,delta,E(.1,17.,speed))
if 'runner' in globals() and (N>=60 or N in (41,42)):
 reblock('runner',[
  ('deg=8+61*sin(q-.4)-47*far*(1-abs(sin(q-.4)))**1.5','deg=7+48*sin(q-.40)-15*far*cos(q-.40)**2'),
  ('fore=deg+72','fore=deg+76+5.4*cos(q-.61)'),
  ('lift=sin(pi*sat((q-.41)/.59))','lift=sin(pi*sat((q-.41)/.59))**1.51'),
  ('A=(U,-21-57*lift)','U=recoveryRun(far,q,ph,t,scale,x,U)\n        A=(U,-21-54*lift)'),
  ('b=sqrt(max(0,86**2-(z/2)**2))','b=sqrt(.5*((86**2-(z/2)**2)+sqrt((86**2-(z/2)**2)**2+11000.)))'),
 ])
if N==20 and 'argue' in globals():
 reblock('argue',[
  ('a if sin(3*z)*i>0 else 0','a*E(-.28,.28,sin(3*z)*i)'),
 ])
if N>=60:
 # 手机里的两人从互指到手抚胸口。先把手自然放在身侧，再换手势。
 def screenAct(t,q,d):
  phase=3.69*t-.29*d
  if q<.463:
   return 'point',(.69+.224*sin(phase)+.041*sin(1.57*phase))*(1.-E(.14,.447,q))
  return 'heart',E(.482,.867,q)
 reblock('workShot',[
  ("701-58*(r//3)-339*(1-v),.51,21*cos(r)","701-58*(r//3)-(835-58*(r//3))*(1-v),.51,21*cos(r)-8*sin(pi*v)"),
  ("if q>.87:ov(84+52*r,656-11*k,26,9,'d17722');ov(84+52*r,650-11*k,26,9,'efc04d')","if q>.1:\n      gain=E(3.16+.21*r+.052*k,3.348+.21*r+.052*k,f);y0=650-11*k-58*(1.-gain);ov(84+52*r,y0+6,26,9,'d17722',gain);ov(84+52*r,y0,26,9,'efc04d',gain)"),
  ("if j>4:pointX(92+308*u,633,1.29,141,1,u,'f')","if j>4:pointX(92+308*(1-u if j==6 else u),633+554*(1-E(.0,.19,V))*(j==5),1.29,141,1,u,'f')"),
 ])
 reblock('workB',[
  ("if j<2:foreX(82,681,1.34,53,1,.47-.4*u)","if j<2:foreX(82+6.8*sin(pi*u),681-11*sin(pi*u),1.34,53+3*sin(pi*u),1,.47-.4*E(.08,.49,f))"),
  ("if q:\n    x=267+cos(r*5.4)","if q or not r:\n    x=267+cos(r*5.4)"),
  ("(-139 if r else 568)*(1-q)","(-139 if r else 568+32*(1-E(.0,.077,q)))*(1-q)"),
  ("if j==1:pointX(316,b+29,1.61,-73)","if j==1:pointX(316+464*E(.706,.981,V),b+29+68*E(.706,.981,V),1.61,-73)"),
  ("for r in range(19):rect(178+r*10,b-46,2+r%5,21,'361f28')","for r in range(19):rect(178+r*10,b-46,2+r%5,21,'361f28',E(.05+r*.015,.2+r*.015,V) if j==3 else 1.)"),
  ("ln(77,470+261*u,457,470+261*u,'fe4323',.87,4)","scan=u if j%2 else 1-u;ln(77,470+261*scan,457,470+261*scan,'fe4323',.87*(E(.0,.18,V) if j==3 else 1.),4)"),
  ("'heart' if q>.5 else 'point',q or abs(sin(t*5))","*screenAct(t,q,d)"),
  ('270+95*d,649+12*d,1.21,-87*d,d,.39,.14','270+(95+311*(1-E(.01,.248,V) if j==4 else 0))*d,649+12*d+23*sin(pi*u),1.21,-87*d+1.7*sin(t*1.87),d,.39,.14'),
  ("if j>=4:obj('画',271,726-217*q,.82,-7)","if j>=4:obj('画',271,726-217*q+592*(1-E(.0,.235,V) if j==4 else 0),.82,-7)"),
  ('q=E(1,3.82,f) if j<=4 else .94-.76*E(5,8,f)','q=E(1,3.82,f) if j<=4 else 1.-.82*E(5,8,f)'),
 ])
 reblock('schoolB',[
  ("if sj>=2:obj('椅',276,746,.91)","if sj>=2:obj('椅',276,746+(414*(1-E(.0,.25,V)) if sj==2 else 0),.91)"),
  ("if i==160 and sj==4:obj('画',416,660,.53,6)","if i==160 and sj>=4:obj('画',416,660,.53,6)"),
  ("x=163+205*u;y=434-241*E(1,5,f)+79*sin(5*V)","x=163+205*(1-u if sj==4 else u);y=434-241*E(1,5,f)+79*sin(1.01*t+.71)"),
  ("pointX(430-226*u,569,1.17,-74,-1,u,'h')","pointX(430-226*u+512*(E(.711,.983,V) if i==171 else 0),569+129*(E(.711,.981,V) if i==171 else 0),1.17,-74,-1,u,'h')"),
 ])
 # 文字按输出帧锁住，两个曝光时刻仍分别计算纸张与手指的运动。
 def fixedNumber(value):
  global _numberKey,_numberValue
  key=(N,J,int(T0*60+.00001))
  if globals().get('_numberKey')!=key:
   _numberKey=key;_numberValue=value
  return _numberValue
 reblock('lateB',[
  ("for r in range(11-int(q*10)):boxX(262,377-r*5,291,299,'ffe3a2','9c4b2d')","digit=fixedNumber(q)\n  for r in range(11-int(digit*10)):boxX(262,377-r*5,291,299,'ffe3a2','9c4b2d')"),
  ("1+int(11*q),11+int(17*q)","1+int(11*digit),11+int(17*digit)"),
  ("13750+int(38*q)*1147","13750+int(38*digit)*1147"),
  ('penX(209+59*u,684+9*sin(22*u),.88)','penX(209+59*u+491*(1.-E(.0,.195,V)),684+9*sin(22*u)-65*(1-E(.0,.195,V)),.88)'),
 ])
 reblock('lastB',[
  ("if j==6:glow(256,613,163,'ffbd59',.19)","if j==6:glow(256,613,163,'ffbd59',.19*E(.0,.25,V))"),
  ("if j==6:ov(243,791,41,19,'ffe095')","if j==6:ov(243,791,41,19,'ffe095',E(.0,.153,V))"),
  ("for r in range(3):ov(296,808,57+54*r+38*u,14+13*r,'ffcf67',.6,3)","for r in range(3):ov(296,808,57+54*r+38*(1-u if j==6 else u),14+13*r,'ffcf67',.6,3)"),
  ('fishingX(319-77*u,484,1.47,-13)','fishingX(319-77*(1-u if j==3 else u),484+3.1*sin(t*1.51),1.47,-13)'),
 ])
 reblock('fastWatch',[
  ('832-814*((u+.125*j)%1)','1044-1128*((u+.125*j)%1)'),
 ])
 reblock('bridgeline',[
  ('push(x,y,1,(1-a)*15*(-1)**j)','push(x,y,max(.0001,E(0.,.148,a)),(1-a)*15*(-1)**j)'),
 ])
 reblock('chalkLine',[
  ("for j in range(int(5*u)):","for j in range(5):"),
  ("petal61(x,yy-28,.62,23*j,'f5bf62','e95334')","if 5*u>j+.64:petal61(x,yy-28,.62*E(j+.64,j+1.,5*u),23*j,'f5bf62','e95334')"),
 ])
 reblock('schoolShot',[
  ("goldTrace(pts,min(1,u*2),'fff6cb',8,.87,u<.5)\n   if u>=.5:goldTrace([(244,239),(267,294),(323,355),(358,371)],2*u-1,'fff6cb',9,.84)","chalkSign(pts)"),
  ("goldTrace([(214,355),(207,432),(173,494),(121,537)],min(1,u*2.04) if sj==4 else 1,'232035',10,.97,sj==4 and u<.49)\n   if sj==5 or u>=.49:goldTrace([(210,414),(240,478),(299,527)],1 if sj==5 else 1.96*(u-.49),'232035',11,.93,sj==4)","brushSign(sj)"),
  ("v=E(j*.44,.45+j*.44,f)","v=E(j*.44-(.047 if j>=6 else 0.),.45+j*.44,f)"),
  ("342+134*(j//2)-690*(1-v)","342+134*(j//2)-max(690,471+134*(j//2))*(1-v)"),
 ])
 reblock('sparrow',[
  (' t=T0\n if perch:'," t=T0\n landing=N==722 and isinstance(perch,float)\n settle=E(.76,.995,perch) if landing else float(bool(perch))\n if settle>.001:"),
  ("ln(j,3,j-4,29,'50222a',1,3);ln(j-11,29,j+8,29,'582929',1,3)","ln(j,3,j-4,3+26*settle,'50222a',1,3);ln(j-4-7*settle,3+26*settle,j-4+12*settle,3+26*settle,'582929',1,3)"),
  ("-14+3*sin(t*3.8) if perch else 16+64*flap*sin(t*16)","L(16+64*flap*sin(t*16),-14+3*sin(t*3.8),settle)"),
 ])
 reblock('riverRoad',[
  ('push(277-328*q,451-347*q,1,-24+33*q)','push(277-328*q-298*E(.65,1.,q),451-347*q-435*E(.62,1.,q),1,-24+33*q)'),
  ('sparrow(541-314*a,247+185*a,.77,6*(1-a),a>.92,.98,-1)','sparrow(630-403*a,247+185*a-18*sin(pi*a),.77,6*(1-a),float(a),.98,-1)'),
  ('129+((t*61+r*111)%695),.41+.093*(r%4),r*17+138*u,t)','-34+((t*61+r*111)%1028),(.41+.093*(r%4))*E(.0,.182+.01*r,V),r*17+138*u,t)'),
  ("glow(253,456,242,'ffcf4a',.23)","glow(253,456,242,'ffcf4a',.23*E(.0,.47,V))"),
  ('silhouette(262+257*d,711,.97,-4*d,True','silhouette(262+(257+118*(1-E(.0,.283,V) if j==6 else 0))*d,711,.97,-4*d,True'),
  ('(r*81+133*u)%593','(r*81+133*f)%593'),('r*97+124*u,t','r*97+124*f,t'),
 ])
 reblock('oldDinnerPlate',[
  ('jarCup(266,591+39*u,1.7)','jarCup(266+483*(1-E(.0,.229,V)),591+39*u+29*(1-E(.0,.229,V)),1.7)'),
  ("ov(248,481+241*u,6,12,'ffca63');ov(248,481+241*u,3,6,'fff5bf')","ov(248,481+241*u,6,12,'ffca63',E(.188,.274,V));ov(248,481+241*u,3,6,'fff5bf',E(.188,.274,V))"),
 ],'dinnerX')

 # 单镜内的入画和离画用手腕或道具本身走完，不做画面叠化。
 def slip(begin=.18,finish=.82):
  return 1-E(.0,begin,V)+E(finish,1.,V)
 def letFamilyPass(t,scene):
  # 两个路人留在画框两侧，其余人陆续走远。姿态和身份贯穿原有的连续机位。
  tt=(t-shotClock[3])/(shotClock[5]-shotClock[3]) if scene<3 else V
  for index in (3,1,5,0,4,2):
   x0=44+((index*193+73*U)%476)
   side=-1 if x0<266 else 1
   endx=(18 if side<0 else 530) if index<2 else (-211 if side<0 else 754)
   start=(.15,.39,.03,.49,.28,.58)[index]
   amp=(.52 if index<2 else .367)
   opening=E(start,start+amp,tt)
   x=L(x0,endx,opening)
   if scene==3:
    if index>1:continue
    x=L(endx,-244 if side<0 else 784,E(.18+.12*index,.77+.08*index,V))
   if x< -195 or x>730:continue
   k=1.21*(.64+.44*((index*7)%6)/6)
   beat=t*(6.44+.112*index)+1.3*index
   y=611+40*sin(index*26)+3.84*sin(beat)*sin(pi*opening)
   silhouette(x,y,k,4*sin(t*1.4+index)+2.8*side*sin(beat*.5),index%3==0)
 reblock('phoneX',[
  ("ov(26,37-99*v,28,28,'ffe57e')","ov(26,(145-296*v) if N==261 else (37-99*v),28,28,'ffe57e')"),
  ("for j in range(6):starpaper(62*sin(j*22+t12(T0)),32-130*((v+j/6)%1),10,59*j)","for j in range(6):\n   z=(v+j/6)%1;starpaper(62*sin(j*22+t12(T0)),32-130*z,10,59*j,.5,E(.0,.088,z)*(1-E(.911,1.,z)))"),
 ])
 reblock('youthShot',[
  ("if w>0:ln(x-77,586+18*n,x-77+142*w,609+18*n,'fff3cc',.94,15)","if w>0:ln(x-77,586+18*n,x-77+142*w,586+18*n+23*E(.0,.18,w),'fff3cc',.94*E(.0,.049,w),15)"),
  ('elif i in (211,242):',"elif i in (211,242):\n  if i==211 and j in (1,2):u=E(shotClock[3]+.11,shotClock[5]-.2,t)"),
  ('if i==211:crowdX(6-int(u*4),611,1.21)','if i==211:letFamilyPass(t,j)'),
  ("if j>=5:tint('100e28',.31)","if j>=5:tint('100e28',.31*(E(0.,.231,V) if j==5 else 1.))"),
  ("foreX(434-58*v,1027-441*v,1.31,-23,1,.29,.14,'z')","foreX(434-58*v,1027-441*v+(124*E(.84,1.,V) if j==4 else 0.),1.31,-23,1,.29,.14,'z')"),
 ])
 reblock('youthB',[
  ("glow(x,y,119,'ff9826',.62);ov(x,y,23,23,'ffc748')\n    heartX(x,y,.26)","pulse=E(.0,.26,f*3-h) if h else 1.\n    glow(x,y,119,'ff9826',.62*pulse);ov(x,y,23,23,'ffc748',pulse)\n    if pulse>.0001:heartX(x,y,.26*pulse)"),
  ("for n0,q in enumerate(words):\n     if f>n0+.52 and not(i==271 and n0==4):writeX(q,-26,27*n0-43,19,'142444',True)\n    if j<5:penX(-46+83*u,-43+27*j,.68,E(.72,.91,V))","inkChoices(j,words)"),
  ("x=-68+n0*32;h=19+(n0*47)%93","x=-68+n0*32;h=(19+(n0*47)%93)*(E(.0,.725,V) if j==n0+2 else 1.)\n     if j<n0+2:continue"),
  ("if j==n0+2:penX(x,42-h*u,.59)","if j==n0+2:penX(x+211*E(.78,1.,V),42-h-83*E(.78,1.,V),.59)"),
  ("if j==5:obj('信',332,699,.43)","if j==5:obj('信',332,699+351*(1-E(.0,.204,V)),.43)"),
  ("x=424-740*u","x=424-740*u+(252*(1-E(.0,.307,V)) if j==5 else 0)"),
  ("if j>3 and i!=232:crowdX(5,784,.93)","if j>3 and i!=232:crowdX(5,784+(395*(1.-E(.0,.211,V)) if j==4 and i==241 else 0),.93)"),
  ("if j==5:boxX(112,279,239,92,'144361','fff1bc');writeX('←  车站',111,292,36,'fff2b5')","if j==5:push(-297*E(.774,1.,V),0);boxX(112,279,239,92,'144361','fff1bc');writeX('←  车站',111,292,36,'fff2b5');pop()"),
  ("if j==6:crowdX(6,832,.67)","if j==6:crowdX(6,832+362*(1-E(.0,.18,V)),.67)"),
  ("for a in range(9):boxX(30+a*61,818-61*u,64,41,'c95325','672728')","for a in range(9):boxX(30+a*61,818-61*(1-u if j==6 else u),64,41,'c95325','672728')"),
  ("x=55+r*77-13*u","x=55+r*77-13*(1-u if j%2==0 else u)"),
  ("if i==262:pointX(285+57*u,701,1.06,-21)","if i==262:pointX(285+57*(1-u if j==2 else u),701,1.06,-21)"),
 ])
 reblock('drawingPair',[
  ("for d in [-1,1]:\n   p=[(-28,-98),(-55,-151),(-131,-196),(-175,-249),(-111,-237),(-46,-205),(-29,-155)]\n   v=E(.48*(d+1)/2,.51+.48*(d+1)/2,a)\n   if v>0:\n    goldTrace([(x+(d+1)*21,y-16*d) for x,y in p],v,'20706a',6,.92,v<.99,17)","wingStrokes(t)"),
  ("if j==5:pointX(315+57*u,578,.92,-49,1,0,'m')","if j==5:pointX(315+57*u+449*slip(),578+112*slip(),.92,-49-6*slip(),1,0,'m')"),
 ])
 reblock('scaleX',[
  ("for r in range(papers):boxX(5*cos(r),98-12*r,149,14,'ffe9af','b9602e')","for r in range(int(papers)):boxX(5*cos(r),98-12*r,149,14,'ffe9af','b9602e')\n   if N==391 and papers>int(papers):\n    r=int(papers);z=E(.0,1.,papers-r);boxX(5*cos(r)+236*(1-z),98-12*r-13*sin(pi*z),149,14,'ffe9af','b9602e')"),
  ("if extras:obj('信',0,56-12*papers,.64)","if extras:obj('信',0,56-12*(int(papers)+E(0.,.682,papers-int(papers))) if N==391 else 56-12*papers,.64)"),
 ])
 reblock('familyShot',[
  ("silhouette(((t*163+459*r)%832)-116,436+58*r,1.12,-21,True)","silhouette(((t*166+619*r+279)%1221)-439,436+58*r+4*sin(t*8+r),1.12,-19+1.8*cos(4*t+r),True)"),
  ("min(14,int(14*E(1.33,4.65,f)))","min(14.,14.*E(1.33,4.65,f))"),
  ("(97*r+133*u)%537,887-((r*53+202*u)%633),.61,r*67+89*u","(97*r+133*u)%614-37,994-((r*53+202*u)%1036),.61,r*67+89*u"),
  ("ln(269,291,269,618,'d52423',1,6)","seal=E(.0,.176,V) if j==5 else 1.;ln(269,291,269,291+327*seal,'d52423',seal,6)"),
  ("petal61(269,441,4.8,11*u)","petal61(269,441,max(.001,4.8*seal),11*(1-u if j==6 else u))"),
 ])
 reblock('_savedFamilyB',[
  ("wallPage(257,319,1.13,1+int(17*f)%12,1+int(57*f)%28)","tick=fixedNumber(f);wallPage(257,319,1.13,1+int(17*tick)%12,1+int(57*tick)%28)"),
  ("v=(f*4+r/6)%1\n    push(239-216*v+41*sin(6*v+r),431+494*v,.19+v*.57,89*v)\n    boxX(0,0,123,133,'f8d296','db873f');writeX(str(1+int(f*5+r)%29),0,23,63);pop()", "phase=f*4+r/6;v=phase%1;day=1+int(57*(floor(phase)-r/6)/4)%28\n    unfold=E(.0,.122,v)\n    if unfold<.0001:continue\n    push(239-216*v+41*sin(6*v+r),431+655*(.35*v+.65*v*v)+10*sin(9*v+r),(.19+v*.57)*unfold,89*v+9*sin(13*v+r))\n    c.scale(1.,.82+.18*cos(14*v+r))\n    boxX(0,0,123,133,'f8d296','db873f');writeX(str(day),0,23,63);pop()"),
  ("if v:gearX(273+((-1)**r)*(148+56*sin(7*r))*v,368+(363+51*cos(r))*v**1.48-64*abs(sin(v*2*pi)),.53,445*v)","if v>.0001:gearX(273+((-1)**r)*(148+56*sin(7*r))*v,368+(363+51*cos(r))*v**1.48-64*abs(sin(v*2*pi)),.53*E(0.,.19,v),445*v)"),
  ("shift*(.82-.56*((r-3)/4)**2)-499*(1-z)","shift*(.82-.56*((r-3)/4)**2)-826*(1-z)"),
  ('if j==4:penX(330,613-157*u,.81)','if j==4:penX(330+415*slip(.17,.75),613-157*u+38*slip(.17,.75),.81)'),
  ('if j==7:sparrow(419-192*u,351+31*sin(t),.71,1,False,.8,-1)','if j==7:sparrow(419-192*u+212*(1.-E(.0,.295,V)),351+31*sin(t),.71,1,False,.8,-1)'),
  ("tint(['3682c2','f1a84d','29746a','14182f'][min(3,j//2)],.091+.15*abs(sin(t*8)))","tint(mix('f1a84d','29746a',E(-.035,.10,j-4+V)) if 3<=j<=5 else ['3682c2','f1a84d','29746a','14182f'][min(3,j//2)],.091+.15*abs(sin(t*8)))"),
 ],'familyB')
 reblock('oldCrowdTable',[
  ("d=(-1)**r;x=271+d*(266-49*E(r,r+.61,f)-19*r)","d=(-1)**r;x=271+d*(266-49*E(r,r+.61,f)-19*r+(184+24*r)*(1-E(r,r+.289,f)))"),
  ('if j==6:scaleX(263,775,1.05,27,0)','if j==6:scaleX(263,775+461*(1-E(.0,.219,V)),1.05,27,0)'),
 ],'socialShot')
 reblock('templeX',[
  ("if level>.32:","if level>.285:\n  roof=E(.285,.356,level);push(0,-68);c.scale(1.,max(.0001,roof));c.translate(0,68)"),
  ("  if level>.68:","  pop()\n  if level>.645:\n   sign=E(.645,.722,level);push(0,-103);c.scale(1.,max(.0001,sign));c.translate(0,103)"),
  ("147*d,12,'f5ad44',1,3)","147*d,12,'f5ad44',1,3)\n   pop()"),
 ])
 reblock('socialB',[
  ('scrollD(90+183*r+41*u,201+85*r','scrollD(90+183*r+41*(1-u if j%2 else u),201+85*r'),
  ("if j<=4:boxX((612*v-96),711+49*sin(17*r),82,48,'745644','54332e')","if j<=4:boxX((722*v-96),711+49*sin(17*r)+(341*E(.72,1.,V) if j==4 else 0),82,48,'745644','54332e')"),
  ("for r in range(10):petal61((237*r+71*u)%554,(73*r+t*76)%893,.84,91*t)","for r in range(10):petal61((237*r+71*f)%604-32,(73*r+t*76)%1031-35,.84,91*t)"),
  ("ov(255,728+186*((t*.71)%1),8,13,'ec914e')","drop=(t*.71)%1;ov(255,728+262*drop**1.54,8,13,'ec914e',E(.0,.14,drop))"),
  ("if j>=3:pointX(146,698-61*q,1.09,31,-1,.2,'z')","if j>=3:pointX(146-(336*(1-E(.0,.201,V)) if j==3 else 0),698-61*q,1.09,31,-1,.2,'z')"),
 ])
 reblock('memoryTV',[
  ('(130*r+47*u)%548,(t*54+63*r)%918','(130*r+47*f)%604-32,(t*54+63*r)%1012-23'),
  ("for r in range(3):ov(233+r*24+11*sin(9*u+r),501-84*u,10,23,'fffae4',.47)","for r in range(3):\n   plume=(t*.287+r*.338)%1;ov(233+r*24+11*sin(9*plume+r),501-84*plume,10,23,'fffae4',.41*sin(pi*plume)**1.5)"),
  ("h=3 if i==592 and j==2 else 7+49*abs(sin(12*t+11*r))","h=L(7+49*abs(sin(12*t+11*r)),3,E(-.056,.089,j-2+V)) if i==592 else 7+49*abs(sin(12*t+11*r))"),
 ])
 reblock('inLaterYears',[
  ('  a=min(6,r+j)','  a=min(6,r+j);enter=0. if r else u'),
  (',u,age=',',enter,age='),
 ])

 # 手指先接近欠条边缘，再捏住，直到纸面抬起，避免整只手从纸后跳出来。
 def settleNote(q):
  z=E(.0,.28,V)
  push(273,552-q*86,1.51,0)
  dx=106+178*(1-z);dy=37+31*(1-z)
  for d in (-1,1):sheetHand(T0,dx*d,dy,1.03,d,False,.39+.49*z,True,True)
  boxX(0,0,219.21,(166+252*q)/1.51,'ffe8b1','b27b36')
  for d in (-1,1):sheetHand(T0,dx*d,dy,1.03,d,True,.39+.49*z,True,True)
  pop()
 reblock('lastShot',[
  ("if j<5:writeX('你' if r%2 else '为',0,9,21,'9d2b26',True)","if j<=5:writeX('你' if r%2 else '为',0,9,21,'9d2b26',True,1. if j<5 else 1.-E(.0,.27,V))"),
  ("boxX(273,552-q*86,331,166+252*q,'ffe8b1','b27b36')","if j<7:boxX(273,552-q*86,331*(E(.0,.201,V) if j==5 else 1),166+252*q,'ffe8b1','b27b36')"),
  ("if j==7:embraceX(273,475,1.51,lambda:boxX(0,0,218,289,'ffe8b1','be884c'))","if j==7:settleNote(q)"),
  ("a=pi*r/(3 if happy else 1);x=269+206*sin(a);y=638-137*cos(a)","a=pi*r/(3 if happy else 1);x=269+206*sin(a);y=638-137*cos(a)+(551*(1-E(.0,.195,V)) if happy and j==5 and r==j else 0)"),
 ])
 reblock('drawPairFinal',[
  ("goldTrace([(31,555),(106,411),(164,457),(259,321),(329,378),(397,264),(491,376)],q,'246561',7,.92,q<.99)","inkLake(t)"),
  ("goldTrace([(462,535),(389,502),(287,558),(264,589),(297,605),(349,609)],a,'48918c',9,.84,a<.98,21)",""),
  ("sparrow(145,358,.66,4,False,.93)","sparrow(145-243*(1-E(.0,.353,V)) if j==6 else 145,358+38*(1-E(.0,.353,V)) if j==6 else 358,.66,4,False,.93)"),
  ("obj('船',281,559,.47)","obj('船',281,559,max(.0001,.47*E(.001,.28,V)) if j==6 else .47)"),
  ("goldTrace(a,q,'a8231c',5,.93,j<6,19+6*sin(t*11)*(j==2))","inkSolo(a,t,(10.0,11.07,35.31,36.29),'a8231c',5,.93,19+4.1*sin(t*11)*(j==2)*(1-E(.76,.988,V)))"),
  ("goldTrace(pts,q,'b22521',5.6,.84,j<=2,21)","inkSolo(pts,t,(8.34,9.32,19.06,19.84),'b22521',5.6,.84,21)"),
  ('y=753-359*h','y=753-359*h+(415*(1-E(.0,.224,V)) if j==3 else 0)'),
  ("if j<6:pointX(x+113,y+24-31*h,1.03,-36,1,.31,'z')","if j<6:pointX(x+113+(483*E(.77,1.,V) if j==5 else 0),y+24-31*h,1.03,-36,1,.31,'z')"),
  ('827-(271*u+r*77)%687,.54,t*67+14*r','827-(271*u+r*77)%687,.54*E(.0,.2,V),t*67+14*r'),
 ])
 # 熄火从火苗根部开始，蜡烛按位置先后受风。数字的更替仍按原分镜发生。
 reblock('bowlX',[
  ("for a in range(5):ov(x+11*sin(2*T0+r+a),-81-(((T0*.33+a/5)%1)*95),12,23,'fff7d9',.26-a*.029)","for a in range(5):\n    mist=(T0*.33+a/5)%1;ov(x+11*sin(2*T0+r+a),-81-mist*95,9+4*mist,18+8*mist,'fff7d9',(.26-a*.029)*E(.0,.16,mist)*(1.-E(.71,1.,mist)))"),
 ])
 reblock('cakeX',[
  ("  rect(xx-5,-81+a,10,52,'bd2421')","  shift=E(0.,.12,V) if N==370 and J in (4,7,8,9) else 1.\n  if r<n-1 and n>2:xx=L(-84+r*168/(n-2),xx,shift)\n  grow=shift if r==n-1 else 1.\n  if grow<.0001:continue\n  push(0,-29+a);c.scale(1.,grow);c.translate(0,29-a)\n  rect(xx-5,-81+a,10,52,'bd2421')"),
  ("  if not out:\n   ov(xx,-95+a,6+1.3*sin(T0*8+r),14,'efa425');glow(xx,-96+a,49,'ffac27',.86);ov(xx,-91+a,3,9,'fff29d')","  end=46.813+.048*r+.025*cos(r*4.13)\n  alive=1-E(end-.119,end+.11,T0) if N==370 and J==9 else float(not out)\n  if alive>.0001:\n   push(xx,-81+a,alive,20*(1-alive)+2.7*sin(5*T0+r));ov(0,-14,6+1.3*sin(T0*8+r),14,'efa425');glow(0,-15,49,'ffac27',.86*alive);ov(0,-10,3,9,'fff29d');pop()\n  if N==370 and J==9:\n   haze=E(end,end+.84,T0);ov(xx+8*sin(pi*haze),-82+a-39*haze,1.8+2*haze,6+9*haze,'ffe0a2',.25*sin(pi*haze))\n  pop()"),
 ])

 # 输送架必须覆盖画面两端。齿轮与纸箱共用同一停止曲线，桶距和循环周期相等。
 def plantDrive(v):
  if v<=2.58:return v
  a=sat((v-2.58)/.34)
  return 2.58+.34*(a-a**3+.5*a**4)
 reblock('lateShot',[
  ("1+int(999*E(0,2.22,f))","1+int(999*E(0,2.22,fixedNumber(f)))"),
  ("(-1)**r*171*min(f,2.71)","(-1)**r*171*plantDrive(f)"),
  ("for r in range(5):boxX(113*r+108*((min(f,2.76)*2)%1)-75,661,106,91","for r in range(-1,8):boxX(113*(r+(plantDrive(f)*2)%1)-75,661,106,91"),
 ])
 # 钟面往最近的整圈靠拢。齿轮在指针调准时逐渐收到钟面后。
 if N==651:
  reblock('clocksRow',[
   ("timepiece(x,y,1.61,0,(1-a)*(r*2+t*.39)+a*4.27,True)","goal=4.27+12*round((2*r+(.5*(shotClock[J]+shotClock[J+1]))*.39-4.27)/12)\n   timepiece(x,y,1.61,0,(1-a)*(r*2+t*.39)+a*goal,True)"),
   ("if a<.92:gearX(x+62,y+53,.49,176*t)","if a<.997:\n    away=E(.65,.998,a);gearX(x+62-14*away,y+53-12*away,.49*(1.-away),176*t)"),
  ])
 # 两个摇摆的镜头共用同一阵风，银杏叶从画面上方陆续飘进来。
 reblock('gramSwing',[
  ("if j==7:\n  for r in range(15):leaf(49*r+73*u,((t*42+177*r)%941),.6,r*64+t*36,t)","if j>=6:\n  for r in range(15):\n   fall=t-shotClock[8]-.49*r-.16*sin(r*1.18);yy=-46+(84+13*sin(1.7*r))*fall+7*sin(fall*2.3+r)\n   if -38<yy<1000:leaf((r*211+124)%579-52+10*fall+17*sin(1.74*fall+r),yy,.49+.14*cos(r*7.5),r*64+fall*36+12*sin(fall*3.12+r),fall+r)"),
 ])
