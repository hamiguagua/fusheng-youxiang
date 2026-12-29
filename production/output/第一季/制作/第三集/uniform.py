# 《接班人》车轮、梦里的车站、衣服和一件没长大的玩具。
def wheelBadge(x,y,k=1,angle=0):
    push(x,y,k,angle)
    for d in (-1,1):
        push();c.scale(d,1)
        for n in range(3):
            push(0,n*4.64,1-.16*n)
            path('M7 -7 Q24 -5 40 -14 Q37 -7 26 -6 L6 -3Z',grad(13,-11,19,-2,'fff0a7','d99334','8a4525'))
            pop()
        pop()
    for r0 in (14,11,4):ov(0,0,r0,r0,'efc875',1,1.37)
    for j in range(8):ln(4*cos(pi*j/4),4*sin(pi*j/4),11*cos(pi*j/4),11*sin(pi*j/4),'f2c777',1,1.2)
    path('M-14 1 Q-14 -14 2 -14 M-35 -10 L-24 -8 M17 -7 L32 -10','ffedab',.95,1.12)
    pop()
def navyCoat(t,x,y,k,ang=0):
    push(x,y,k,ang)
    back='M-57 -8 Q-28 -22 54 -12 L119 11 Q138 45 109 111 L117 262 Q-6 276 -114 262 L-111 125 Q-141 58 -120 12Z'
    edgeShade(back,2,10,.42)
    strokeFill(back,grad(-114,114,122,167,'122333','334e61','234054','122839','304151'),'091a28',1.53)
    c.save();c.clipPath(shape(back),doAntiAlias=True)
    # Twill, darts and a double turned hem.
    for j in range(58):
        ln(-150,j*6-34,150,j*6-78,'bdd1ae',.07,.78)
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M101 24 L84 129 Q94 201 66 213 Q77 197 66 175 Q77 194 70 129 L75 48Z','0f2233',.44)
        path('M114 38 Q70 77 113 182 L141 159 L126 46 M113 188 L77 238 L120 211Z','0b1525',.38)
        path('M98 36 Q86 45 91 69 M90 194 L97 184 M28 182 L44 237','96b0a2',.44,.97)
        path('M100 70 Q107 86 104 124 M91 82 L100 103 M27 42 L11 239','91a8b2',.37,1.1)
        pop()
    path('M-110 251 Q-6 260 118 250 M-111 254 Q8 262 121 253','adb89d',.64,.98)
    path('M-109 258 Q-2 271 119 258','091f2e',.69,1.8)
    pop()
    path('M-52 -4 Q-55 -19 -32 -23 Q3 -34 42 -22 Q52 -21 57 0 L18 70 L-18 54Z','0b1220')
    path('M-41 -11 Q-9 -30 45 -11 L34 4 Q7 12 -27 4Z',grad(0,-21,0,6,'753722','dba95c','8b522e'))
    rect(-17,-13,34,12,'f8ca75',.9,1.5);wheelBadge(0,-7,.36)
    path('M-52 -7 L3 36 L50 -9 L9 97Z','b79c6d',.93)
    path('M-10 41 L9 36 L13 260 L-9 261Z',grad(-11,112,12,112,'122434','27404d','0e2639'))
    for j in range(5):polishButton(2,62+41*j,7.51,0,-9*j)
    for d in [-1,1]:
        push();c.scale(d,1)
        sh='M3 29 L44 -19 Q59 -9 67 13 L51 12 L70 26 L9 93 L4 72 L34 16 L28 36 L18 48Z'
        strokeFill(sh,grad(7,0,69,64,'8d9c8d','436071','20344a','1b293d'),'0c2135',1.39)
        path('M3 28 L44 -17 Q55 -7 65 11 L50 11 L67 26 L11 87','ddb76c',.9,1.35)
        path('M12 71 L46 13 L35 24 M24 59 L61 22','bdd2ca',.54,.91)
        push(91,11,1,16)
        rect(-26,-7,55,15,'0f1929',1,2);rect(-25,-6,53,11,'415567',1,1)
        ln(-25,-6,28,-6,'efc879',.93,1.4);ln(-25,3,28,3,'d2a659',.89,.97)
        polishButton(-18,-1,3.54)
        for a in [8,13,18]:ln(a,-4,a,2,'e1b765',1,1.3)
        pop()
        pop()
    path('M34 100 L93 99 L91 151 L64 162 L35 151Z','122638',.93)
    path('M36 104 L90 101 L88 148 L65 157 L37 149Z','2d4957')
    path('M36 102 L89 101 L87 148 L65 157 L37 149Z','bbb999',.52,.87)
    path('M31 96 L94 94 L93 108 L66 116 L32 111Z',grad(29,97,96,117,'42576a','1c354b'))
    ln(31,96,94,94,'f1c47a',.83,1.31);polishButton(65,107,4.1,1)
    wheelBadge(62,76,.76,-1)
    # 旧口袋上的一排浅色补线。
    for j in range(7):
        x0=-96+3.86*j;y0=194+3*sin(j*.5)
        ln(x0,y0,x0+3,y0+4,'d8b36e',.82,.98)
    star(46,75,3.62,.6*flash(t%4.46,2.48,.28))
    pop()
