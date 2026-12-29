# 恰逢春 · 一样的红鸡蛋
def bigSister(t,x,y,k,joy,lower,gaze=0,say=0,tilt=0):
    # A child's two low bunches; she anticipates the adults' return.
    push(x,y+2.1*cos(t*2.37),k)
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M43 210 L74 356 L30 372 L6 261 L7 361 L-1 355 L-3 214Z',grad(-6,215,74,369,'0b182b','344859'))
        path('M25 346 L70 338 Q100 352 107 373 Q78 381 27 375Z','27161e')
        pop()
    path('M-118 220 Q-93 91 -60 79 L-10 61 L57 76 Q112 98 115 221 L126 269 L-130 269Z',grad(-120,145,111,155,'3b1b28','a33120','cb5030','552432'))
    rect(-27,42,54,61,grad(0,66,0,100,'592024','c16d45'),1,10)
    path('M-61 88 L14 120 L55 80 L68 95 L16 137 L-54 110 Z','f3bb6a')
    for n in range(3):
        y0=146+n*33;ln(-1,y0,24,y0,'ffcc71',.89,4);ov(24,y0,4,4,'965324')
    push(0,0,1,-4.5*joy+7.2*E(.32,.9,lower)+.9*sin(t*2)+tilt)
    path('M-104 10 Q-139 -122 -23 -135 Q85 -160 108 -49 L100 37 Q15 94 -99 45Z',grad(-70,-147,91,-13,'432124','171622','0d101b'))
    for d in [-1,1]:
        push();c.scale(d,1);ov(91,21,14,19,'d67e55')
        push(99,24,1,6*sin(t*2.3+d))
        path('M-2 -11 Q57 -14 47 17 L41 13 L55 45 Q3 58 -5 5Z',grad(11,5,46,47,'372029','0e1420'))
        path('M10 27 Q23 46 54 42','e7954c',.8,1.1)
        rect(-2,-6,11,19,'e69537',1,4)
        poly([(4,13),(17,42),(-4,33)],'df462b');pop();pop()
    outline='M-87 -39 Q-44 -111 43 -85 Q104 -61 87 11 Q86 66 16 90 Q-7 99 -47 78 Q-91 52 -87 -39 Z'
    path(outline,grad(-80,-72,87,60,'a44633','ffb96d','c76d46'))
    c.save();c.clipPath(shape(outline),doAntiAlias=True)
    for d in (-1,1):
        glow(d*57,33,27,'e9462f',.54)
        dx=gaze
        dy=-3*joy+5*max(0,lower)
        jointEye(1.18,d*37,9,1-max(flash(t%3.31,1.9,.102),flash(t,34.56,.131)),dx,dy,.85*max(0,joy-.08),d)
    pop()
    path(outline,'70291f',.81,1.6)
    path('M-99 -3 Q-113 -124 -8 -125 Q94 -129 99 -19 L86 6 L73 -37 L47 -21 L36 -39 L31 -19 L4 -18 L-2 -32 L-3 -18 L-43 -17 L-42 -34 L-55 -21 L-77 -21 L-86 17 Z',grad(-20,-130,41,-16,'43201e','241722','14121d'))
    path('M-97 -39 Q-76 -135 11 -125 M7 -124 Q80 -120 94 -51','fb984b',.84,1.94)
    for i in range(8):stroke(-29+4*i,-100,-57+13*i,-73,-89+20*i,-64,-75+21*i,-37,'955948',.28,1.08)
    ov(1,34,2.63,1.75,'bc542d')
    y0=59-6*joy
    p=s.Path().moveTo(-12-5*joy,y0).quadTo(0,51+14*joy,12+5*joy,y0).quadTo(0,56+27*joy+say*17*(.5+.5*cos(11*t)),-12-5*joy,y0)
    c.drawPath(p,paint('732a24'))
    if joy>.52:ln(-4,y0+10*joy,4,y0+10*joy,'f9ab72',.98,1.6)
    pop()
    pop()

