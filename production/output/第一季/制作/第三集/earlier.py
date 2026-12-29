def bigSister(t,x,y,k,joy,lower,gaze=0,say=0,tilt=0):
    # A child's two low bunches; she anticipates the adults' return.
    push(x,y+2.1*cos(t*2.37),k)
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M65 210 L74 356 L30 372 L10 305 L3 278 L0 260 L0 214Z',grad(-6,215,74,369,'0b182b','344859'))
        path('M25 346 L70 338 Q100 352 107 373 Q78 381 27 375Z','27161e')
        path('M50 273 Q52 321 58 333 L63 341 M28 284 L49 306 L28 297','85a4a8',.46,1.17)
        path('M31 354 Q65 336 87 357 L95 369 M34 368 L103 371','e7a053',.72,1.67)
        pop()
    path('M-118 220 Q-93 91 -60 79 L-10 61 L57 76 Q112 98 115 221 L126 269 L-130 269Z',grad(-120,145,111,155,'3b1b28','a33120','cb5030','552432'))
    rect(-27,42,54,61,grad(0,66,0,100,'592024','c16d45'),1,10)
    path('M-61 88 L14 120 L55 80 L68 95 L16 137 L-54 110 Z','f3bb6a')
    path('M-57 90 Q-17 112 14 124 L58 86 M-49 110 Q-21 122 15 139 Q8 178 12 269','ffd989',.98,1.29)
    path('M-33 86 Q-2 110 39 78 Q12 111 21 112 Q12 106 -3 104Z','772021',.41)
    path('M13 141 Q11 194 11 267','641622',.79,1.89)
    for d in (-1,1):
        push();c.scale(d,1)
        path('M69 111 Q66 136 76 163 L74 220 Q58 189 55 120Z','6d141b',.32)
        path('M75 101 Q102 116 108 178 M82 112 Q80 124 95 174','f9b457',.49,1.44)
        for n in range(6):stitch(36+24*(n%2),142+n*19,.43+.19*cos(3*n),14*n,'ffcc7b',.62)
        pop()
    for n in range(3):
        push(12,151+n*34,1.06)
        path('M-18 4 C-28 -8 -11 -14 -4 -1 Q-8 9 -18 4 M16 3 C26 -7 11 -10 6 0 Q15 8 16 3 M-16 0 L15 0','eeb462',.99,2.1)
        ov(0,1,4.34,3.85,'661421');ov(0,0,3.64,3.77,'fabf56');ov(0,-1,1.6,1.5,'fff294')
        pop()
    push(0,0,1,-4.5*joy+7.2*E(.32,.9,lower)+.9*sin(t*2)+tilt)
    path('M-104 10 Q-139 -122 -23 -135 Q85 -160 108 -49 L100 37 Q15 94 -99 45Z',grad(-70,-147,91,-13,'432124','171622','0d101b'))
    for d in [-1,1]:
        push();c.scale(d,1);ov(91,21,14,19,'d67e55')
        push(99,24,1,6*sin(t*2.3+d))
        path('M-2 -11 Q57 -14 47 17 L41 13 L55 45 Q3 58 -5 5Z',grad(11,5,46,47,'372029','0e1420'))
        path('M10 27 Q23 46 54 42','e7954c',.8,1.1)
        rect(-2,-6,11,19,'e69537',1,4);path('M9 4 Q36 -1 45 17 M7 15 Q17 29 41 32 M12 19 Q26 36 49 37','e0885d',.53,.98)
        poly([(4,13),(17,42),(-4,33)],'df462b')
        path('M5 8 Q-3 45 -15 42 Q-5 27 4 10Z','bb321e')
        stitch(3,4,.81,15,'ffcc67',1)
        ov(3,4,3.27,3.25,'bc3419');ov(3,3,1.52,1.69,'fff2c6')
        pop();pop()
    outline='M-87 -39 Q-44 -111 43 -85 Q104 -61 87 11 Q86 66 16 90 Q-7 99 -47 78 Q-91 52 -87 -39 Z'
    path(outline,grad(-80,-72,87,60,'a44633','ffb96d','c76d46'))
    c.save();c.clipPath(shape(outline),doAntiAlias=True)
    glow(-22,20,93,'ffeba4',.29)
    path('M-89 -24 Q-47 -49 76 -44 L92 -2 L82 12 L74 -30 L48 -14 L39 -28 L31 -10 L-1 -12 L-5 -24 L-7 -11 L-41 -10 L-43 -23 L-56 -14 L-76 -12 L-85 20Z','b04529',.31)
    path('M-93 21 Q-64 75 7 85 Q56 81 83 36 L69 86 L-4 111 L-72 72Z','ad3726',.3)
    path('M-88 21 Q-53 84 13 90 L-29 87 L-84 51 M73 45 Q70 54 36 79 Q71 71 73 45Z','ffd57f',.8)
    for d in (-1,1):
        for n in range(4):ln(d*(51+4.7*n),34+3*sin(4*n),d*(49+4.7*n),39+3*sin(4*n),'af3021',.58,.81)
        glow(d*57,33,27,'e9462f',.54)
        dx=gaze
        dy=-3*joy+5*max(0,lower)
        jointEye(1.18,d*37,9,1-max(flash(t%3.31,1.9,.102),flash(t,34.56,.131)),dx,dy,E(.8,.92,joy),d)
    pop()
    path(outline,'70291f',.81,1.6)
    path('M-99 -3 Q-113 -124 -8 -125 Q94 -129 99 -19 L86 6 L73 -37 L47 -21 L36 -39 L31 -19 L4 -18 L-2 -32 L-3 -18 L-43 -17 L-42 -34 L-55 -21 L-77 -21 L-86 17 Z',grad(-20,-130,41,-16,'43201e','241722','14121d'))
    path('M-97 -39 Q-76 -135 11 -125 M7 -124 Q80 -120 94 -51','fb984b',.84,1.94)
    for i in range(8):stroke(-29+4*i,-100,-57+13*i,-73,-89+20*i,-64,-75+21*i,-37,'955948',.28,1.08)
    for d in (-1,1):
        push();c.scale(d,1)
        for i in range(6):stroke(4+4.4*i,-113,41+2.77*i,-94,46+4.55*i,-81,62+4.42*i,-59+5*sin(i*2),'dd8753',.44,.94)
        path('M68 -79 Q87 -67 92 -36 M13 -120 Q29 -118 43 -113 M73 -90 L81 -79','f7a861',.62,1.26)
        path('M45 -36 Q55 -14 64 -17 L54 -28 M17 -32 L21 -11 L25 -23','251420')
        pop()
    path('M-4 29 Q-7 34 -2 36 L4 35','ba552b',.84,1.03)
    ov(-1,28,2.08,1.71,'ffda90')
    y0=59-6*joy
    p=s.Path().moveTo(-12-5*joy,y0).quadTo(0,51+14*joy,12+5*joy,y0).quadTo(0,56+27*joy+say*17*(.5+.5*cos(11*t)),-12-5*joy,y0)
    c.drawPath(p,paint('732a24'))
    if joy>.52:ln(-4,y0+10*joy,4,y0+10*joy,'f9ab72',.98,1.6)
    pop()
    pop()