def clothRibbon(t,d,drop,unroll,breeze,rest=0):
    # 自肩头到袖口用同一根弧长骨架。触地后多余布料才沿地面滑行。
    push();c.scale(d,1)
    sl=drop
    tail=unroll
    reach=167+119*sl+39*tail
    sway=breeze*sin(2.43*t+d)
    coords=[]
    for i in range(44):
        u=i/43
        lift=sin(pi*u)
        x=105+66*sin(u*1.76)+16*lift+14*sway*u**1.9+12*sl*lift
        y=36+u*reach+7*lift+9*sway*u
        w=33-4*u+1.16*sin(u*16+.7*t)
        x+=tail*15*sin(pi*2*u+.11*t)
        coords.append((x,y,w))
    if rest>0:
        # 从触地点开始向下、再沿地面弯折。端点切线与袖口朝向连续。
        x1,y1,w1=coords[-1]
        for j in range(1,19):
            h=j/18
            u=rest*h
            coords.append((x1-84*u*u,y1+78*u-38*u*u,29+3.5*u))
    def edge(vs):
        pts=[]
        for n,(x,y,w) in enumerate(coords):
            a,b,_=coords[max(0,n-1)];X,Y,_=coords[min(len(coords)-1,n+1)]
            th=atan2(Y-b,X-a)
            pts.append((x+vs*w*sin(th),y-vs*w*cos(th)))
        return pts
    left=edge(-1);right=edge(1)
    poly([(x+5*d,y+7) for x,y in left+right[::-1]],'140e16',.39)
    poly(left+right[::-1],grad(123,42,204,38,'11192c','324a5e','435d68','233649','142237'))
    def line(pts,q,opacity,linew):
        p=s.Path().moveTo(*pts[0])
        for h in pts[1:]:p.lineTo(*h)
        c.drawPath(p,paint(q,opacity,linew))
    line(left,'111827',1,1.74);line(right,'111621',1,1.96)
    line(edge(.8),'e4b96e',.67,1.23);line(edge(-.68),'040b1b',.28,2.13)
    for j in range(4,len(coords)-3,7):
        x,y,w=coords[j]
        push(x,y,1,12*sin(j))
        path('M-22 1 Q-4 1 24 -7 Q11 2 -22 5Z','0b192b',.54)
        path('M-8 5 Q11 0 22 -4','7f9f9c',.59,.88);pop()
    x,y,w=coords[-1];a,b,_=coords[-3]
    v=degrees(atan2(y-b,x-a))-90
    push(x,y,w/30,v)
    path('M-32 -40 L33 -40 L32 5 Q6 11 -32 5Z',grad(-34,0,31,0,'152337','355263','12253b'))
    path('M-31 -35 L32 -35 M-32 -29 L32 -29 M-31 -10 L32 -10 M-31 1 L32 1','e8bf6c',.9,1.8)
    polishButton(16,-18,5.8,1,27)
    ov(0,5,32,4.52,'121421')
    path('M-32 4 Q2 10 31 4','e5ad64',.86,1.23)
    pop();pop()
def coat(t,x,y,k,tilt=0,drop=0,unroll=0,breeze=1,rest=0):
    push(x,y,k,tilt)
    for d in [-1,1]:
        clothRibbon(t,d,drop,unroll,breeze,rest)
    navyCoat(t,0,0,1)
    pop()