# 恰逢春 · 小名
def herDad(t,x,y,k,tilt,talk=0):
    who=1
    elder=who==0;father=who==1
    hair=grad(-93,-145,53,-49,*([('7f715e','574e48','32282c'),('433331','221d24','121924'),('422123','29191e','1d141d')][who]))
    cloth=['7b4d3a','35615c','bd5527'][who]
    push(x,y+1.94*sin(t*2.11+who),k,tilt+1.76*sin(t*1.76+who))
    path('M-111 114 Q-95 79 -38 65 L30 63 Q95 76 114 127 L154 374 L-159 383 Z',grad(-114,150,122,193,'331e28',cloth,'432628'))
    if not father:
        for j in range(28):
            x1=89*sin(1.47*j);y1=166+3.36*j
            ov(x1,y1,2.21,2.11,'ffda86',.54)
            for h in range(4):ov(x1+4.3*cos(h*1.57),y1+4.3*sin(h*1.57),1.6,1.72,'ffdfa3',.43)
        ov(-79,-92,46,39,hair)
        path('M-111 -105 Q-94 -145 -64 -116','fac476',.86,1.51)
        if elder:ln(-75,-99,-129,-122,'e8ae4d',1,3.4)
    rect(-24,13,48,84,grad(-21,68,21,86,'a85b3e','cd7652','ea9c69'))
    if father:
        path('M-32 65 L2 101 L31 66 L66 91 L20 147 L8 117 L-30 142 L-54 75','dbc290')
        path('M-40 57 L-76 91 L-23 171 L-18 136 L-2 112 M35 61 L83 105 L25 136 L11 114','385f5d')
    else:
        path('M-41 75 L10 100 L44 65 L54 84 L12 113 L-46 87Z','ebac6e')
        for i in range(3):
            ln(7,119+i*20,28,124+i*20,'f1bc6c',.95,3);ov(26,124+i*20,3,3,'ffe1a2')
    if not father:
        ov(-2,-46,94,85,hair)
        if not elder:ov(63,-53,36,57,'24191d')
    for d in [-1,1]:
        ov(d*78,11,14,21,'dd825a')
        if not father:
            ln(d*83,23,d*83,35,'ecb859',1,1.2);ov(d*83,36,4.2,6,'ffd48a')
    outline='M-78 -49 Q-26 -117 64 -67 Q98 -28 65 42 Q35 80 3 85 Q-31 85 -64 44 Q-89 7 -78 -49 Z'
    path(outline,grad(-71,-36,74,58,'ba6352','f9b87e','f3ad72','ca6941'))
    for d in [-1,1]:
        push(33*d,1,.88)
        c.scale(d,1)
        glow(17,25,32,'d95436',.32)
        blink=1-flash(t%2.81,1.21+who*.31,.119)
        if elder:
            path('M-19 5 Q3 -10 22 4 Q4 -4 -19 5','3b1820')
            path('M15 7 L27 12 M15 10 L23 16 M-11 14 Q0 20 14 12','a05537',.76,1.2)
        else:
            push();c.scale(1,max(.02,blink))
            p='M-21 4 Q-4 -12 22 1 Q8 14 -10 10 Z'
            path(p,'ffe0ac')
            c.save();c.clipPath(shape(p),doAntiAlias=True)
            xx=-2-.6*d
            ov(xx,6,9,10,'4a251c')
            ov(xx,4,6,8,'1c101b');ov(xx+2*d,1,2,2,'fff9d2');pop();pop()
            stroke(-21,5,-8,6-13*blink,8,8-15*blink,22,1,'34171b',1,3.3)
            if not father:ln(17,0,25,-3,'36141b',1,1.75)
        stroke(-21,-15,-6,-25,8,-25,23,-18,'583020',.96,3.34 if not father else 6.24)
        pop()
    path('M-2 14 Q-11 26 -4 27 L5 27','a7502c',.83,1.46)
    ov(-4,18,2.1,3,'ffd793')
    mo=4+talk*(.3+.7*sin(t*11.4)**2)*14
    p=s.Path().moveTo(-20,41).quadTo(0,51,20,41).quadTo(1,52+mo,-20,41)
    c.drawPath(p,paint('7b2d27'))
    if father:
        path('M-79 19 Q-103 -26 -79 -82 L-92 -79 Q-67 -99 -41 -102 L-56 -112 Q-16 -132 28 -110 L60 -111 L54 -103 Q114 -80 83 14 L71 -29 L55 -53 L47 -40 Q21 -53 20 -77 Q-16 -45 -48 -49 L-30 -64 L-64 -47 Z',hair)
        path('M-62 -49 Q-34 -42 -4 -74 Q-2 -50 -35 -26 Q-13 -30 12 -46 L21 -86 L-30 -82Z',hair)
        for j in [-1,1]:
            ov(j*31,7,26,20,'382424',.98,2)
            ln(j*55,1,j*79,-5,'39202a',.98,2)
            ln(j*30-9,0,j*30-4,-5,'ffedbe',.57,1.71)
        ln(-5,4,5,4,'382424',.89,2)
        path('M-81 -74 Q-64 -108 9 -111 M34 -95 Q74 -90 86 -51','e69a60',.82,1.8)
    else:
        path('M-76 23 Q-104 -61 -65 -96 Q21 -145 76 -75 Q92 -62 77 20 L65 -27 Q34 -35 13 -70 Q-11 -41 -51 -39 L-39 -52 L-68 -34Z',hair)
        for i in range(9):
            stroke(13,-96,-8,-73-3*i,-41,-52-3.5*i,-66,-44-i*3,'dec38d' if elder else '774131',.56 if elder else .49,1.7)
        path('M-70 -87 Q-12 -139 45 -101 M58 -91 Q79 -75 82 -48','ffd27d',.82,1.73)
    pop()