# 恰逢春 · 小名
# 手背向镜头取红蛋。四个指尖的运动沿关节插值，指甲与最后一节对齐。

# 第一集修订。姐姐的画和番外中展开的图共用同一张底稿。
shots=[[2,7,11,15,19,21,23.2,27,36,43,50,57,65,70],[2,6,7.7,10,14,22,28,35,40.5,42.54,45.4,49.1,58,62],[2,7,12.8,19,23,27,33,37,42,46,53,56,62]]
def posterArt(e):
    if e==0:
        board(0,0);holderSet(6,1,0)
        vignette(.77)
    elif e==1:
        board(.5,1);scatters(2.41,1,.95)
        sister(43.02,269,483,1.32,.18,0,.06,1)
        scatters(.71,7,.61)
        vignette(.85)
    else:
        board(1,2);cradle(1,.7,False,.91,0)
        vignette(.76)
        leaf(406,382,.99,42,1,False)
def drawingPalm(t,power):
    # Dorsal palm, then the two supporting fingers, tucked into the base of the hand.
    skin=grad(-27,-61,46,73,'f2b671','cf8251','b55a39','7f382b')
    main='M-24 -15 C-38 -34 -22 -48 -9 -44 Q12 -34 23 -46 Q50 -72 72 -60 L125 -25 C145 -11 160 -20 191 -16 L182 81 Q143 77 112 63 Q91 62 65 71 Q29 75 17 47 Q10 14 -24 -15Z'
    strokeFill(main,skin,'6a2d25',1.44)
    path('M-17 -38 Q-4 -40 8 -30 L18 -10 L7 -3 L-20 -18 Q-27 -29 -17 -38Z','f7ac69')
    path('M-21 -33 Q-13 -46 -5 -33 L0 -25 L-12 -18Z','fac399',.75)
    path('M-22 -32 Q-20 -41 -13 -40 L-10 -39','ffe2ab',.78,1.41)
    # small finger
    little='M83 33 L60 46 C46 48 26 35 19 44 Q11 50 19 60 Q36 78 63 76 Q84 72 101 55'
    path(little,grad(36,41,42,77,'843a29','d97d46','ae5531','833827'));path(little,'66271f',.94,1.3)
    path('M20 49 Q29 50 32 57 L28 64 Q17 58 17 52Z','de9670',.88)
    path('M47 57 Q43 62 43 67 M70 57 L80 63','833620',.87,.96)
    # ring finger pressing from the far side
    ring='M89 12 Q79 10 62 12 L21 11 Q-5 5 -10 23 Q-11 34 4 40 L34 50 Q49 55 59 55 Q71 55 94 35'
    path(ring,grad(31,11,47,54,'963928','f0a161','c86a40','963b24'));path(ring,'662322',.88,1.41)
    path('M18 32 Q17 34 19 40 M39 38 L38 45 M43 40 L44 47 M75 36 Q68 39 69 44','873f29',.87,.99)
    path('M10 31 L24 34 M46 47 Q61 51 72 45','ffad67',.84,1.18)
    path('M-21 -15 Q2 -14 17 -27 L45 -43 L57 -8 Q19 -3 12 21Z','822f23',.51)
    for j,q in enumerate([106]):
        stroke(q,10,q+6,16,q+1,39,q-4,44-3*j,'843725',.62,.94)
    coat='M125 -48 L156 -58 Q169 -61 180 -54 L461 -31 Q710 -40 1295 22 L1309 514 L118 100 Q117 74 125 49 Q134 20 125 -48Z'
    strokeFill(coat,grad(176,-47,158,107,'9c3627','ba4325','892623','481729'),'171321',1.6)
    path('M120 -38 L133 -47 Q151 25 120 86 L109 79 Q130 24 120 -38Z',grad(118,-32,121,79,'f9d390','a47249','653428'))
    path('M137 -43 Q154 23 125 91 M143 -44 Q161 27 131 96','e1b46e',.8,1.13)
    path('M174 -49 Q207 -22 279 -31 Q198 -17 173 -29 L158 -6Z','ffe39c',.12)
    path('M174 56 Q247 91 317 60 Q248 109 178 87 M161 -11 Q182 6 161 62 Q168 21 161 -11','121223',.52)
    for j in range(5):
        push(160+j*16,51+9*j,.46,-19)
        path('M-12 -9 L-2 12 L16 -5 L10 -11 L-1 1 L-5 -6Z','ffba69',.58,1.35);pop()
