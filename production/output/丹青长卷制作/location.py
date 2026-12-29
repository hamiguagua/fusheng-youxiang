# 照城场景。实拍画幅外再留出微小摇移，前景雨丝、叶影、飞尘与灯芯独立变化。
def valley(day=1,water=0,city=0):
 mist='f9c964' if day else '779aab'
 rect(0,0,540,960,rainbow(0,0,0,700,*(['66acbb','f9d792','ffdd78','dfa742'] if day else ['0b1743','2a5493','71657d','db8545'])))
 ov(386,193,65,65,'fff5bf' if day else 'ffdf69');glow(381,200,145,'ffef9c',.41)
 for i in range(6):scrollD((i*183+72)%590,97+48*i,.51+.17*(i%3),mist,.76,i%2)
 for j,co in enumerate(['87b3a0','518a7e','2a716e'] if day else ['566888','304e69','17374e']):
  pts=[(-90,681)]+[(i*42-48,369+j*73+61*sin(2.07*i+1.64*j)+37*sin(i*.74)) for i in range(17)]+[(650,760)]
  poly(pts,co)
  for a,b in zip(pts[2:15],pts[3:16]):
   x,y=a;v,w=b
   if y<w:poly([(x,y),(v,w),(x+16,y+43),(x+29,y+107)],mist,.27)
 if city:
  for i in range(12):
   x=i*53-37;top=306+((i*211+N*27)%267)
   rect(x,top,52,721-top,'274859' if day else '14203b')
   rect(x,top,10,721-top,'285264')
   for u in range(3):
    for j in range(int((664-top)/24)):
     rect(x+13*u+14,top+14+j*24,7,14,'ffe890' if (i*j+u+N)%5 in (1,3) else '54778b',.78)
   ln(x+2,top,x+52,top,mist,.8,2.8)
 if water:
  rect(0,604,540,356,rainbow(0,601,0,960,*(['6ca596','287a82','1c596c'] if day else ['244358','173246','0e1b39'])))
  for j in range(56):
   x=(j*113)%540;y=602+6.5*j
   ln(x-56,y,x+21,y,'f5e58e' if x>316 and x<430 else '94ccae',.49,1.33+j*.034)
 elif city:boardsD(652,day,day)
 else:
  rect(0,611,540,349,rainbow(0,651,0,959,*(['bdc35d','799447','215755'] if day else ['21505a','163641','182135'])))
  path('M52 962 Q472 760 191 625 Q378 751 327 778 Q275 887 441 964Z','f5cd70' if day else '476576')
  for j in range(90):
   x=(j*153.1)%544;y=623+3.81*j
   if 130<x<368:continue
   push(x,y,.19+(y-640)*.002,-j%11)
   path('M0 0 L-24 -38 Q-6 -27 -2 -16 Q-2 -49 13 -58 L4 -21 L21 -34 L3 -1Z','13605a' if j%2 else '488443')
   if j%5==1:petal61(-5,-38,.95,j,'e75b28' if j%3 else 'f9ce52')
   pop()
def branchX(x,y,k,rev,day=True):
 push(x,y,k);c.scale(rev,1)
 inked('M-116 -99 Q36 56 121 61 Q261 46 306 3 Q279 51 251 63 Q342 87 383 60 Q331 109 211 79 Q113 103 47 106 Q5 149 -75 82Z','53242c')
 path('M-48 30 Q77 124 188 65 L119 81 L178 61 Q51 71 2 28Z','aa4430')
 for i in range(13):
  a=i*27;y0=69+15*cos(i*1.03)
  ln(a,y0,a+26,y0+36*sin(i),'471d31',1,4)
  for j in range(4):
   push(a+20*cos(j*1.4+i),y0+24*sin(i+j),.51+.29*cos(j+i),41*i+29*j)
   if day:crest(0,-8,1.45,0,'f3b637' if j%2 else '9da734','636034')
   else:petal61(0,0,1.88,54,'d33124' if j%2 else 'ea874d')
   pop()
 pop()
def railX(y,day):
 for x in range(-25,570,79):
  boxX(x,y,16,147,'962c24','521f2b')
  ov(x,y-75,14,13,'e5a945');ov(x,y-82,9,8,'ffdb6e')
 for j in (-1,1):boxX(270,y+41*j,612,17,'cc5025','581e24',2)