def redEgg(x,y,k,th=0,mark=0):
    push(x,y,k,th)
    outline='M0 -62 C23 -62 47 -28 47 9 C47 45 25 61 0 61 C-25 61 -47 45 -47 9 C-47 -27 -23 -62 0 -62Z'
    path(outline,grad(-42,-17,46,16,'88211c','f34b26','c51b15','78101d'))
    c.save();c.clipPath(shape(outline),doAntiAlias=True)
    rect(-67,-72,137,146,grad(-19,-55,-8,64,('ffcc73',.22),('941415',.04),('390e1f',.58)))
    glow(-18,-29,42,'ffcd7c',.54)
    path('M-43 12 Q-43 -37 -11 -53 Q-34 -32 -38 7Z','ffb855',.67)
    path('M23 54 Q48 27 41 -15','f8702f',.72,1.43)
    push(-18,-33,1,34);ov(0,0,5,10,'ffe293',.81);ov(6,12,2.2,2.2,'ffedbe',.81);pop()
    for j in range(57):ov(44*sin(j*3.88),57*cos(78.1*j),.34+.51*(j%3),.67,'ffdb8d',.32 if j%4 else .12)
    if mark:
        for j in range(5):
            push(3,1,.85,72*j);ov(0,-9,4.9,9,'fdeb96',.61);pop()
        ov(3,1,3.8,3.8,'fff5c1',.92)
    pop();path(outline,'771621',.86,1.67)
    pop()
def basket(t,x,y,k):
    push(x,y,k)
    ov(0,83,214,34,'31101a',.39)
    path('M-170 -1 C-219 -310 211 -303 170 -1','67331c',1,22)
    path('M-170 -1 C-219 -310 211 -303 170 -1','dc954a',1,15)
    path('M-173 -1 C-217 -301 205 -303 170 -1','fad17b',1,2)
    for i in range(6):
        x1=-65+25*i
        ln(x1,-228+abs(x1)*.11,x1+4,-212+abs(x1)*.111,'713421',1,1.44)
    ov(0,-41,218,64,'8f4e26');ov(0,-40,210,59,grad(0,-72,0,9,'6b371b','34131a'))
    for j in range(4):redEgg(-113+74*j,-89+10*sin(43*j),.91-.12*(j%2),23*sin(j*2.1),j==2)
    for j in range(5):redEgg(-156+78*j,-38+12*cos(j*2.67),.86+.16*cos(j*2.1),27*cos(.32+j*1.76),j==2)
    p='M-220 -44 Q-202 56 -150 85 Q-8 125 150 85 Q211 41 220 -44 Q18 44 -220 -44Z'
    path(p,grad(-222,0,221,0,'81421d','f1aa4f','be7138','68321a'))
    c.save();c.clipPath(shape(p),doAntiAlias=True)
    for j in range(8):
        y1=-46+15*j
        stroke(-226,y1,-92,y1+57,96,y1+61,226,y1,'71371c',.83,1.7)
        stroke(-226,y1+2,-92,y1+59,96,y1+63,226,y1+2,'ffe291',.84,1.14)
    for j in range(36):
        x1=-225+j*13
        ln(x1,-49,x1*.61,118,'834320',.63,4);ln(x1-1,-47,x1*.61-1,119,'efb362',.99,2)
    pop()
    path('M-220 -44 Q0 44 220 -44','763a22',.99,17)
    path('M-220 -48 Q0 40 220 -48','e9a759',1,10)
    path('M-220 -52 Q0 36 220 -52','ffd682',.92,2)
    pop()
