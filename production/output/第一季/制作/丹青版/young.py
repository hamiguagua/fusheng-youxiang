# 同一双眼睛从襁褓接到四岁。额发先于金夹出现，红花、银杏和月牙取代襁褓的复杂织纹。
def baby(t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
 t=t12(t)
 push(x,y+1.6*cos(3.21*t),k,twist)
 other=boy and setId==30
 cloth='f39d25' if other else '0a7880' if boy else 'cc3222'
 crease='af4221' if other else '053f61' if boy else '831d30'
 bright='ffdf78' if other else '65c7a0' if boy else 'ff9137'
 ov(1,106,157,242,'38172c',.36)
 inked('M-139 92 Q-182 -102 -57 -126 C74 -161 166 -85 144 104 L137 222 C124 373 -123 370 -136 215Z',cloth,ink,2.7)
 ov(0,-2,138,134,ink)
 ov(0,-2,135,131,'ffe6aa')
 ov(0,-2,127,122,'eda057',1,2.1)
 for j in range(28):
  a=3.14159*(j/27)
  ov(130*cos(a),-125*sin(a),2,2,crease)
 path('M-124 -45 Q-113 81 -2 110 Q-95 108 -124 21Z M84 -94 Q130 -42 122 3 Q111 -58 84 -94','f2af5c')
 push(sin(t*.95)*2,2+2*cos(t*3.7+1)+cry*2*sin(t*11),1,4*sin(t*1.4)+2*cry*sin(t*12))
 for d in [-1,1]:
  push();c.scale(d,1);inked('M94 3 Q119 -19 117 10 Q117 33 99 33Z','ffb679','9a3227',1.73)
  path('M105 9 Q115 -1 111 15 Q110 9 108 11 L108 17','b2292a');pop()
 face='M-102 -9 C-108 -67 -69 -111 -3 -112 C60 -114 104 -68 103 -4 C123 45 75 99 0 100 C-58 101 -122 59 -102 -9Z'
 inked(face,'ffd392','6f1d25',2.06)
 path('M-103 10 Q-91 88 5 93 Q64 89 94 44 C70 118 -99 118 -103 10Z','f29752')
 for d in [-1,1]:
  rouge(65*d,34,35,24,-d*18,.89)
  if boy:
   for dx,dy in [(56,32),(64,27),(70,32)]:ov(d*dx,dy,1.43,1.48,'b6392b')
  else:ov(66,28,1.37,1.47,'852327')
 if boy:
  st='M-103 7 Q-112 -50 -77 -82 L-88 -86 Q-37 -123 -7 -111 Q17 -141 44 -118 Q25 -119 18 -109 Q95 -98 105 -8 Q87 -47 55 -55 Q76 -47 77 -29 Q38 -37 22 -61 Q17 -40 -13 -38 L-4 -52 Q-16 -35 -46 -39 Q-35 -43 -32 -61 Q-62 -51 -78 -51Q-97 -36 -103 7Z'
 else:
  st='M-102 7 Q-112 -84 -47 -105 Q14 -127 67 -91 Q107 -63 104 -1 Q85 -50 44 -53 L61 -42 Q21 -41 5 -59 C-7 -82 -10 -34 15 -47 Q1 -25 -14 -48 Q-27 -59 -58 -50 L-48 -60 Q-91 -51 -102 7Z'
 inked(st,hue,ink,1.54)
 path('M-81 -62 Q-59 -99 -22 -95 L-44 -83 Q-16 -96 14 -90 Q-11 -87 -19 -77 Q-45 -85 -81 -62 M28 -89 Q69 -86 84 -53 Q51 -81 28 -78Z','264a6c')
 if boy:
  path('M-4 -106 Q13 -134 29 -119 Q17 -122 12 -111Z','2e5471')
 else:
  path('M-27 -70 Q-11 -72 -6 -54 Q-18 -67 -27 -62Z','38607b')
 u=blink*(1-.79*emotion)*(1-min(1,cry*2.63))
 for d in [-1,1]:
  push(43*d,12,1,-3*d);c.scale(d,1)
  push(-1,-21,1,21*cry+8*emotion)
  path('M-14 1 Q-6 -8 14 -4 Q19 -2 19 0 Q-3 -4 -14 1','422224');pop()
  if u>.104:
   push(0,2*(1-u));c.scale(1,u)
   lid='M-18 4 Q-17 -12 0 -14 Q16 -13 20 1 Q13 13 -2 13 Q-14 13 -18 4Z'
   path(lid,'fffae0')
   c.save();c.clipPath(shape(lid),doAntiAlias=True)
   xx=-1.1+gaze*d
   ov(xx,1,12.86,14,'38152a');ov(xx,-1,11.16,13,'121129')
   ov(xx+4*d,-4.5,3.26,3.44,'fffde5');ov(xx-5*d,5,.97,1.22,'ffefbb');pop()
   path('M-19 5 Q-19 -15 -1 -16 Q14 -16 21 -3 L24 -5 Q24 -1 20 2 Q14 -13 -1 -12 Q-15 -11 -19 5',ink)
   pop()
  else:
   push();c.scale(1,-1 if emotion>.46 else 1)
   path('M-18 0 Q-5 9 19 -3 Q20 1 12 3 Q-9 12 -18 0',ink);pop()
  pop()
  if cry>.33:
   p=E(.37,1.,cry)
   stroke(d*55,20,d*59,29,d*58,33+15*p,d*53,30+27*p,'e7ffe7',p,3.25)
   tear61(d*53,30+27*p,.44,p)
 path('M-1 24 Q6 29 3 32 L-4 32 L1 30Z','c13b21')
 push(0,55-5*emotion)
 w=9+12*emotion+7*cry
 q=s.Path().moveTo(-w,0).quadTo(-1,11*emotion-19*cry-1,w,0).cubicTo(w-4,6+32*cry+15*emotion,-w+3,6+32*cry+15*emotion,-w,0)
 c.drawPath(q,paint('8c1223' if cry+emotion>.19 else 'd33120'))
 c.save();c.clipPath(q,doAntiAlias=True)
 ov(0,10+14*cry,17,5+4*cry,'ff6653');pop();pop();pop()
 inked('M-141 55 Q-25 145 134 170 L122 256 Q-42 230 -138 121Z','ffdf99',crease,1.86)
 path('M-137 75 Q-69 129 19 148 Q-63 138 -135 93Z','f49f52')
 inked('M139 57 Q40 131 -135 204 Q-139 293 -66 319 Q146 385 146 148Z',cloth,ink,2.38)
 path('M-132 222 Q61 148 141 75 L142 101 Q31 178 -109 232 Q-76 235 -60 225 Q-87 262 -116 247 Q-114 295 -53 321 Q-122 311 -132 222Z',crease)
 path('M-132 205 Q55 130 139 59 L142 78 Q48 148 -133 221Z','ffe49a')
 path('M-132 203 Q46 136 139 58 M-129 224 Q68 148 143 78',crease,1,1.76)
 for i in range(16):
  xx=-124+17*i;yy=209-i*7-((i/15)**2)*22
  ov(xx,yy,2.2,1.77,crease)
 for j in range(12):
  xx=(j%4)*56-83+(j//4)%2*18;yy=183+(j//4)*45+5*cos(j)
  if yy<199-xx*.45:continue
  if boy:crest(xx,yy,.37,j*51,bright,crease)
  else:petal61(xx,yy,.69,j*31,'ff9332','fff0c6')
 path('M127 129 Q139 263 76 297 Q102 262 109 230 L91 252 Q128 171 127 129Z',crease)
 pop()
def windowChild(*a,**kw):return baby(*a,**kw)
def bigSister(t,x,y,k,joy,lower,gaze=0,say=0,tilt=0):
 t=t12(t)
 push(x,y+2.1*cos(t*2.37),k)
 for d in [-1,1]:
  push();c.scale(d,1)
  inked('M42 213 L74 356 L31 369 L9 299 L0 263 L0 209Z','192b43')
  inked('M27 347 L68 338 Q108 353 105 374 Q66 382 22 373Z','11162a')
  path('M27 364 Q69 371 103 366 L103 373 Q61 380 22 373Z','efbf70')
  pop()
 inked('M-119 218 Q-93 91 -60 79 L-10 61 L57 76 Q112 98 115 221 L126 269 L-130 269Z','c43b21')
 path('M-74 105 Q-56 171 -77 199 L-65 168 L-74 260 L-110 256Z M96 148 L83 187 Q109 252 45 248 L121 265Z','922331')
 rect(-26,44,54,56,'ed8a4b')
 path('M-61 88 L14 120 L55 80 L68 95 L16 137 L-54 110Z','f8b344')
 path('M-57 90 Q-17 112 14 124 L58 86 M-49 110 Q-21 122 15 139 Q8 178 12 269 M-127 255 Q-9 269 122 254',cream,1,1.78)
 for d in [-1,1]:
  for n in range(4):petal61(d*(32+18*(n%2)),148+n*28,.44,23*n,'ff9c34')
 for j in range(3):frog4(14,153+35*j,.86,True)
 push(0,0,1,-4.5*joy+7.2*E(.32,.9,lower)+.9*sin(t*2)+tilt)
 for d in [-1,1]:
  push();c.scale(d,1)
  push(92,21,1,9*sin(3*t+d))
  path('M-17 -26 Q22 -33 33 6 Q40 29 27 42 Q18 49 27 72 Q-16 52 -7 30 Q-3 21 -23 17Z',hue)
  path('M2 -12 Q24 -1 23 18 L17 11 L17 32 Q10 11 2 8Z','294863')
  petal61(7,-12,.92,-32,red,gold);pop()
  ov(87,18,14,18,'f89b51');pop()
 inked('M-87 -38 Q-46 -122 41 -86 Q103 -65 87 14 Q80 79 7 92 Q-44 93 -79 44 Q-91 13 -87 -38Z',flesh,'702021',1.91)
 for d in (-1,1):
  rouge(58*d,34,31,21,-d*16,.81)
  yan61(d,False,.31,1-max(flash(t%3.31,1.9,.102),flash(t,34.56,.131)),gaze,-3*joy+5*max(0,lower),joy,.52*lower,0)
 path('M-4 23 Q5 29 4 30 L-3 31 L0 29Z','ba4528')
 inked('M-86 18 Q-113 -31 -83 -81 Q-51 -128 12 -117 Q102 -110 98 -34 L82 18 L71 -26 Q47 -40 35 -64 Q14 -33 -18 -33 L-8 -44 Q-38 -24 -75 -27Z',hue,bk,2.15)
 path('M-85 -54 Q-59 -103 -5 -102 L-26 -93 Q9 -101 21 -90 Q-32 -83 -53 -61 L-54 -71Z M35 -87 Q62 -94 88 -51 Q55 -79 51 -70Z','2a4b6d')
 u=11+joy*13
 v=s.Path().moveTo(-u,54-joy*7).quadTo(1,51+joy*8-6*lower,u,54-joy*7).quadTo(0,58+22*joy-4*lower+13*say,-u,54-joy*7)
 c.drawPath(v,paint('bc2624'))
 if joy>.4:ln(-4,59+joy,4,59+joy,'ff976d',.86,1.56)
 pop();pop()
