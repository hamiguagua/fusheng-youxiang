def mapX(x,y,k=1,clear=False,q=1):
 push(x,y,k)
 if not clear:boxX(0,0,279,283,'ffe7af','772327')
 else:rect(-136,-141,272,282,'a8cacc',.74,5)
 for j in ([-1] if clear else [-1,0,1]):
  z=j*116
  pts=[(27*sin(4*pi*l/44)+z*sin(l*pi/44),100-191*l/44) for l in range(45)]
  goldTrace(pts,q,['2b7281','b63325','769636'][j+1],6,1,False)
  if j==1:petal61(94,27,1.62,9)
  if j==-1:ov(-71,-28,12,12,'bb381f')
 boxX(0,-98,38,31,'d65229');poly([(-29,-113),(0,-132),(29,-113)],'401529')
 pop()
def mudX(x,y,k,z):
 push(x,y,k)
 turn=sin(z*9)
 c.scale(1+.24*turn,1-.24*turn)
 for j in (-1,1):
  ov(21*j,23,23,14,'723021')
  push(28*j,-32,1,j*(39+56*turn))
  ov(0,24,13,34,'a74422');pop()
 ov(0,-17,47,58,'bb5426');ov(3,-71,52,46,'e4893b')
 for j in (-1,1):ov(17*j,-72,4.5,6,'3b1720')
 stroke(-13,-53,-3,-50+turn*11,4,-50+turn*11,19,-54,'7f2422',1,3)
 push(0,-104,1,turn*18)
 inked('M-43 8 Q-39 -22 0 -17 L17 -28 L18 -14 Q46 -20 48 7Z','903524')
 pop();pop()