def ceramic(t,x,y,k,girl):
    push(x,y,k)
    ov(0,89,122,17,'351319',.39)
    rect(-62,69,124,23,grad(-60,76,61,75,'3c5362','acbfc1','f5dfb9','657e82'),1,9)
    p='M-122 -4 L121 -4 Q105 83 0 84 Q-113 84 -122 -4Z'
    path(p,grad(-129,-16,122,61,'527181','aae0e0','fff6c5','d2ddc1','729394'))
    path(p,'663522',.77,1.41)
    path('M-118 5 Q0 46 118 5 M-111 27 Q0 56 111 27 M-62 81 Q-4 93 62 81','294f72',.93,2.44)
    for d in (-1,1):
        for j in range(3):
            push(d*(57+j*14),56-6*j,.47,13*d*j)
            for jj in range(5):
                push(0,0,1,72*jj);ov(0,-9,3,9,'325578',.89);pop()
            ov(0,0,3,3,'af7561')
            pop()
    label('姐姐' if girl else '弟弟',0,67,29,'21446c',1,2,'STKAITI',False)
    pop()
def bowlInside(x,y,k):
    push(x,y,k)
    ov(0,0,124,31,'405870');ov(0,-2,121,29,'ffefc0')
    ov(0,-3,115,26,'426a85');ov(0,-3,111,23,grad(0,-26,3,16,'567481','aed3d5','fffbd7'))
    pop()
def bowlFront(t,x,y,k,girl):
    push(x,y,k)
    path('M-124 -4 Q-111 46 123 -4 Q102 84 0 84 Q-112 83 -124 -4Z',grad(-115,31,115,44,'607d8a','afd3da','fffad6','e5e8c9','809b9b'))
    path('M-122 -1 C-111 35 111 35 122 -1','fff7cd',1,6)
    path('M-121 5 C-113 39 109 39 121 5 M-116 13 C-98 45 98 45 116 13','29577d',1,2.1)
    for d in (-1,1):
        push(62*d,52,.57,13*d)
        for i in range(5):push(0,0,1,72*i);ov(0,-10,5,9,'204f73',.91);pop()
        ov(0,0,3,3,'c87e44');pop()
        path('M73 46 Q84 35 99 31 M-73 46 Q-84 35 -99 31','204a69',.84,1.61)
    label('姐姐' if girl else '弟弟',0,69,29,'193c60',1,2,'STKAITI',False)
    pop()
def littleHand(x,y,k,d,grip=1,back=False,degree=0):
    # Fingers curl independently as the eggs are weighed and put down.
    push(x,y,k,degree);c.scale(d,1)
    if back:
        path('M-23 39 Q-49 16 -50 -15 Q-41 -42 -15 -40 L41 -24 Q62 -3 41 39 L23 80 L-20 74Z',grad(-46,-20,46,51,'d27d46','ffbd79','ab502c'))
        path('M-28 54 L27 59 L65 319 L-54 332Z',grad(-35,62,47,123,'811e19','d14b26','782025'))
        path('M-30 57 Q-8 69 28 63 M-32 64 Q-3 76 31 70','ffbb63',.88,3.18)
    else:
        for i in range(3):
            push(52+18*(1-grip)-i*4,-5+i*14,1,6-21*i)
            ln(0,-3,-13-8*grip,-7,'913e27',1,18-i)
            ln(0,-4,-13-8*grip,-8,'ef935b',1,15.2-i)
            ln(-3,-9,-12-8*grip,-11,'ffca7d',.9,1.55);pop()
        smallthumb(-42-19*(1-grip),18,.84,1,-22+21*grip)
    pop()
