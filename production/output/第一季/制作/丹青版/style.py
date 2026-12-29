# 丹青色谱与手势。沿用修订过的笔尖、指骨及接触坐标，重新分色。
# 2026.12  五集共用。基础动作在每秒24格导出，人物表情按双格并保留短促的眨眼。
def t12(t):return floor(t*12+.0001)/12
def crest(x,y,k,theta=0,color='fac342',shade='9a421f'):
 push(x,y,k,theta)
 path('M-3 21 Q3 14 -2 4 Q-11 -6 -23 -4 Q-28 -8 -22 -13 Q-23 -21 -16 -19 Q-11 -24 -5 -21 L-2 -23 L1 -10 L3 -22 Q12 -21 15 -17 Q24 -17 24 -7 Q10 -9 2 6 Q4 16 -1 22Z',color)
 path('M0 4 Q-4 -9 -17 -14 M0 3 L-6 -18 M2 3 Q8 -10 15 -15',shade,.73,.84);pop()
def scrollD(x,y,k,col0='ffdf8c',a=1,flip=False):
 push(x,y,k)
 if flip:c.scale(-1,1)
 path('M-104 8 Q-95 1 -74 2 Q-61 -17 -42 -6 Q-26 -37 6 -21 Q11 -17 14 -12 Q39 -21 41 -6 C67 -11 75 -4 110 -16 C89 2 47 -5 36 5 Q9 22 -10 15 Q-24 23 -47 6 Q-61 9 -73 6 Q-84 3 -104 8Z',col0,a)
 path('M-70 3 Q-58 -13 -38 2 C-13 19 3 -4 -8 -7 Q-24 -11 -22 2 Q-23 -7 -11 -3 Q-9 1 -15 2 M-33 -8 Q-15 -25 0 -10 Q16 8 1 9 Q-12 8 -3 2 M4 -11 Q21 -12 26 -4 L47 -5','aa4826',.69*a,1.34)
 pop()
def plumD(x,y,k,tilt=0,b=0):
 push(x,y,k,tilt)
 for q,r,p,xx in [(-53,1.6,'df3324',6),(-12,1.13,'f45937',33),(29,.96,'ffdfaa',-30),(48,.87,'df3028',-40)]:
  petal61(q,xx,r,tilt+7,p,'fbb440')
 pop()
