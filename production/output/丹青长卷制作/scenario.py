# 每集一行分镜。数字是本集独立动作的段号，其余为角色表演及道具镜头。
storyboard={}
for source in sorted(box.glob('季*.txt')):
 for line in source.read_text('utf8').splitlines():
  if not line.strip() or line.startswith('#'):continue
  detail,shots,poem,talk,*etc=line.split('|')
  key,hero,env,prop=detail.split()
  key=int(key);shots=shots.split()
  assert len(shots)==10,(key,shots)
  quotes={int(a[0]):a[1:] for a in talk.split('/') if a}
  storyboard[key]=(hero,env,prop,shots,poem,quotes,etc)
def prepareStory(d):
 global propX,boards,currentMood
 hero,env,propX,boards,poem,quotes,rest=storyboard[N]
 tracks=[]
 for j,cmd in enumerate(boards):
  action=cmd.split('/')[-1][0]
  ca={'?':'cloth','!':'heart','+':'wind','=':'-','~':'cloth','@':'cloth','-':'cloth','&':'step','^':'cloth','%':'step','*':'paper','>':'wood','<':'cloth','_':'wind','.':'wood',';':'-','#':'gear','/':'-','|':'-','(':'step',':':'cloth'}
  tracks.append(ca.get(action,'wood' if I!=2 else 'wind'))
 if rest:
  for event in rest[0].split():tracks[int(event[0])]=event[1:]
 currentMood=([-.16,-.42,.32,-.29,.11,-.19][U%6] if I<2 else .67)
 return hero,env,poem,' '.join(tracks),quotes
def scenePoster():
 roomX(setting,amb=.13 if I<2 else .032)
 if N in (310,312):
  lightFete(3 if I!=2 else 1,.86,True)
  return
 v=(U+2*I)%5
 if N==450:v=3
 if N in (720,721,722):
  if N==720:
   starPlayer(T0,'z',345,398,1.34,.25,-.59,4,-4,'heart',1)
   starPlayer(T0,'g',117,492,.89,.73,.68,-3,6)
   tableX(719)
   push(266,690,1,-7);boxX(0,0,337,244,'ffebb8','b57332');brushBird(17,8,1.11,.96)
   path('M33 8 Q30 -61 103 -99 L94 -69 L117 -75 L60 -4','b52222',1,4)
   pop()
  else:
   if N==722:
    starPlayer(T0,'z',169,433,1.01,.56,.43,3,5,'heart',1)
    starPlayer(T0,'h',389,353,1.09,.57,-.58,4,-4,'chin',1)
   else:
    starPlayer(T0,'h',342,354,1.16,.56,-.62,4,-5,'rest',0)
    starPlayer(T0,'b',105,519,.91,.63,.57,-3,6)
   tableX(739,I!=2)
   pony(264,802,1.06,1,0)
   if N==722:sparrow(241,617,.71,1,True,1,-1)
   else:timepiece(417,733,.96,57,2.86)
  return
 if v==0:
  propsil(415,226,.68)
  starPlayer(T0,lead,293,476,1.57,currentMood,-.46,2,-4.6,'heart',.91)
  obj(propX,163,714,1.15,-8)
 elif v==1:
  starPlayer(T0,lead,371,469,1.27,currentMood,-.67,1.4,-4,'heart' if lead=='z' else 'watch',.95)
  tableX(705,I!=2);obj(propX,169,630,1.33,2)
 elif v==2:
  starPlayer(T0,lead,289,461,1.4,currentMood,-.17,3,3)
  tableX(715,I!=2);obj(propX,263,680,1.19,-2)
 elif v==3:
  starPlayer(T0,lead,222,451,1.65,currentMood,.51,4,4,'chin',.98)
  tableX(747,I!=2);obj(propX,384,690,1.06,8)
 else:
  starPlayer(T0,lead,313,496,1.45,currentMood,-.56,4,-4,'rest')
  obj(propX,186,695,1.19,-9)
 if Y>=6 and I!=2:glow(116,519,167,'fc9d44',.17)
def propsil(x,y,k):
 for j in range(3):leaf(x+31*j,y+27*j,k*(.97-.17*j),36*j+17,j*.72)