def fromAbove(t):
    topTable(t,1)
    push(270,459,.99,-5)
    ov(4,8,243,256,'451e1d',.5)
    ov(0,0,243,244,grad(-210,0,243,0,'8f4018','ffc561','894324'))
    for i in range(8):
        ov(0,0,242-i*4,242-i*4,'6b351b',.75,1.37)
        ov(0,0,241-i*4,241-i*4,'ffd17a',.83,1.2)
    for i in range(42):
        push(0,0,1,i*360/42)
        ln(0,-242,5,-208,'6f3218',1,4.4);ln(1,-242,6,-208,'ffbe68',.94,2.27);pop()
    ov(0,0,210,210,'56231c')
    for i in range(25):ov(0,0,208-i*7,208-i*7,'d78447',.3,2)
    for j in range(10):
        a=j*pi/5-.03
        x=153*sin(a);y=152*cos(a)
        redEgg(x,y,.69+.17*(1+sin(37*j)),13-36*sin(j*4.6),j in (2,8))
    redEgg(6,-76,.83,-18)
    redEgg(4,82,.59,32)
    for d in (-1,1):
        u=t-(1.08 if d==-1 else 3.34)
        grip=E(.05,.46,u)*(1-E(6,6.5,u))
        lift=E(.48,2.17,u)
        xx=d*(59+55*lift);yy=14+134*lift
        h=207*E(.33,-.78,u)
        redEgg(xx,yy,.9+.21*lift,d*(9+13*lift)+3.76*sin(t*4.3),0)
        if u>-.8:
            xx+=d*h*.48;yy+=h*1.3
            push(xx,yy,1,d*-10)
            path('M-21 70 Q-44 40 -32 25 L33 18 L30 88Z',grad(-29,49,27,19,'ad4927','fcbc73'))
            path('M-34 50 Q0 62 36 49 L70 596 L-82 587Z',grad(-31,75,49,117,'74181d','e35829','7e2424'))
            path('M-33 56 Q0 68 37 55 M-35 63 Q0 76 38 62','ffd783',1,3.2)
            littleHand(0,2,.86+.2*lift,d,grip,False)
            pop()
    pop()
    glow(367,175,278,'fff997',.29+.12*cos(t*.93))
    vignette(.44)
def compare(t,u,smile,cover=False):
    board(t,2)
    tint('8f341b',.092)
    k=1.39 if not cover else 1.48
    y0=427 if not cover else 491
    g=4.7*sin(2.64*u)*(1.-smile)
    bigSister(t,271,y0,k,smile,.3,g,0,3.3*cos(1.79*u))
    for d in [-1,1]:
        q=E(d*.21,1.37+.39*d,u)
        h=E(1.39,3.52,u)
        x=271+d*(151+17*q-31*h)
        y=y0+191-101*q+11*d*(1-h)+6*sin(3*u+d)*(1-h)
        if cover:x=271+d*111;y=y0+152
        size=(1.16 if cover else .83+.13*q)
        theta=d*5+5*sin(t*2+d)*(1-h)
        littleHand(x,y+15,size,d,1,True,-6*d)
        redEgg(x,y-6,size,theta)
        littleHand(x,y+15,size,d,1,False,-6*d)
    cut=777 if cover else 711
    rect(-15,cut,575,390,grad(0,cut,2,978,'cc8037','8b4222','441f23'))
    for j in range(8):
        ln(-10,cut+3+j*36,570,cut+4+j*36,'612518',.87,1.7)
        ln(-10,cut+4+j*36,570,cut+5+j*36,'f3b553',.72,1.1)
    glow(359,cut+51,147,'ffea92',.29)
    if not cover:drifting(t,4,.82)
    glow(29,211,249,'ffce7e',.31)
def eggCarrier(t,x,y,eggAng,reach,who,side=1):
    adult=(who==1)
    d=1 if side>0 else -1
    a=1.17 if adult else 1.01
    h=766*(1-reach)**1.81
    X=13*(1-reach)
    if reach>0:
        push(x,y,a,eggAng);c.scale(d,1)
        push(0,-h)
        path('M-41 -13 Q-47 -31 -39 -52 L-44 -108 L14 -123 Q39 -72 41 -44 Q39 -21 27 -19 L3 -32Z',grad(-41,-121,42,-11,'be6b42','ffca83','ae502f'))
        path('M-51 -73 L24 -92 L-64 -869 L-221 -869Z',grad(-59,-222,39,-204,*[('8b3724','d95527','871e24'),('112940','315e69','182d42')][who]))
        path('M-52 -80 L22 -98 M-52 -88 L22 -106','e1b25d',1,3.4)
        pop();pop()
    redEgg(x,y,.78,eggAng)
    if reach>0:
        push(x,y,a,eggAng);c.scale(d,1)
        push(0,-h,1)
        skin=grad(-38,-48,38,-9,'c27543','ffbf76','eb975c')
        for j in [2,1,0]:
            u=23+X+8*j;v=-30-7*j
            stroke(7+j*6,-57,u,-44,u+3,-20,u+1,-1-j*6,'923d25',1,16-j*.61)
            stroke(7+j*6,-58,u,-45,u+3,-21,u+1,-2-j*6,skin,1,14-j*.61)
            ln(u,-12-j*6,u+1,-4-j*6,'ffcd8b',.87,5.56)
        path('M-27 -59 C-50 -55 -52 -21 -40 2 Q-35 12 -26 8 Q-19 4 -22 -5 L-27 -21 Q-29 -32 -13 -39 L-8 -50Z',grad(-42,-46,-23,8,'f5ae6e','dd8050','ffc482'))
        path('M-43 -42 Q-52 -20 -40 2 Q-35 12 -26 8 Q-19 4 -22 -5 L-27 -20 Q-29 -32 -14 -38','984026',.87,1.01)
        path('M-38 -6 Q-34 -11 -27 -7 L-25 1 Q-29 7 -36 3Z','ffce9a',.87)
        ln(-40,-16,-29,-19,'a04c2f',.68,1.11)
        pop();pop()