def drawingFingers(t,power):
    # The middle phalanx rolls slightly towards the shaft on contact.
    push(.7-1.6*power,.78*power,1,1.81*power)
    middle='M88 6 Q68 -10 51 -12 L7 -14 Q-10 -14 -15 -2 Q-20 12 -15 20 C-9 29 2 28 8 22 L20 12 Q30 12 45 18 L66 31 Q83 36 97 24'
    edgeShade(middle,0,4,.24)
    path(middle,grad(31,-19,19,35,'94452e','edaa69','dd8652','b5583b'))
    path(middle,'722a21',.81,1.41)
    path('M12 15 Q13 3 17 1 Q33 2 50 16 L22 13 L8 24Z','a1462f',.49)
    nail(-5,13,15.7,16.3,197,False,.9)
    path('M20 -6 Q14 -2 14 5 M23 -5 L19 1 M44 5 Q41 10 41 14 M48 6 L46 13 M77 18 Q71 21 74 26','98412e',.85,.98)
    path('M25 -5 Q45 -6 63 9 M-16 1 L-17 9','ffd49c',.7,1.23)
    pop()
    push(.8*power,-1*power,1,-1.61*power)
    index='M113 -29 C98 -39 80 -57 64 -64 C53 -70 44 -68 35 -62 L0 -39 C-13 -31 -22 -19 -20 -7 Q-19 4 -8 4 C4 5 12 -11 25 -16 L48 -25 Q54 -26 66 -15 Q85 3 99 9'
    edgeShade(index,1.6,4.2,.18)
    path(index,grad(30,-61,54,2,'f6c481','eca667','d27c47','b35932'))
    path(index,'762e24',.94,1.33)
    path('M1 -38 L36 -60 Q48 -70 64 -62 Q53 -65 41 -58 L2 -34 Q-10 -28 -18 -15 Q-14 -29 1 -38Z','ffd797',.82)
    path('M-15 0 Q-7 4 4 -11 L17 -22 L51 -34 Q67 -30 84 -11 Q56 -31 48 -24 L18 -13 Q5 -3 -2 2 Q-9 7 -15 0','a3482e',.48)
    nail(-7,-13,16.9,19.7,213,False)
    path('M9 -35 Q12 -28 18 -22 M14 -36 Q17 -32 19 -27 M42 -51 Q52 -46 50 -35 M47 -56 Q55 -53 55 -42 M62 -56 L67 -47 M92 -27 Q90 -20 88 -15','9f452b',.84,1.24)
    path('M-1 -33 L12 -43 M26 -42 L37 -49 M58 -60 Q75 -52 88 -40','ffda8a',.84,1.15)
    for a,b,k in []:ov(a,b,k,k*.82,'86331c',.6)
    pop()