def makeShot():
 global spotX
 z=boards[J];spotX=setting
 if '/' in z:spotX,z=z.split('/',1)
 mode=z[0];who=z[1:] or lead
 u=E(.11,.87,V);t=T0
 roomX(spotX,amb=(.137 if I<2 else .046))
 if mode.isnumeric():
  globals()[['','','schoolShot','youthShot','workShot','familyShot','socialShot','lateShot','lastShot'][Y]](int(z),u)
  return
 if mode in '+-?!~=^':
  p,fin,look,hand={'+':(.06,.82,-.8,'heart'),'-':(.08,-.6,3.4,'rest'),'?':(-.1,-.25,-4,'chin'),'!':(.1,-.81,3.2,'heart'),'~':(-.46,-.94,3.7,'heart'),'=':(.04,.12,2.4,'rest'),'^':(.06,.36,-4,'hand')}[mode]
  if '!' in who:who=who.replace('!','') or lead;hand='pin' if who=='z' else 'watch'
  if '.' in who:who=who.replace('.','') or lead;hand='rest'
  sign=(-1)**(J+I+U)
  k=1.52 if hand=='hand' else 1.65+.16*((U+J)%4)
  x=328 if hand=='hand' else 275-sign*21
  portraitX(who,p,fin,look,hand,sign*.66,x,412+(J%3)*13,k,None,.94 if mode=='~' else 0)
 elif mode in '&:':
  a,b=who[0],who[1]
  doubleX(a,b,.59 if mode==':' else -.31,.58 if I==2 or mode==':' else -.27,'heart' if mode==':' else 'rest','wave' if mode==':' and J%2 else 'rest',.93)
 elif mode=='%':
  actor=who[0];sign=1 if (J+U)%2 else -1
  grown=Y>2 and actor not in 'gb'
  x=270+sign*(u-.5)*421
  starPlayer(t,actor,x,361 if grown else 472,.71 if grown else .93,.47 if I==2 else -.24,.78*sign,1,sign*4,'rest',0,step=1)
 elif mode=='_':
  if len(z)>1:obj(who,262,569,1.1)
  else:
   for j in range(4):leaf(167*j-135+224*u,297+76*cos(j*6)+260*u,.43+.18*j,j*87+231*u,t+j)
 else:
  q=z[1:] or propX
  if mode=='@':
   hero=lead
   if ',' in q:hero,q=q.split(',');q=q or propX
   starPlayer(t,hero,268+7*sin(pi*u),366 if Y<3 else 341,1.16 if Y<3 else 1.07,(.71 if I==2 else -.48)*u,-.23,1+4*u,-5*u,'heart' if J%2 else 'rest',u,voiceX())
   tableX(666,I!=2);obj(q,250+18*u,655+4*sin(2*t),1.1,-4+4*u)
  elif mode==';':
   obj(q,270,488,1.48+.24*u,6-11*u)
  elif mode=='*':
   tableX(317)
   embraceX(270,610-132*u,1.5,lambda:obj(q,0,0,1),-6+6*u)
  elif mode=='#':
   tableX(214)
   for j in range(9):
    v=E(.061*j,.2+.074*j,V)
    if v:obj(q,94+177*(j%3),309+j//3*218-667*(1-v),.65,2*cos(j))
  elif mode=='>':
   tableX(228,I!=2)
   obj(q,256,431,1.5,-4)
   pointX(473-194*u,777-253*u,1.29,-34,1,u)
  elif mode=='<':
   tableX(503,I!=2)
   obj(q,258,498,1.23+.16*u,4-6*u)
   foreX(262,937-201*u,1.37,-8,1,.11+.51*u,.19,lead,0,lead=='h')
  elif mode=='.':
   tableX(574,I!=2)
   obj(q,270+19*sin(u*pi),512-8*sin(t*1.29),1.65+.19*u,-5+6*u)
  else:raise ValueError((N,z))
def phaseX(p,u):
 f=p+u
 return f
def crowdX(n=5,y=728,k=1,bend=0,shade=False):
 for j in range(n):
  x=44+((j*193+73*U)%476);q=.64+.44*((j*7)%n)/n
  silhouette(x,y+40*sin(j*26),k*q,4*sin(T0*1.4+j)+bend,shade or j%3==0)
def silhouette(x,y,k=1,tilt=0,side=False,colr='172234'):
 push(x,y,k,tilt)
 inked('M-41 63 Q-105 29 -79 -60 L-85 -74 L-47 -83 L-60 -98 Q-26 -115 27 -94 Q87 -105 82 -31 Q96 28 51 60 L52 76 Q128 93 132 161 L151 514 L-141 540 L-119 129 Q-113 91 -45 76Z',colr,'46617a',1.4)
 path('M-81 -44 Q-68 -93 -25 -90 L-56 -67 L-33 -74 L-59 -46Z M-42 75 Q-15 103 48 76 L51 86 Q23 114 -44 88Z','45607a',.41)
 if side:ov(0,-71,51,51,colr)
 pop()
def cardX(x,y,k,text,minor='',redline=False,angle=0):
 push(x,y,k,angle)
 rect(-96,-131,218,285,'211121',.41,4)
 boxX(0,0,216,285,'ffe1aa','753025',4,3)
 boxX(0,0,198,269,'ffe6b6','b5552b',2,1.47)
 if minor:writeX(minor,0,-86,min(21,170/len(minor)),'673524')
 for j in range(6):ln(-81,-57+28*j,81,-57+28*j,'c86b46',.52,1)
 if text:writeX(text,0,17,min(48,184/len(str(text))),'a02420' if redline else '223347',True)
 if redline:goldMarkD(54,88,.86)
 pop()