def dining(t,phase,mode=0):
    # A low reverse angle, with the bowls kept in the same screen positions on the cut.
    cam(270,428,1.18);board(t,2);pop()
    glow(87,374,284,'fff5cb',.32)
    rect(-5,553,561,427,grad(0,552,0,981,'e39a4f','b66c31','834022','361d22'))
    for j in range(9):
        y=557+34*j+2.7*j*j
        ln(-8,y,550,y+7,'65231e',.61,1.31);ln(-8,y+1,549,y+8,'ffcf7b',.71,.83)
        for i in range(4):stroke(-10,y+8+5*i,132,y+12+6*i,334,y+4+4*i,557,y+18+4*i,'682b1a',.28,.85)
    glow(340,552,197,'ffce66',.47)
    y=590
    for i,bx in enumerate((141,399)):
        ceramic(t,bx,y,.98,1-i);bowlInside(bx,y,.98)
    if mode==0:
        for n in (0,1):
            v=phase-2.29*n
            if v<-.17:continue
            p=E(-.18,1.21,v)
            reach=1-E(1.32,2.12,v)
            x=399+(-1 if n==1 else 1)*43+(1-p)*(-84-66*n)
            yy=563-655*(1-p)+5*flash(v,1.29,.13)
            eggCarrier(t,x,yy,14*(-1 if n else 1)+12*(1-p),reach,0,1 if not n else -1)
    else:
        if mode==1:
            p=E(1.82,5.24,phase)
            u=E(1.05,2.52,phase);v=E(4.27,5.7,phase)
            reach=E(.13,1.31,phase)*(1-E(6.03,7.28,phase))
        elif mode==2:p=0;u=v=reach=0
        else:p=1;u=v=1;reach=0
        redEgg(443-44*E(.04,.56,p),563,.78,14-14*E(.04,.56,p)+7*sin(21*p)*sin(p*pi))
        x=356-215*p
        yy=563-175*(u-v)-26*sin(pi*p)+5*flash(phase,5.61,.115)
        eggCarrier(t,x,yy,-12*(1-p)+5*sin(3.4*phase)*sin(pi*p),reach,1,1)
    for i,bx in enumerate((141,399)):bowlFront(t,bx,y,.98,1-i)
    drifting(t,6,.73)
def sisterRoom(t,joy,look=0,mouth=0,tilt=0):
    board(t,2)
    bigSister(t,270,438,1.51,joy,look,-4*look+1,mouth,tilt)
    rect(-6,684,555,315,grad(0,684,0,944,'e9a450','a35926','56251f'))
    for j in range(9):ln(-5,687+33*j,560,693+33*j,'773a20',.54,2)
    basket(t,268,864,.84)
    glow(60,351,224,'ffd27c',.33)
    drifting(t,7,.8)