origGrad=grad
def grad(x,y,X,Y,*colors):
 # 暖色肌肤用赛璐珞平涂，木纹与衣料从明暗转为两三个色阶。
 if not colors or not all(isinstance(i,str) for i in colors):return rainbow(x,y,X,Y,*colors)
 q=colors[0]
 tones={'ffd488':'ffd083','ffca8c':'ffc784','ffc27b':'ffc97d','f6ae6f':'f5ac64','ffc98c':'ffc573','ee9a5a':'ef8d47','fff0b5':'ffe7a0','f3ba78':'fac370','814925':'fda11e','132035':'098481','f9b470':'da7951','ffdb91':'f0a25b','f4bb73':'f7ae65','ffe09a':'ffbf78','d87d50':'ffc983','e58a50':'ffca84','ffe0a1':'ffd187','d27648':'ffca81','ac533a':'f8af70','0e1425':'162741','121e2d':'193857','ab573f':'ffce8a','50332c':'101327','452522':'501e18','141c2e':'152b47','211222':'34172a','43212c':'631c33','321b26':'932531','482127':'ba3524','61262a':'ba3923','502026':'c44124','341c26':'8f2435','16172b':'102443','101728':'151f3a','121826':'172845','151924':'18253f','0c1723':'17233e','14202e':'1f3451'}
 if q in tones:return tones[q]
 if len(colors)>2 and x!=X and abs(Y-y)<abs(X-x)*.91:
  n=len(colors)
  sw=[mix(colors[0],colors[1],.52),colors[n//2],colors[-2],mix(colors[-2],colors[-1],.54)]
  return s.GradientShader.MakeLinear([(x,y),(X,Y)],[col(sw[j]) for j in [0,0,1,1,2,2,3,3]],[0,.073,.085,.22,.232,.868,.879,1])
 return rainbow(x,y,X,Y,*colors)
def kidCloth(boy):
 return ('814925','db5b1c','ffad22','fcab23','c84b1c') if boy else ('132035','065267','0c9087','0d8785','0b405a')
def ribbon4(a,b,c0,r1,r2,colors,edge,wd=1):
 if colors==kidCloth(False) or colors==kidCloth(True):
  flatArm(a,b,c0,r1,r2,int(colors==kidCloth(True)),abs(c0[1]-a[1])>73)
 elif colors[0] in ['341c26','321b26']:flatArm(a,b,c0,r1,r2,2,True)
 else:originalRibbon(a,b,c0,r1,r2,colors,edge,wd)
def cuff4(x,y,k,angle,boy=0,extent=0):
 if extent>0:
  push(x,y,k,angle)
  if boy<2:
   q=clothMain[int(boy)];v=clothDeep[int(boy)]
  elif boy==2:q='165461';v='0b3445'
  else:q='c63c22';v='892027'
  h=extent
  ps=s.Path().moveTo(-41,10).quadTo(-58,68,-69,h).lineTo(63,h).quadTo(61,83,43,10).close()
  c.drawPath(ps,paint(q));c.drawPath(ps,paint(ink,1,1.92))
  c.save();c.clipPath(ps,doAntiAlias=True)
  path('M-60 0 Q-10 68 30 36 Q-10 63 -38 52 L-51 538 L-86 538Z M-48 95 Q-30 76 -9 72 Q-35 75 -48 64Z',v)
  if boy!=1:
   for j in range(7):
    petal61(22*(-1)**j,70+j*45,.67,j*43,'75ceaa' if boy==0 else 'f88b43')
  pop();pop()
 if boy<2:piping(x,y,k,angle,int(boy))
 else:originalCuff(x,y,k,angle,boy,0)
def torso(t,boy,wind=0):coat61(t12(t),boy,wind)
def cherub(t,boy,dx=0,dy=0,joy=0,hurt=0,shut=0,op=0,tear=0,flow=0,angle=0,nod=0,wind=0,bl=1):
 face61(t12(t),boy,sat(.5+dx*.058)*2-1,dx,dy,joy,hurt,bl*(1-shut),op,tear,flow,wind,angle,nod)
def jointEye(k,x,y,blink,dx,dy,joy,side):
 push(x,y,k)
 push(-36*side,-4,.98)
 yan61(side,False,0,blink,dx,dy,joy,0,0)
 pop();pop()
def jar5(t,x,y,k,water=.07,rot=0,light=.5,shake=0,glint=0,label5=1):
 push(x,y,k,rot);liquid(t,0,0,1,water*1.066,shake)
 if glint>.23:star(-24,-94,1.45,min(1,glint))
 pop()
def ball(t,x,y,r,theta,z=0):
 ov(x,y,r*(.89+.21*z/100),r*.125,'162035',.46/(1+z/71))
 luckyBall(x,y-r-z,r/77,theta)
def red5(t,x,y,r,theta=0):luckyBall(x,y,r/77,theta)
def backHair(t,angle):
 push(0,0,1,angle)
 glow(8,-47,144,'639bc6',.27)
 for d in [-1,1]:ov(89*d,21,14,19,'f3a45e')
 inked('M-95 41 Q-113 -26 -85 -74 L-90 -90 L-72 -83 Q-50 -107 -20 -111 Q-33 -123 -39 -121 Q-11 -132 4 -116 Q18 -139 45 -132 Q29 -125 26 -111 Q95 -111 108 -40 L100 -43 Q108 28 88 53 L83 32 Q74 64 45 73 L51 64 Q0 86 -41 72 L-34 79 Q-83 69 -91 34 L-95 41Z',hue,bk,2.01)
 path('M-97 -33 Q-89 -92 -21 -95 Q-53 -84 -56 -77 Q-11 -94 22 -91 Q-14 -78 -48 -60 L-38 -72 Q-77 -52 -97 -33 M50 -85 Q88 -71 95 -21 L81 -43 L85 -28 Q72 -66 50 -85','264566')
 path('M-97 -42 Q-85 -92 -28 -105 M12 -115 Q24 -131 40 -131','79aecd',.97,2.83)
 path('M-96 6 L-97 -13 M50 -106 Q91 -95 100 -40 M-96 18 L-94 35 M103 -21 Q109 -5 96 15','6a9dba',.85,2.12);pop()