def toyTrain(t,x,y,k,go=0,a=0):
    push(x,y,k,a)
    ov(-27,39,98,6.6,'201217',.59)
    for j in [0,1]:
        X=-57*j-41
        rect(X-24,-1,53,29,grad(0,-2,0,29,'db8b3d','87421e','57231e'),1,3)
        rect(X-25,-7,55,9,'301b1c',1,1)
        for m1 in range(3):rect(X-19+m1*14,3,11,12,'301824',.93,1.8)
    rect(-12,-12,69,38,grad(1,-6,0,23,'eea757','8f3d1f','63271e'),1,6)
    rect(-16,-35,36,53,grad(-15,-31,18,-26,'ad501d','ffbd62','bc612a'),1,4)
    rect(-18,-40,41,8,'35161c',1,2);rect(-10,-27,22,17,'382431',1,2)
    path('M34 -7 L29 -26 L49 -26 L44 -7Z','40232a');rect(27,-30,24,6,'7d4025',1,2)
    rect(-18,16,81,12,'892821',1,3);polishButton(56,2,6.7)
    for j,x1 in enumerate([-111,-84,-53,-29,-1,36]):
        push(x1,30,1,(go*410)%360)
        ov(0,0,11.89,11.89,'311624');ov(0,0,9.25,9.25,'9d4829');ov(0,0,6.7,6.7,'e39749')
        ln(-5,0,5,0,'74311e',1,2);polishButton(.1,.2,2.48,1);pop()
    glow(56,0,22,'ffae3c',.47);pop()

def trainPage(t,x,y,k,rot):
    push(x,y,k,rot)
    edgeShade('M-178 -151 L175 -158 L178 146 L-169 151Z',7,8,.54)
    path('M-178 -151 L175 -158 L178 146 L-169 151Z',grad(-127,-154,120,126,'ae7846','ffdf93','f5c680','b37c47'))
    rect(-160,-140,322,273,'ffeec1',.46,2)
    for j in range(14):ln(-161,-138+20.44*j,159,-138+20.44*j,'aa5732',.28,1.11)
    for j in range(3):
        crayon(-135,57+j*3,136,57+j*3,'4a352d')
        crayon(-136,74+j*2,136,74+j*2,'58392c')
    for j in range(12):crayon(-128+j*22,54,-123+j*22,80,'713627')
    for j in range(4):
        x0=-129+43*j
        for m0 in range(12):crayon(x0+m0*2.65,10,x0+m0*2.65,44,'275777',2.6)
        for z in [0,1]:
            ov(x0+7+19*z,46,9,9,'342419',.83,2.7)
            ov(x0+7+19*z,46,6,6,'472721',.82,1.42)
        crayon(x0-2,8,x0+35,7,'2e3434',4)
    for j in range(21):
        crayon(42+4.1*j,-9,42+4.1*j,37,'ba4827',3.5)
        crayon(37+2.29*j,-47,37+2.29*j,-7,'b34b24',2.5)
    for j in range(2):ov(61+43*j,43,14,14,'402b20',.89,3.8)
    for j in range(7):crayon(104+1.81*j,-32,105+1.8*j,-11,'2d2c32',3)
    crayon(98,-36,117,-36,'412827',5)
    for j in range(3):ov(108-j*12,-53-18*j,8+j*3,7+j*2,'523830',.88,1.86)
    for k0 in range(5):crayon(38,-53+k0,87,-54+k0,'333130')
    label('长大想开火车',-52,-80,22,'46291c',1,1.36,'STKAITI',False)
    label('梁承礼  七岁',60,116,18,'623924',1,1.47,'STKAITI',False)
    path('M-158 -36 L-8 -7 L166 0 M-84 137 L-21 54 L-15 -150','9d7458',.31,1.16)
    path('M-158 -34 L-8 -5 L166 2 M-82 137 L-19 54 L-13 -150','fff5cb',.68,1.13)
    path('M136 148 L176 115 L174 147Z','a16b43',.49)
    pop()
def trunk(t,z,page=False):
    topTable(t)
    push(270,482,1,-5.8)
    rect(-226,-233,473,494,'170a15',.58,17)
    rect(-232,-240,464,475,grad(-223,-103,207,112,'37181a','c17840','72301d','442226'),1,15)
    rect(-212,-217,424,422,'20131b',1,8)
    rect(-207,-210,410,405,grad(0,-209,0,198,'210f18','613328','401920'))
    c.save();c.clipRect(s.Rect.MakeLTRB(-206,-212,204,197))
    coat(t,8,-114,.99,5,0,0,.01)
    trainPage(t,2,6,.95,-4)
    if page:
        # 一点月光过纸，停在父亲幼时写下的署名上。
        glow(56,99,114,'ffeab8',.35+.07*sin(1.64*t))
    pop()
    for j in (-1,1):
        rect(135*j-19,-251,38,66,'8f572a',1,6)
        for a in [-241,-200]:polishButton(135*j,a,5.5)
    rect(-41,206,82,44,'bd8845',1,5);rect(-23,214,46,27,'632a19',1,6)
    op=E(.81,3.05,z)
    push(0,-239)
    c.scale(1,cos(op*pi*.72))
    rect(-231,0,462,469,grad(-215,0,220,415,'4c241a','a45326','69331f','351818'),1,8)
    rect(-214,14,428,439,'dcaa5f',.48,8)
    rect(-211,18,421,432,'753621',1,8)
    for i in range(12):ln(-202,23+i*38,206,25+i*38,'371623',.61,1.01)
    for j in (-1,1):
        rect(135*j-19,0,39,469,'412123')
        for a in [24,126,334,421]:polishButton(135*j,a,6.31)
    for n in range(2):ov(0,239,67+5*n,67+5*n,'efc466',.6,1.61)
    wheelBadge(0,238,1.45)
    rect(-27,433,54,61,'dda354',1,5);polishButton(0,474,11)
    pop();pop();vignette(.57)