def onTheTable(t,v):
    cam(270,454+22*v,1.35-.3*v,3-6*v)
    topTable(t,1)
    push(294-v*38,421,.97+.13*v,-11+14*v)
    foldedPaper(t,1-v)
    if v<1:
        push(-90-91*v,36+29*v+716*E(.82,1,v),1.18,-16)
        rect(-23,41,55,437,grad(-22,68,40,72,'671824','c74023','75222b'),1,8)
        ln(-22,48,27,48,'ffce7c',1,5)
        path('M-15 44 Q-27 1 -18 -16 L13 -10 L25 48Z',grad(-23,22,11,9,'a84e35','ed9056','ffbd77'))
        smallthumb(-14,3,1,1,-26);pop()
    pop()
    for i,x in enumerate([123,420]):
        y=716
        ov(x+6,y+11,111,111,'441413',.37)
        ov(x,y,110,110,grad(x-68,y-78,x+72,y+71,'eefdeb','9ebfb8','ffe3b6'))
        for r1 in (100,93,61):ov(x,y,r1,r1,'2b688d',.85,2.26)
        ov(x,y,88,88,grad(x,y-82,x,y+76,'587e85','cae0bf','fdf0ba'))
        ov(x+3,y+20,53,48,'472122',.33)
        redEgg(x,y,.9,15*(i*2-1))
    glow(124,239,238,'ffd675',.29);pop()
    drifting(t,12,.82)
def posterC():
    compare(6.78,3.91,.76,True)
    drifting(3.91,19,.76)
    vignette(.79)
def visitC(t):
    if t<5:
        u=E(0,5,t);cam(270,480+66*u,1+.17*u)
        board(t,2);basket(t,276,737,.93)
        pop();drifting(t,11,.81);showTitle(t,2,824)
    elif t<9.23:
        z=t-5;u=E(.19,4.2,z)
        cam(270,478+39*u,1.03+.12*u)
        sisterRoom(t,.21+.29*u,.11+.57*u,.63*flash(z,2,.95),4*sin(z))
        pop();call('“弟弟满月啦。”',z,.76,2.93,790)
    elif t<12.3:
        z=t-9.23
        cam(270,501,1.12+.19*E(0,3,z))
        board(t,2);bCradle(t,270,831,.93,.13+.67*E(.31,2.3,z),-4,1)
        pop();drifting(t,7,.89)
    elif t<18.35:
        z=t-12.3;u=E(0,6,z)
        cam(270,450+98*u,1.01+.23*u,3*u)
        fromAbove(z)
        pop()
    elif t<24.52:
        z=t-18.35;u=E(.04,6,z)
        cam(270,464,1.035+.091*u)
        compare(t,z,.11+.64*E(2.92,4,z))
        pop()
        call('“一样大。”',z,3.16,2.56,793)
    elif t<29.99:
        z=t-24.52
        cam(270,480+11*E(.86,4.8,z),1.029)
        dining(t,z,0);pop()
    elif t<33.64:
        z=t-29.99;u=E(0,1.52,z)
        board(t,2)
        herDad(t,644-355*u,406+21*u,1.72,8*u,.9*E(.48,.92,z)*E(2.95,2.27,z))
        glow(107,434,251,'ffbe67',.18);drifting(t,9)
        call('“两颗都给弟弟？”',z,.49,3.11,787)
    elif t<37.46:
        z=t-33.64;u=E(.23,1.37,z)
        cam(270,421,1.21+.074*u)
        sisterRoom(t,.23,1-u,.95*E(.54,.87,z)*E(2.57,1.91,z),-8*u)
        pop();call('“今天是他满月呀。”',z,.42,3.1,786)
    elif t<45.25:
        z=t-37.46
        cam(270,482,1.024);dining(t,z,1);pop()
    elif t<48.7:
        z=t-45.25;u=E(.53,2.68,z)
        cam(269,427,1.27-.08*u)
        sisterRoom(t,.04,1-u,0,4+6*u)
        pop()
    elif t<52.68:
        z=t-48.7;u=E(.01,2.8,z)
        board(t,2)
        herDad(t,270-31*u,419+36*u,1.67,-4-7*u,.81*E(.04,.74,z)*E(3.38,2.83,z))
        drifting(t,7,.85)
        call('“你当姐姐，也满月了。”',z,.075,3.85,789)
    elif t<55.83:
        z=t-52.68;u=E(.07,1.67,z)
        cam(269,422+27*u,1.24-.18*u)
        sisterRoom(t,.17+.8*u,0,.06,2*sin(4*z))
        pop()
    elif t<60:
        z=t-55.83;u=E(.18,2.28,z)
        onTheTable(t,u)
    else:settle(t-60,2)
    if t<60:dust(t,101,.52)
    vignette(.17);frameEnd(t,2)
