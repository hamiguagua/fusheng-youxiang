# 手和袖口共用同一腕部坐标，近景袖片一直延伸至画面外。
def flowerCuff(t,x,y,k,theta,who,extend=False):
 if extend:
  push(x,y,k,theta)
  color=clothMain[who] if who<3 else 'b63922'
  shadow=clothDeep[who] if who<3 else '70252a'
  inked('M-41 8 L-52 48 Q-63 134 -78 685 L82 685 Q76 165 44 12Z',color,ink,1.8)
  path('M-47 44 Q-15 61 41 45 Q-3 69 -35 56 L-43 138 L-48 111 L-56 170 L-52 51Z M42 42 Q25 97 40 151 Q10 105 42 42Z',shadow)
  if who!=1:
   for i in range(8):
    petal61(21*(-1)**i,75+i*46,.69,i*31,'79caa0' if who==0 else 'ec663c','ffe685')
  pop()
 if who<3:piping(x,y,k,theta,who)
 else:originalCuff(x,y,k,theta,who,0)
def dawn5(t,q):
 quietMoon(t)
 if q<.0001:return
 # 天色从蓝向杏黄过渡。保留原画中的圆窗、瓦檐与窗格。
 c.save()
 c.clipPath(s.Path().addCircle(301,271,233),doAntiAlias=True)
 rect(0,0,541,520,grad(0,28,0,505,('609dc4',.77),('a6dfe2',.76),('f8c37a',.39),('ffe6ab',.01)),q)
 glow(401,200,218,'ffe39b',q*.74)
 for j in range(5):
  x=573-708*q+47*j;y=226+17*sin(j*5)+10*sin(t+j)+j*12
  push(x,y,.55+.064*j,-8)
  a=8*sin(8*t+j)
  stroke(-19,a,-14,a-6,-6,-6,0,2,'293c59',.96*q,2.51)
  stroke(0,2,5,-6,13,a-5,18,a,'293c59',.96*q,2.51);pop()
 pop()
 glow(359,225,349,'ffe6ac',.38*q)
# 父亲的青布袍在正、侧、背三个角度都使用同样的颜色与袖缘。
clothMain.append('175562');clothDeep.append('0c3346');clothLit.append('34757b');clothLine.append('91b9a3')
clothMain.append('c53922');clothDeep.append('94212a');clothLit.append('f47b3b');clothLine.append('f18d47')
ribbonMixD=ribbon4
def ribbon4(a,b,c0,r1,r2,colors,edge,wd=1):
 if edge in ('162230','162131') or colors[0]=='102436':
  flatArm(a,b,c0,r1,r2,3,False)
 elif colors[0]=='502026':flatArm(a,b,c0,r1,r2,4,True)
 else:ribbonMixD(a,b,c0,r1,r2,colors,edge,wd)
def sideFace4(t,x,y,k,tilt,adult=False,blink=1,blow=0,grin=0,look=0):
    push(x,y,k,tilt)
    hair=hue
    if adult:
        profile='M-72 -11 Q-55 -90 39 -79 Q76 -65 72 -7 L84 13 L74 16 L75 28 L71 31 Q76 39 71 45 Q69 72 53 75 L30 76 L-7 95 L-58 64Z'
        lock='M-56 66 Q-95 36 -95 2 L-103 9 Q-95 -14 -100 -52 L-111 -49 Q-90 -83 -44 -96 L-66 -104 Q-2 -132 45 -109 L84 -110 L73 -99 Q91 -87 95 -63 L85 -67 Q93 -51 87 -39 Q69 -45 61 -66 Q61 -48 49 -42 L40 -59 Q36 -38 6 -31 L-6 5 L-12 7 L-17 4 L-34 38Z'
    else:
        profile='M-71 -22 Q-41 -91 39 -78 Q80 -66 81 -6 L89 12 L83 16 Q96 35 79 55 Q68 79 39 85 Q-35 91 -66 47Z'
        lock='M-54 67 Q-94 58 -103 25 L-91 27 L-108 -4 L-98 -2 Q-106 -35 -90 -66 L-103 -67 Q-79 -97 -43 -100 L-59 -111 Q-34 -119 -9 -114 Q-19 -131 -31 -134 Q-6 -139 8 -117 Q55 -119 72 -88 L89 -87 L84 -78 Q100 -66 95 -47 L78 -55 L84 -35 Q64 -40 53 -58 Q58 -41 36 -26 L39 -43 L8 -28 L-2 6 L-9 -4 L-29 49Z'
    strokeFill(profile,grad(-59,-68,48,85,'ab573f','fab575','ffc286','d97845'),'652a23',1.5)
    glow(42,12,71,'ffe2a1',.38);glow(44,33,36,'df543c',.31 if adult else .71)
    if not adult:path('M82 20 Q92 44 65 66','fff0bf',.8,1.53)
    else:path('M74 29 Q79 64 47 74 M73 -5 L83 12 L75 15','ffe5a8',.91,1.62)
    strokeFill(lock,hair,ink,2.18)
    c.save();c.clipPath(shape(lock),doAntiAlias=True)
    path('M-99 -39 Q-50 -111 37 -92 L21 -88 Q57 -87 75 -58 Q38 -81 1 -69 L13 -78 Q-31 -73 -57 -52 L-48 -64 Q-75 -58 -93 -30Z','294565')
    path('M-83 -65 Q-29 -120 38 -100 M-96 -11 Q-94 16 -75 28 M-37 -89 L-48 -80 L-29 -85','6592a1',.87,1.92)
    if not adult:path('M-24 -123 Q-4 -123 2 -111 Q-28 -109 -39 -103 Q-16 -117 -24 -123Z','345479')
    pop()
    ov(-15,14,16.14,21,'ac5436');ov(-14,13,15.7,20,grad(-26,-1,1,17,'ffcb8c','ef985c','db7644'))
    path('M-21 19 Q-28 3 -18 3 Q-9 2 -8 16 Q-17 8 -15 22','994425',.79,1.71)
    push(51,6,.9 if adult else 1.13)
    c.scale(.78,1)
    jointEye(.94,0,0,blink,3.5,look,grin*.64,1)
    pop()
    if adult:
        path('M-11 -6 L45 2 M68 2 L83 1','2a1b23',1,2.4)
        ov(58,7,16,24,'ffe6bb',.13);ov(58,7,16,24,ink,1,2.77)
        path('M51 -3 L57 -12 M54 -2 L61 -11','fff5c7',.78,1.56)
    else:
        for j in range(3):ln(33+6*j,31,31+6*j,37,'d96739',.7,1.1)
    u=blow
    xx=76 if adult else 84;yy=32 if adult else 43
    push(xx,yy,1)
    if u>.02:
        ov(-16,2,u*16,u*14,'ffb76f',.32)
        ov(1.7*u,0,2+3*u,1.3+3.7*u,'a0492e')
        ov(3*u,0,.56+1.89*u,1.23+1.56*u,'632322')
    stroke(-2+u*3,0,-8,2,-11+5*u,1+5*grin,-20+15*u,-8*grin,'732627',1,2.11)
    pop();pop()