# 蜡笔的笔尖以“我”的笔画为锚点。写完提腕，指腹始终卡住笔杆。
kidStroke=[[(-143,108),(-148,111)],[(-150,114),(-134,114)],[(-144,111),(-144,125),(-147,123)],[(-150,120),(-139,117)],[(-140,107),(-139,116),(-137,121),(-133,123),(-133,119)],[(-135,115),(-138,120),(-142,123)],[(-137,109),(-134,111)]]
def crayonMark(t):
    j0=sat((t-1.07)/2.12)*7
    X,Y=kidStroke[0][0]
    for j,points in enumerate(kidStroke):
        if j>j0:break
        n=len(points)-1
        v=sat((j0-j)/.72)*n
        for m0 in range(n):
            u=sat(v-m0);a,b=points[m0];x,y=points[m0+1]
            X=L(a,x,u);Y=L(b,y,u)
            if u>0:ln(a,b,X,Y,'583125',.98,1.7)
            if u<1:break
        if j<6 and j0-j>.72:
            X=L(X,kidStroke[j+1][0][0],E(.72,1,j0-j));Y=L(Y,kidStroke[j+1][0][1],E(.72,1,j0-j))
    a=E(.97,-.11,t);r=E(3.21,5.18,t)
    X+=267*a+501*r;Y+=106*a-114*r-18*flash(t,3.6,.25)
    k=.662; tilt=34+1.76*sin(4.72*t)+8*r
    push(X,Y,k,tilt)
    force=.61+.35*sin(t*12)
    ov(13,3,16,4.1,'592320',.16)
    push(0,-107,1,2);drawingPalm(t,force);pop()
    rect(-8,-286,16,252,grad(-8,-188,8,-188,'5f2419','faa33f','da6928','812520'),1,3)
    path('M-8 -35 L0 0 L8 -35Z',grad(-8,-3,7,-2,'e7994e','fff5c5','b75927'))
    path('M-3 -13 L0 1 L3 -13Z','351821')
    rect(-8.32,-275,16.63,18,'f0c876',1,2);ln(-5,-252,-5,-36,'ffce64',.91,1.13)
    push(0,-107,1,2);drawingFingers(t,force);pop()
    pop()