def shoulderHold(t,d,layer,bend):
    # 正面展示。手指搭在肩线上，指腹包裹住布边，拇指留在背面。
    push();c.scale(d,1)
    if not layer:
        push(102,5,1,-2)
        strokeFill('M-35 20 Q-39 -11 -24 -13 Q-17 -23 -5 -18 Q3 -24 13 -15 Q27 -15 29 4 L38 33 L13 61 L-23 40Z',grad(-23,-18,14,26,'ffd38a','eba568','b35d38'),'7f2c20',1.18)
        pop()
    else:
        push(80,39,.817,-78)
        for j in (3,2,1,0):
            push(.33+.71*sin(2.4*t+j),0)
            curveFinger(t,j,.92+.038*sin(t*1.61+j)+.02*bend)
            pop()
        pop()
    pop()
def layHands(t,d,layer,out):
    # 俯拍时两手从左右将衣袖放下，随后撤出。再由右手抚平胸前的褶子。
    push();c.scale(d,1)
    push(175+119*out,87+39*out,.93,13+11*out)
    if layer==0:
        sleeve02(15,56,.96,-26,True)
        warmStroke('M-55 16 Q-51 -21 -21 -34 Q21 -46 38 -6 Q43 4 40 39 L37 66 L-13 64 Q-18 46 -55 16Z',grad(-14,-29,28,53,'e69a5f','ffb871','c97045'),1.38)
        for j in range(4):
            push(-4+2*sin(1.5*j),-27+17*j,1-.04*j)
            strokeFill('M-50 -3 Q-50 -11 -36 -10 L18 -10 Q32 -7 28 5 Q26 11 1 10 L-40 9 Q-51 8 -50 -3Z',grad(-1,-9,-1,11,'ffdc8e','ef9d57','ac5635'),'7a3324',1.17)
            path('M11 -7 Q8 0 11 6 M15 -4 L14 0','a2482a',.68,.89);pop()
    else:
        push(-1,-2,1,-5*out)
        st='M32 45 Q-1 51 -14 33 Q-22 24 -24 13 L-46 -17 Q-53 -31 -40 -37 Q-30 -42 -18 -32 L12 -8 Q29 4 30 21'
        edgeShade(st,2,3,.19)
        path(st,grad(-34,-38,27,39,'ffd284','ffb76f','d47749'));path(st,'783024',.98,1.22)
        nail(-34,-25,15,19,-43)
        path('M-25 -6 Q-17 -6 -10 -15 M-20 -3 L-10 -9 M-6 21 L-9 12','ad462a',.75,.97)
        path('M-47 -26 Q-45 -38 -35 -35 M-23 -32 L-8 -21','ffe0a2',.89,1.28)
        pop()
    pop();pop()

def frontLift(t,z):
    board(t,1,.26)
    u=E(.09,3.32,z);w=E(3.5,6.21,z)
    family(t,1,280,364+13*u,1.44,-8+12*u,.48*flash(z,4.27,.91),True,0,-1.1)
    push(269-6*u,886-383*u+6*sin(2.04*z)+28*w,1.2+u*.17,-4+7*u-9*w)
    for side in (-1,1):
        shoulderHold(t,side,0,u)
    coat(t,0,0,1,0,.09,.01,.89-.26*u)
    for side in (-1,1):
        shoulderHold(t,side,1,u)
    pop();glow(56,479,211,'ffb456',.19)