def behindFather(t,z):
    u=E(.02,5.75,z)
    board(t,1,.18)
    x=356-83*u+6.67*sin(11*u*pi);y=819-266*u
    ang=pi*11*u
    # 背向院子的步态，每一步先抬脚跟，越过门槛时抬脚。
    glow(283,467,135,'ffa841',.19+.34*u)
    ov(x,y,89-41*u,13,'130f1b',.66)
    push(x,y,.918-.566*u)
    for d in (-1,1):
        j=sin(ang)*d;lift=max(j,0)
        v=5*sin(ang*2)
        push(46*d,-169+v,1,-1*d+3*j)
        strokeFill('M-42 -94 L39 -104 L32 142 L-28 142Z',grad(-36,0,40,0,'141726','273642','171d2e','0d1520'),'181320',1.48)
        path('M-25 97 L15 83 L-16 91 M-29 105 L19 112','89b99b',.28,1.18)
        push(0,-lift*24)
        rect(-33,111,69,25,'142330',1,4)
        ov(2,151,34,26,grad(4,130,12,176,'432c2b','211721','2f1e22'))
        ov(2,166-6*lift,34,9+9*lift,'af7c54');ov(2,168-6*lift,34,6+10*lift,'422d24');pop();pop()
    push(0,-535+abs(cos(ang))*10)
    for d in (-1,1):
        push();c.scale(d,1)
        a=sin(ang)*d
        elbow=(126,197-12*a)
        wr=(127+12*a,289-25*a)
        ribbon4((81,105),(112,142),elbow,36,34,kidCloth(0),'162230')
        ribbon4(elbow,(125+12*a,229),wr,33,28,kidCloth(0),'162131')
        fullHand(t,*wr,.696,173,1,2,.63,.01,0,0)
        pop()
    path('M-110 111 Q-102 78 -37 68 L36 68 Q94 78 107 107 L99 222 L111 353 Q3 372 -108 350 L-96 175Z','175562')
    path('M-108 349 Q13 370 111 351 M-93 142 L-88 231 L-104 319 M85 117 Q78 208 94 245 M-58 74 L45 86 M-3 122 L1 335','e6ad71',.37,1.26)
    path('M-89 195 Q-83 154 -29 180 L-70 189 L-37 239 L-91 224 M32 140 Q77 119 96 154 L79 191Z','091729',.25)
    rect(-31,37,61,53,'c17348')
    path('M-43 61 Q0 57 47 63 L57 87 L-52 88Z','173640')
    path('M-41 64 Q6 60 42 65 M-49 85 L53 87','deb574',.79,1.16)
    for d in (-1,1):ov(d*81,10,13,18,'ce7746')
    path('M-79 7 Q-99 -37 -81 -69 L-98 -66 Q-74 -103 -39 -106 L-54 -116 Q-8 -126 20 -113 L62 -115 L56 -104 Q109 -81 83 20 L56 51 L42 42 L28 61 L17 55 L0 63 L-9 58 L-29 61 L-44 45 L-53 52Z',hue)
    path('M-83 -67 Q-26 -137 53 -103 M-76 21 L-91 -32 M50 -105 Q98 -92 85 -6','537894',.92,1.94)
    pop();pop()