def tableX(y=645,wood=1):
 rect(0,y,540,961-y,rainbow(0,y,0,962,*(['bd6137','7e3129','321728'] if wood else ['fadf99','cf8f42','914021'])))
 ln(0,y,540,y,'3c1826',.98,9);ln(0,y+6,540,y+6,'f8bd61',.86,3.1)
 for j in range(8):
  yy=y+21+45*j
  ln(0,yy,540,yy,'3e1724',.43,1.2);ln(0,yy+1.9,540,yy+1.9,'eb985a',.64,1.2)
  for u in range(4):
   x=151*u-53+46*sin(u+j*23)
   stroke(x,yy+21,x+57,yy+9,x+103,yy+33,x+147,yy+14,'f3ba6b',.17,1.65)
def prosceniumX(light=True):
 rect(0,0,540,62,'381529');rect(0,55,540,17,'8c281d');rect(0,69,540,4,'edb548')
 for x,d in [(0,1),(540,-1)]:
  push(x,0);c.scale(d,1)
  rect(-7,0,41,960,'511e2f')
  rect(0,0,21,960,'b23321');rect(6,0,4,960,'ed7343')
  carved(24,77,97,1)
  if light:ringD(73,187,.64)
  pop()
def slateRoom(day,style):
 if style=='courtyard':gates(day);return
 if style=='store':shopD();return
 if style=='clock':M.shop();return
 if style=='moon':sceneryD(0);return
 if style=='bright':shutterD(12);return
 if style=='garden':sceneryD(2);return
 if style=='lane':yardmoonD();return
 if style=='corridor':sceneryD(1);return
 if style=='bed':shutterD(31);return
 if style=='families':shutterD(20);return
 if style in ('river','hills','street','dock','tree','park','flat'):
  valley(day,style in ('river','dock'),style=='street')
  if style not in ('flat','hills'):branchX(-7,21,1.2,1,day)
  if style=='dock':railX(670,day);tableX(745)
  if style=='tree':
   path('M-10 104 Q104 317 3 815 L135 824 Q57 664 86 494 Q137 305 69 204 Q175 187 248 72 L44 107Z','45232b')
   path('M60 340 Q80 572 24 763 L56 748 Q97 384 60 340 M35 209 Q67 215 66 310Z','986045')
   branchX(554,-42,1.44,-1,day);branchX(26,66,1.45,1,day)
  return
 if style=='desk':
  tableX(-11);rect(14,0,8,960,'4c201f',.54);rect(517,0,8,960,'482022',.54);return
 if style=='door':
  rect(0,0,540,960,'381221')
  for d in (0,1):
   boxX(134+272*d,441,262,902,'961d26','391328',10)
   for i in range(7):
    for j in range(3):ov(41+89*j+271*d,89+119*i,9,9,'e59225');ov(40+89*j+271*d,86+119*i,5,5,'ffdb73')
   x=186+168*d;ov(x,430,41,41,'591920');ov(x,430,34,34,'e58536');ov(x,475,46,54,'f3bb52',1,11)
  return
 if style=='stage':
  sceneryD(1);rect(0,0,540,960,'6f051c',.35)
  ov(270,375,227,227,'f3a937',.23);ov(270,375,219,219,'efc360',.85,2.8)
  for sign in (-1,1):
   push(270,0);c.scale(sign,1)
   path('M-85 -5 Q15 214 184 339 Q148 689 132 911 L285 910 L295 -24Z','781328')
   path('M39 0 Q41 136 189 315 Q120 187 83 0Z M194 336 Q243 452 269 731 L241 731 Q219 498 192 429Z','c02929')
   path('M-39 0 Q67 217 184 307 M190 347 Q173 539 148 762','f6bb49',1,3)
   ringD(148,153,.86);pop()
  tableX(752);return
 city=style in ('office','train','city','night','lift','house')
 if city:
  valley(day,False,True)
  rect(0,0,540,657,'366379',.17)
  for x in range(2,573,133):
   rect(x,0,9,672,'14223b');rect(x+2,0,2,671,'8eb0a6')
  if style=='train':
   for yy in [0,530]:boxX(270,yy,635,147,'194856')
   for sign in [-1,1]:
    x=270+sign*239;rect(x-19,0,38,721,'1c3b4b')
   boxX(270,632,590,159,'75403a');boxX(270,739,600,60,'27263a')
  else:
   rect(0,633,540,63,'152740');boardsD(673,day,0)
   rect(0,0,540,52,'112032')
   if style=='house':prosceniumX(False)
   if style=='lift':
    for side in (-1,1):
     x=270+213*side;boxX(x,429,178,954,'4a6570','213246')
     for j in range(3):rect(x-34+j*29,0,4,942,'83aba4')
    boxX(270,111,156,54,'0c2531')
  return
 if style in ('room','rain','shelf','newyear'):
  if day:sceneryD(2,0,-72,540,883)
  else:sceneryD(0)
  for j in range(6):
   x=54+87*j;rect(x,0,6,596,'3d1e29')
  for y in (105,451,510,553):rect(0,y,540,9,'40202b')
  rect(0,562,540,119,'552328')
  prosceniumX(style in ('newyear','shelf'))
  if style=='shelf':
   for side in (0,1):
    for j in range(4):
     for i in range(5):
      h=64+(i*17%27);x=side*418+12+i*21
      boxX(x,241+112*j-h/2,20,h,['914732','124853','663047','a28e53','cd542c'][i],'271832')
      rect(x-6,252+112*j-h,12,30,'ffe2ab')
     rect(side*418,241+j*112,122,11,'7a3520')
  boardsD(668,day,day);return
 # classroom 或 school
 if style=='school':
  gates(1)
  for x in (49,491):
   boxX(x,410,72,680,'762827','35172a');rect(x-24,70,9,679,'ca4629')
  boxX(270,203,251,87,'194451','edbd63',5,4)
  writeX('照城小学' if Y<=2 else '照城中学',270,221,44,'ffdb83',True)
  return
 rect(0,0,540,674,'e6aa55' if day else '815035')
 rect(0,514,540,199,'155566')
 boxX(270,322,515,369,'155557' if day else '163745','572620',6,14)
 boxX(270,101,184,53,'fae0a3','8d3024')
 writeX('照城小学' if Y<=2 else '照城中学',270,112,26,'96351c')
 for j in range(15):
  x=j*35
  ln(x,535,x,702,'1b3838',1,2);ln(x+3,533,x+3,675,'407270',1,1.42)
 rect(0,508,540,17,'73301d');rect(318,499,59,9,'fffac1')
 boardsD(666,day,0)
 if style=='class':
  for y in (669,833):
   for j in range(3):
    x=178*j+88
    for xx in [-62,62]:rect(x+xx,y,13,121,'48212a')
    boxX(x,y-19,124,93,'ae5829','542625')
    boxX(x,y,171,37,'da8b39','662920')