def drawing(t,fold=0,finish=False):
    rect(-10,-10,562,990,grad(0,37,270,900,'100e17','6f4029','24171a'))
    for i in range(22):
        x=i*31
        ln(x,0,x-32,960,'1b161a',.69,1.94);ln(x-3,1,x-35,962,'ffc369',.24,1.21)
    for i in range(27):
        x=(i*97)%460;y=87+(i*317)%840
        crayon(x,y,x+16+14*sin(i),y+51,'361a18',.8,.41)
    glow(81,190,245,'ff9c38',.36)
    for j in range(3):
        push(429+j*29,223-j*25,1,29-22*j)
        rect(-8,-44,16,160,['c35c2b','236974','533029'][j],1,2);poly([(-8,-44),(8,-44),(0,-78)],'edbf7e')
        ln(0,-78,1,-66,'443023',.89,3);pop()
    push(265-61*fold,470+6*sin(t*1.63),1.11,-8+8*fold)
    if not finish:
        flatFold(t,0,0)
        crayonMark(t)
    else:
        # 右手固定纸角，左手将折页顺着旧折痕往里推，回身抽走手掌。
        sheetHand(t,196,116,.8,1,0,.65,False,True)
        flatFold(t,fold)
        sheetHand(t,196,116,.8,1,1,.65)
        edge=paperEdge(fold)
        q=E(-.18,.8,t);r=E(4.72,6.16,t)
        xx=edge+11-160*(1-q)-108*r
        yy=88-68*sin(fold*pi)+119*(1-q)+115*r
        push(xx+5,yy+7,.85,38)
        ov(-4,8,49,67,'6a281a',.24);pop()
        palmDown(t,xx,yy,.86,37+17*sin(pi*fold),-1,.06+.28*sin(fold*pi))
    pop()
def sister(t,x,y,k,joy,f,lower,carry=1):
    d=max(0,lower)
    bigSister(t,x,y,k,.85*joy,lower,L(2.7*sin(t*.81),-1.4,E(.1,.63,d)),0,2.22*flash(t,34.51,.65))
    push(x,y+2.1*cos(t*2.37),k)
    xx=-5-22*f;yy=202+82*d-24*joy+2.5*cos(t*2.22)
    ang=-5+8*d+2.22*sin(t*.92);scale=.608
    for side in (-1,1):
        push();c.scale(side,1)
        xg=196 if side>0 else paperEdge(f)
        X=side*(xx+scale*(xg*cos(radians(ang))-91*sin(radians(ang))))
        Y=yy+scale*(xg*sin(radians(ang))+91*cos(radians(ang)))
        ex=118+11*joy-13*d;ey=237+68*d
        for off,w,col0 in [(0,46,'55151d'),(0,43,'9a2c20'),(-3,31,'b93e20'),(-9,9,'cc562d')]:
            stroke(79+off,137,112+off,167,ex+off,ey-33,ex+off,ey,col0,1,w)
            stroke(ex+off,ey,ex+off+4,ey+17,X+8+off,Y+56,X+6+off,Y+31,col0,1,w*.87)
        pop()
    push(xx,yy,scale,ang)
    for i in (0,1):
        if i and carry:flatFold(t,f)
        for side in (-1,1):
            sheetHand(t,196 if side==1 else paperEdge(f),91,.98,side,i,.54+.34*sin(t*2.71))
    pop();pop()
def chime(t):
    u=E(.05,5.78,t)
    cam(305,298+24*u,1.73-.16*u);board(t,2)
    glow(395,304,218,'fffbbb',.34);pop()
    push(234,168,1,9*sin(2.07*t))
    ln(0,-290,0,155,'622720',1,4.24)
    ln(1,-198,1,147,'df975e',1,1.08)
    ov(0,154,18,18,'704126');ov(0,154,12,12,'d79744')
    path('M-11 161 C-76 180 -62 228 -84 253 Q-13 279 81 253 C57 224 74 179 12 161 Z',grad(-85,212,77,191,'66321c','d3984b','ffde72','975022'))
    path('M-64 214 Q-16 233 64 214 M-48 182 Q-14 203 46 182','70381d',.79,3)
    ov(0,253,84,13,'5d2917');ov(0,253,69,8,'34181a')
    path('M-69 230 Q-34 246 68 231 M-48 183 Q-12 201 44 184','ffdd87',.77,1.42)
    for j in range(-3,4):stitch(17*j,218-1.19*j*j,.56,19*j,'ffdf7f',.97)
    sheen(-32,198,1.19+sin(t*2)*.16,-7,.8)
    push(0,250,1,-14*cos(3.46*t))
    ln(0,0,0,76,'a43a19',1,3)
    ov(0,34,11,12,'ecb45b')
    push(0,75,1,-8+12*cos(4.37*t))
    rect(-23,0,46,172,grad(-15,0,22,140,'fff9ce','e8c382','efc98c'),1,2)
    leaf(1,118,.89,0,.3,False)
    pop();pop();pop()
    for i in range(10):
        x=(67*i+58*t+63*sin(t*2+i))%680-60;y=(87*i+91*t)%1096-64
        leaf(x,y,.6+i%3*.19,76*sin(t+i),3*t+i,False)
    dust(t,123,.67)