def measured(t,z):
    # 襁褓俯拍。衣领先遮住了胸口，随后指腹轻轻抹平衣褶。
    u=E(0,2.53,z);leave=E(2.37,3.37,z);p=E(3.31,4.68,z);w=E(4.82,6.34,z)
    cam(270,441,1.04+.081*u)
    clothtop(t);baby(t,269,314,1.37,.03,0,1-.99*flash(z,2.3,.144),2*u-1,-6+5*u,True)
    yy=1002-513*u
    push(270,yy,1.09,6-5*u)
    for side in (-1,1):
        if leave<1:layHands(t,side,0,leave)
    coat(t,0,0,1,0,.33,0,.31)
    for side in (-1,1):
        if leave<1:layHands(t,side,1,leave)
    pop()
    if p>.01 and w<1:
        x=684-340*p+342*w
        y=616+83*p+192*w
        push(x+8,y+10,1.27,-26)
        ov(0,14,54,71,'181019',.29);pop()
        palmDown(t,x,y,1.29,-45+12*p,1,.1+.22*(1-p),True)
    pop()
def legacy(t,drop=1,extra=1,rest=1,quiet=0,pan=0,trainMove=None):
    board(t,1,.48+quiet*.39)
    glow(67,573,236,'ffa850',.21)
    boxcradle(t,270,757,.94,True,0,-3+5*pan,.28-.19*quiet,.07+.47*quiet)
    ov(282,802,212,36,'150c14',.25*drop)
    if trainMove is not None:
        toyTrain(t,trainMove,875,.83,trainMove/56)
    coat(t,270,558,.821,1.01*sin(t*.69),drop,extra,.19+.51*(1-drop),rest)
    if quiet:tint('071730',.24*quiet)
def posterB():
    legacy(4.22,1,1,1,0,1)
    glow(298,447,137,'ffd778',.21)
    toyTrain(.1,195,781,.72,0,-5)
    vignette(.75)
def visitB(t):
    if t<5:
        floatcam(t,0,5,270,480,1,282,469,1.11)
        board(t,1,.5);boxcradle(t,209,765,.77,True,.1,3,.72)
        star(327,381,2.91,flash(t,2.86,.31));pop();showTitle(t,1)
    elif t<9.5:
        z=t-5;u=E(.19,3.52,z)
        board(t,1,.51);family(t,1,310-61*u,404+41*u,1.72,-3-9*u,.28*flash(z,2,.82),True,0,-1.4*u)
        glow(81,464,266,'ffc154',.21)
        call('“这箱子，你还留着？”',z,.67,3.5)
    elif t<14.31:
        z=t-9.5;floatcam(z,0,4.81,270,471,1.04,270,488,1.15)
        trunk(t,z);pop()
    elif t<19.72:
        z=t-14.31
        floatcam(z,.28,5.04,232,445,1.37,303,523,1.82,4,7)
        trunk(t,z+6,True);pop()
    elif t<23.92:
        z=t-19.72;u=E(0,4.13,z)
        cam(352,373,2.17+.53*u)
        board(t,1,.04)
        star(338,379,1.71,flash(z,2.07,.29))
        glow(362,360,83,'ffb944',.12+.18*u)
        pop();call('“小时候，我总梦见开火车。”',z,.31,3.63)
    elif t<30.48:
        z=t-23.92;cam(270,491,1.06+.037*E(0,6,z));frontLift(t,z);pop()
        call('“这身衣裳，一回也没穿上。”',z,2.53,3.69)
    elif t<36.87:
        measured(t,t-30.48)
    elif t<41.11:
        z=t-36.87;u=E(.2,4.24,z)
        floatcam(z,0,4.24,270,512,1.33,270,480,1.01)
        legacy(t,.21+.69*u,0,0,0,u);pop()
    elif t<47.6:
        z=t-41.11;u=E(0,6.46,z)
        floatcam(z,0,6.46,362,569,1.99,401,776,2.91)
        legacy(t,.9+.1*u,u,0,0,1-u);pop()
    elif t<52.9:
        z=t-47.6;u=E(0,3.72,z)
        floatcam(z,0,5.3,403,795,3.19,345,727,2.12)
        legacy(t,1,1,u,0,0)
        star(371-59*u,817+32*u,2.92,.91*flash(z,2.27,.32))
        pop()
    elif t<57.81:
        z=t-52.9;u=E(0,4.9,z)
        cam(270,415,1.19+.12*u)
        board(t,1,.9)
        family(t,1,269,435,1.62,8-15*u,.57*E(.37,1,z)*E(3.83,3.18,z),True,0,-1.92*u)
        glow(65,446,313,'ec9b53',.2);pop()
        call('“大一点，能穿好多年。”',z,.31,3.85)
    elif t<64:
        z=t-57.81;u=E(0,4.75,z)
        floatcam(z,0,5.91,271,508,1.47,270,480,1.012)
        legacy(t,1,1,1,.4+.6*u,0,-142+447*u-7*flash(z,4.92,.14))
        pop()
    else:endcard(t-64,1)
    end3(t,1)