def schoolShot(sj,u):
 t=T0;i=N;day=I==2;f=sj+u
 if i in (100,102):
  if sj==0:
   pts=[(254,192),(251,232),(236,293),(190,341),(154,369)]
   goldTrace(pts,min(1,u*2),'fff6cb',8,.87,u<.5)
   if u>=.5:goldTrace([(244,239),(267,294),(323,355),(358,371)],2*u-1,'fff6cb',9,.84)
   return
  if sj==5 and day:
   starPlayer(t,'z',275,427,1.26,.79,.49,-5,3,'hand',u)
   paperbird(t,141+302*u,721-519*u,.54,-22)
   return
  tableX(-5);chalkGrid(218,454,1,0,0)
  if sj in (2,3,4,5) and day:
   x=778-323*(u if sj==2 else 1)
   boxX(x,454,211,262,'ffe8b5','c39166',1)
   if sj==2:pointX(x-36,561,1.12,-51,1,u,'m')
  if sj==1:
   goldTrace([(134,516),(212,453),(133,401),(235,428),(318,396),(341,407),(309,436),(268,475),(200,481),(134,516)],u,'155a66',4,.96)
  elif day or sj<4:
   push(232,446,1);c.scale(-1,1)
   brushBird(0,0,.96,1 if sj<4 and day else (1-u if sj==3 else 1));pop()
   if sj==2 and not day:pointX(557-202*u,413,1.17,-92,-1,u,'m')
   if sj==3 and not day:
    x=385-221*u;boxX(x,451,76,143,'e2b670','713f2c',13)
    pointX(x,472,1.34,-51,1,.74)
   if sj==4 and day:goldTrace([(278,433),(405,385),(517,373),(459,416),(357,453),(271,458)],u,'175569',4,.81)
  else:
   goldTrace([(214,355),(207,432),(173,494),(121,537)],min(1,u*2.04) if sj==4 else 1,'232035',10,.97,sj==4 and u<.49)
   if sj==5 or u>=.49:goldTrace([(210,414),(240,478),(299,527)],1 if sj==5 else 1.96*(u-.49),'232035',11,.93,sj==4)
   if sj==5:ln(88,588,88+260*u,588,'b3201c',.78,3)
 elif i==101:
  if sj in (0,3):
   x=-66+729*u
   for j in range(4):obj('旗',56+143*j,364,.43)
   if sj==3:crowdX(7,584,1.03)
   runner(t,x,769,.89,(t*1.52)%1)
  elif sj in (1,2):
   starPlayer(t,'h',269,361-76*(u if sj==1 else 1),.74,.91,-.3,-3,6,'both',1)
   older4(t,1,272,562,1.173,3,.33,True)
   for d in (-1,1):
    push(269+111*d,617-57*(u if sj==1 else 1),.61)
    inked('M-21 -89 L18 -98 L32 2 L-27 4Z','203556')
    shoe(0,0,.92,2,True);pop()
  else:
   crowdX(8,514,1.54);starPlayer(t,'h',262,483,1.49,-.35,.89-1.68*u,0,7-14*u,'rest');obj('旗',81,594,.71)
 elif i in (110,112):
  if i==112 and sj>=2 and sj<=4:
   if sj==2:
    seedTree(374,570,1.74,-3)
    for j in range(18):petal61(374+91*sin(j*23)+37*u,296+67*cos(j*7)+280*u,.54,j,'ffb926')
   if sj==3:starPlayer(t,'s',111+277*u,477,.79,.7,.5,-4,4,'hand',u)
   if sj==4:catX(259,609,1.36)
   return
  if sj==6:
   doubleX('g','s',.79,.83);catX(238,784,.72);return
  tableX(27);mapX(259,468,1.48,False,1 if sj!=0 else u)
  if sj==1:pointX(122+116*u,533-207*u,1.18,-34,1,.22)
  if i==110 and sj>=2:
   x=268+541*(1-u) if sj==2 else 268;mapX(x,468,1.49,True)
   if sj==3:pointX(498-271*u,742-309*u,1.19,-51)
   if sj==4:glow(231,459,202,'dc7039',u*.39)
  if sj==5:
   for j in range(3):obj('红花',129+j*131,554+17*sin(j+t),.41)
 elif i==111:
  end=min(1,(sj+u)/4.05)
  rect(0,158,540,571,'90412b')
  for j in range(12):ln(0,160+45*j,540,160+45*j,'ffc481',.5,2)
  obj('全家福',270-242*end,426-189*end,1.23-.67*end,-11*end)
  for j in range(8):
   v=E(j*.44,.45+j*.44,f)
   if v:obj('奖状',173+209*(j%2),342+134*(j//2)-690*(1-v),.7+j*.01,17*(1-v))
  if sj==4:pointX(112,617-291*u,1.15,6,-1,.7,'h')
 elif i in (120,122):
  tableX(647)
  if sj==0:
   mudX(268,551,2.01,u*1.14)
   restPalm(401-91*u,634,1.41,-55,1,.33+.41*u)
  else:
   for j in range(5):
    v=f if day else max(0,3.69-f)
    mudX(68+j*102,623+21*sin(j*2),.77,(j*.91+.61)*min(1,v))
    if day and sj>=3:
     boxX(67+j*102,719,95,41,'ffe4a2','6e3424')
     writeX(['歪歪','小满','长脚','豆子','困困'][j],67+j*102,726,21)
   if sj==2:pointX(58+419*u,697,.89,-35)
   if sj==4:glow(268,413,216,'f6c776',.26*u)
 elif i==121:
  if sj==0:
   for j in range(3):starPlayer(t,['s','b','h'][j],88+j*188,498-76*(j==1),.56,.36 if j<2 else -.38,-.49,0,-6)
   for j in range(3):obj('金牌' if j==1 else '银牌',88+j*188,592-76*(j==1),.3)
  else:
   tableX(476)
   u0=0 if sj==1 else u if sj==2 else 1 if sj==3 else 1-u
   push(267,456,1.7,7*u);c.scale(max(.022,abs(cos(u0*pi))),1)
   obj('金牌',0,0)
   if u0>.5:
    ov(0,27,65,65,'f9c85a');writeX('方林',1,41,39,'983425',True)
   pop()
   pointX(395-141*u,649,1.4,-47,1,.6,'h')
 else:schoolB(sj,u)
def catX(x,y,k=1):
 push(x,y,k)
 stroke(-22,38,-127,46,-131,-52,-87,-39+21*sin(T0*3.1),'64302b',1,23)
 ov(1,0,58,74,'e2772b')
 inked('M-48 -62 L-57 -132 L-11 -99 L22 -98 L62 -120 L57 -53 Q49 -9 4 -9 Q-47 -14 -48 -62Z','f89633')
 for d in (-1,1):
  ov(20*d,-59,10,9,cream);ov(d*19,-59,5,9,ink)
  ov(19*d,61,14,15,cream)
  ln(21*d,-40,82*d,-45,ink,1,2);ln(21*d,-36,87*d,-28,ink,1,2)
 ov(0,-43,5,5,'b0392a');pop()
def schoolB(sj,u):
 i=N;t=T0;f=sj+u
 if i==130:
  if sj==0:
   tableX(121);cardX(261,490,1.45,'100','语 文',True);penX(247+105*u,526-114*u,.87)
  else:
   if sj>1:older4(t,2,153,311,1.41,12,.07)
   starPlayer(t,'z',297,441,1.37,.48-.6*E(2,5,f),-.56,-1,-4)
   x=272+7*sin(t*2);y=666+(1-u)*142 if sj==1 else 670
   cardX(x,y,.8,'100','语 文',True,2*sin(t*6) if sj>=3 else 0)
   if sj>=3:
    v=1 if sj>3 else u
    for d in [-1,1]:foreX(270+d*(112+210*(1-v)),732,1.19,-68*d,d,.29,.21,'m')
 elif i in (131,151):
  if i==131 and sj in (0,1,2):
   tableX(603);push(263,477,1.59,-9)
   if sj==2:bumpFist(t,-73,-18,1.1,1,1,False,.2,True)
   else:foreX(0,117,1.32,-4,1,u,.41*(1-u),'b' if sj==0 else 'h')
   pop()
  else:
   for j in range(2):
    x=185+181*j+(92 if j else -98)*E(3.3,5,f) if i==131 else 68+j*190+142*u
    y=728-j*94
    push(x,y,.94,-29 if i==151 else 19)
    c.scale(.67,1.47);ov(13,75,75,98,'080f21',.58)
    ov(13,168,52,41,'080f21',.6);pop()
    starPlayer(t,'h' if j==0 else 'b',x,y-314,.74,-.23 if j==0 else -.52,.61 if j else -.53,4,4,'rest',0,step=.87)
   if sj==5 and i==151:shoe(151+258*u,704,1.67,-8)
 elif i in (132,161,162,171):
  tableX(170)
  if sj==0 and i in (132,161):
   timepiece(270,449,2.74,13,t/24,True);pointX(581-188*u,473,1.09,-84,-1,.5);return
  if i in (162,171) and sj>=2:
   if i==171 and sj==2:
    obj('盒',322-667*u,413+381*u,1.37,52*u)
    foreX(472-218*u,527,1.18,-68,-1,.41,.12,'f');return
   light=E(3.13,4,f) if i==162 else E(4.13,5,f)
   if sj==2:timepiece(227,421,1.5)
   layerX('bed',False)
   if sj>=4:
    starPlayer(t,'s',336,436,1.44,.51,-.58,5,6);tableX(690);obj('书',313,734,1.11,-7)
   tint('050d21',.77-.63*light)
   obj('灯',113,461,1,0,light)
   glow(123,368,296,'ffbc46',light*.61)
   if sj==3 and i==162 or sj==4 and i==171:pointX(430-226*u,569,1.17,-74,-1,u,'h')
   return
  rect(22,245,502,511,'fff1c4' if i==132 else '8b3d27',.94,4)
  for j in range(8):
   z=E(j*.227,.5+.227*j,f-.47)
   x=L(265,92+j%4*113,z)
   y=L(459,359+178*(j//4),z)
   if i==161 and sj>=3:
    q=E(j*.1,.37+j*.1,f-3.16)
    x+=507*q;y+=132*q*q
   gearX(x,y,.7+.19*sin(j),z*167+32*t*(1-z))
  if i==161 and sj==3:
   push(-170+748*u,491,1,8)
   boxX(-22,-162,34,612,'8a3821')
   for j in range(34):ln(1,132,-166+j*10,252,'efb047',1,5)
   pop()
  elif sj<3:pointX(93+311*u,554,1,-44,1,u,'h')
  elif i==161:gearX(266+106*u,700,1.61,447*u)
 elif i==140:
  if sj in (2,3):
   cardX(222,448,1.63,'7 + 8 =','算 术')
   if sj==2:penX(231+92*u,565-22*sin(pi*3*u),.87)
   else:writeX('15',303,565,51,'243149',True,u)
   return
  boxX(270,459,417,581,'f7d695','932523')
  writeX('红 榜',270,262,53,'a8151e',True)
  q=u if sj==1 else float(sj>1)
  for j,nm in enumerate(['方  林','余  照','夏  蓉','何  同']):
   y=360+89*j+(q*89*(1 if j==1 else -1) if 0<j<3 else 0)
   writeX(nm,292+(1 if j==1 else -1)*84*sin(pi*q),y,34)
   writeX(str(j+1),115,360+89*j,25,'c03124')
  if sj==4:pointX(292,634-134*u,1.33,-44)
  if sj==5:glow(270,414,253,'ffc948',u*.49)
 elif i in (141,152,160):
  roomX('board',True)
  gap=E(1.7,3.5,f)
  if i==141:
   starPlayer(t,'h',273,481,1.03,.51-.92*E(2,4,f),-.31,-1,2)
   for j in (-1,1):
    x=269+j*(400-243*gap+361*E(3,4.8,f))
    starPlayer(t,'s' if j>0 else 'b',x,469,.94,.24,-j*.51,2,3,step=.68)
    obj('椅',270+j*(334-186*gap),704,.78)
   if sj>=2:obj('椅',276,746,.91)
  else:
   alt=i==152;z=E(1.91,3.77,f)
   if not alt and sj>=1 or alt and sj>=3:
    x=270-118*(1-z)
    if alt:starPlayer(t,'g',272,384+69*z,.77,.71,.47,-1,-5,'heart',.5)
   for j in (-1,1):
    x=267+j*(97+73*z)
    if alt or j<0 or sj==0:starPlayer(t,'z' if j==-1 else 's' if alt else 'g',x,501,.81,.29 if alt else -.42,-j*.46,1,3,step=.23)
    obj('课桌',x,701,.75)
   if alt and sj>2:obj('凳',268,676,.61)
   if i==160 and sj==4:obj('画',416,660,.53,6)
 elif i==142:
  layerX('river',True)
  for j in range(4):
   x=(142 if j==0 else j*103)+117*sin(1.2+u*pi)+43*cos(j+t*.45)
   if sj>2 and j==0:x=417-251*E(3,5,f)
   y=679+j*61+9*sin(t*2+j*4)
   if j==0 or j==3 and sj<5:sparrow(x,y-35,.44,4)
   obj('船',x,y,.56,6*sin(t+j))
  if sj==4:pointX(222,576+75*u,1.04,148,1,u,'h')
 elif i in (150,172):
  if i==150 and sj<2:
   if sj==0:starPlayer(t,'z',262,382,1.68,.71,.43,4,5);obj('红花',523-224*u,658,.55)
   else:foreX(261,858-261*u,1.96,0,1,.12,.41,'z')
   return
  lean=58*E(.25,1,f) if i==172 else 58
  if i==172:lean*=1-E(1.7,3.3,f)
  seedTree(277,668,1.47,lean)
  if i==172 and sj>=2:
   for j in range(min(3,sj-1)):
    x=141+155*j;z=u if j==sj-2 else 1
    ln(x,787,x+(277-x)*z,787-251*z,'562320',1,16)
    ln(x,787,x+(277-x)*z,787-251*z,'e8a44d',1,9)
  if i==150 and sj>2:foreX(185-236*E(4,5,f),766,1.12,39,1,.35,.17,'z')
  if i==172 and sj>4:sparrow(246,371,.7,6*sin(t*3))
 elif i==170:
  if sj in (0,1,2,5):
   crowdX(6,560,1.51)
   for j in range(6):
    v=E(.12*j,.12*j+.39,f-1 if sj<4 else 1.61)
    foreX(33+94*j,1160-683*v+51*sin(54*j),.86,8*sin(j),1 if j%2 else -1,.13,.13,'b' if j%2 else 'g')
  else:
   a=E(3.14,4.84,f);starPlayer(t,'z',358,476,1.39,-.38,.48*cos(7*f),-3,3,'hand',a)
 elif i==180:
  if sj<3:
   tableX(94)
   for d in [-1,1]:
    q=E(.24,1.81,f)
    push(270+d*166*q,421+177*q*q,1.47,d*35*q)
    c.save();c.clipRect(s.Rect.MakeXYWH(-134 if d<0 else 0,-144,135,308));obj('画',0,0);pop()
    pointX(d*85,76,1.01,-53*d,d,.68);pop()
  else:
   cardX(241,437,1.43,'','值日记录')
   if sj==4:penX(168+112*u,493-9*sin(pi*u),.86)
   if sj==5:foreX(277,699,1.92,3,1,.86,.04,'z');poly([(278,596),(316,462),(358,554)],'fedb94')
   if sj==6:glow(218,511,139,'fff8bd',u*.71)
 elif i==181:
  tableX(121);cardX(239,459,1.64,'','作业本')
  if sj>0:
   obj('标签',265,481,1.21)
   v=E(1.66,3.21,f) if sj<=3 else u
   obj('标签',265+101*v,481-244*v,1.21,-34*v)
   pointX(377+101*v,498-244*v,1.03,-68,1,v)
 elif i==182:
  if sj in (0,1):starPlayer(t,'z',353,482,1.06,.04,.12,-3,-3,'wave',u)
  x=163+205*u;y=434-241*E(1,5,f)+79*sin(5*V)
  stroke(x,y+45,x-134,y+219,247,632,143,927,'f9dc99',1,2)
  obj('风筝',x,y,.92+.31*sin(t*.76),19*sin(t*1.99))
  if sj>=3:
   starPlayer(t,'m',147,486,.63,.58,.41,-7,6)
   starPlayer(t,'z',375,634,.55,.71,-.41,-7,-6,'wave',u)