def layerX(style,day=None):
 global c
 if day is None:day=I==2 or style in ('school','garden','bright','class','park','tree','hills')
 key=(style,bool(day))
 if key not in platesX:
  save=c;surf=s.Surface(1080,1920);c=m.c=M.c=surf.getCanvas();c.clear(col('14263b'));push(0,0,2)
  slateRoom(day,style);pop()
  assert c.getSaveCount()==1
  platesX[key]=surf.makeImageSnapshot();c=m.c=M.c=save
 c.drawImageRect(platesX[key],s.Rect.MakeWH(540,960),s.SamplingOptions(s.FilterMode.kLinear))
def roomX(st,light=None,amb=.1):
 if st.startswith('+'):st=st[1:];light=True
 elif st.startswith('-'):st=st[1:];light=False
 layerX(st,light)
 if amb:tint('0a172e',amb)
 if st in ('garden','hills','tree','park','river','dock','bright','courtyard','flat','school'):
  for j in range(9):
   x=(N*7+j*153+T0*14+49*sin(j+T0*.7))%641-50;y=(T0*(28+j*2)+j*131)%1060-65
   leaf(x,y,.32+j%3*.14,64*j+26*T0,j+T0,True)
 elif st in ('corridor','moon','rain','bed','room','newyear','shelf','office'):
  glow(360,232,195,'fbedac',.127+.045*cos(T0*1.71))
  if st=='rain':rain(T0,89,.64)
 else:dust(T0,21,.29)
def board(t,e,zone=0):roomX(setting,amb=.15)
