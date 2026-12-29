# 一样的红鸡蛋。手心朝向孩子，外侧四指随壳面由远及近转折，大拇指在内侧托底。
def sleeve02(x,y,k,th,adult=False):
    push(x,y,k,th)
    colr=['4d1d24','a82f22','c74628','7f2427','4d1d24'] if not adult else ['101729','243a48','3f655f','2d4e52','13212e']
    form='M-38 -10 Q-6 2 33 -10 L40 8 L39 27 Q50 36 49 56 Q61 118 74 280 L93 840 L-97 848 L-52 61 Q-56 38 -41 22Z'
    strokeFill(form,grad(-52,61,56,47,*colr),'581723' if not adult else '132234',1.25)
    path('M-40 19 Q-33 46 32 31 Q18 40 -16 42 Q-37 47 -30 89 Q-45 68 -40 19 M34 32 Q56 61 12 120 L29 74Z','131328',.25)
    path('M-43 26 Q-55 45 -48 83 M-34 45 Q-28 39 -13 41 M37 41 Q39 61 22 83','ffbc6b',.45,1.19)
    if not adult:
        for j in range(5):stitch(-21+(17*j)%51,69+42*j,.43,37*j,'f8c172',.63)
    path('M-37 -12 Q-5 -2 34 -13 L36 -4 Q-4 6 -38 -3Z',grad(-35,-11,38,-6,'bb773b','ffde84','b66a35'))
    path('M-40 4 Q-3 16 37 5 M-42 19 Q-7 32 39 20','f7bb68',.91,1.64)
    for i in range(-4,5):
        a=i*8.33;u=17-5*(i/4)**2
        pathq=s.Path().moveTo(a-3,u).lineTo(a,u-3.7).lineTo(a+3,u).lineTo(a,u+3.7).close()
        c.drawPath(pathq,paint('efb860',.86,.89))
    pop()
def curveFinger(t,j,hold=1):
    px,py,sz,rot=[(46,-12,1,-15),(49,7,1.02,-5),(45,26,.944,7),(35,42,.8,16)][j]
    bend=1-hold
    push(px+11*bend,py+3*sin(j*2)*bend,sz,rot+(-23+12*j)*bend+.73*sin(1.8*t+.51*j))
    c.scale(1-.22*bend,1)
    shapes=['M12 9 Q18 -10 1 -12 Q-13 -13 -27 -9 C-39 -6 -39 8 -28 10 Q-17 11 -6 8 L1 11Z',
        'M10 8 Q15 1 11 -6 Q7 -12 -4 -12 L-29 -9 C-44 -8 -44 10 -29 10 L-9 10 Q2 13 10 8Z',
        'M11 7 C15 -4 7 -13 -3 -11 L-26 -10 C-41 -10 -40 9 -27 10 Q-7 11 2 12Z',
        'M14 5 Q13 -10 2 -11 L-18 -9 C-32 -7 -33 7 -21 10 L-5 11 Q8 12 14 5Z']
    sh=shapes[j]
    if hold>.15:edgeShade(sh,-1,2.1,.36*hold)
    strokeFill(sh,grad(-4,-12,-7,11,'fff2b4','ffc07a','f6a562','c05f41'),'8e3625',1.11,.92)
    path('M-9 -8 Q0 -9 6 -6 M-8 -6 L-5 -6','fff0af',.8,.84)
    path('M-8 -5 Q-5 -1 -8 5 M-4 -3 Q-2 0 -4 3','ad4e32',.72,.83)
    nail([-26,-29,-26,-19][j],.08,11.7,13.16,-86,False,.88)
    pop()
def cupping(t,rx,ry,sc,ang,d,hold,z,eggX,eggY,eggK,eggT,above=False):
    h=1-hold
    # the wrist and four fingers move with one palm
    push(rx,ry,sc,ang);c.scale(d,1)
    p='M-42 1 Q-31 -16 -12 -13 L20 -22 Q45 -31 55 -16 C61 1 59 24 51 41 Q42 55 31 61 L30 97 L-25 100 Q-25 70 -37 58 Q-51 41 -48 24Z'
    path(p,grad(-47,7,31,76,'943c2b','ea9156','f8b16d','db794d'))
    path('M49 -19 Q65 5 51 41 Q42 55 31 61 L30 91 M-25 90 Q-24 72 -37 58 Q-51 41 -48 24','833121',.86,1.35)
    path('M-25 63 Q-20 64 -7 66 Q16 72 30 58 L31 81 Q4 76 -22 82Z','a3462f',.49)
    path('M-13 69 Q0 73 15 69 M14 64 L23 59','b85230',.67,1.01)
    sleeve02(3,84,.91,-2.6)
    pop()
    redEgg(eggX,eggY,eggK,eggT)
    push(rx,ry,sc,ang);c.scale(d,1)
    for j in (3,2,1,0):curveFinger(t,j,hold)
    push(-28,53,1,-28*h+1.76*sin(t*1.57))
    thumb='M-3 10 Q-20 -1 -24 -16 Q-29 -35 -20 -49 L-13 -63 Q-4 -75 6 -68 Q13 -64 12 -54 Q12 -46 6 -34 Q8 -27 11 -13 Q14 2 6 9Z'
    if hold>.16:edgeShade(thumb,1.14,2.91,.31*hold)
    path(thumb,grad(-12,-66,-6,10,'ffe1a3','ffb86f','ef9058','cf6d47'))
    path('M-3 10 Q-20 -1 -24 -16 Q-29 -35 -20 -49 L-13 -63 Q-4 -75 6 -68 Q13 -64 12 -54 Q12 -46 6 -34 Q8 -27 11 -13 Q14 -3 9 4','913a29',.92,1.34)
    nail(-2,-56,17.64,18.1,22)
    path('M-17 -43 Q-12 -37 1 -37 M-16 -38 Q-8 -33 -3 -34 M1 -29 Q9 -14 7 -7','a6482a',.65,1.11)
    path('M-21 -41 Q-13 -69 -4 -66 M-22 -36 Q-26 -25 -20 -13','fff2b9',.91,1.47)
    pop();pop()
def held(t,x,y,k,d,theta,grip=1):
    cupping(t,x,y,k,theta,d,grip,0,x,y,k,theta,False)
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
        x=159*sin(a);y=159*cos(a)
        redEgg(x,y,.64+.123*(1+sin(37*j)),13-36*sin(j*4.6),j in (2,8))
    redEgg(6,-76,.83,-18)
    redEgg(4,69,.53,32)
    # Let the hands come in from below the lens before each lift.
    for d in (-1,1):
        u=t-(1.08 if d==-1 else 3.34)
        grip=E(.04,.48,u)
        lift=E(.48,2.17,u)
        xx=d*(59+37*lift);yy=14+208*lift
        h=540*E(.22,-.93,u)
        angle=d*(6-11*lift)+2.4*lift*sin(t*3.2+d)
        size=.85+.21*lift
        ov(xx+6+lift*9,yy+13+lift*8,46*size+lift*6,54*size,'380f1a',.54-.32*lift)
        redEgg(xx,yy,size,angle)
        if u>-.93:
            palmDown(t,xx+d*(.17*h-5*(1-grip)),yy+1.1*h+12*(1-grip),size,angle,d,grip)
    pop()
    glow(367,175,278,'fff997',.27+.11*cos(t*.93))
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
        x=271+d*(136+13*q-22*h)
        y=y0+191-101*q+11*d*(1-h)+6*sin(3*u+d)*(1-h)
        if cover:x=271+d*116;y=y0+143
        size=(1.04 if cover else .85+.097*q)
        theta=d*5+5*sin(t*2+d)*(1-h)
        if not cover:
            x+=d*6*sin(u*1.1)*h
            y+=4.13*sin(1.43*t+d)*h
        held(t,x,y-6,size,d,theta,.972+.022*sin(t*2.4+d))
    cut=777 if cover else 711
    rect(-15,cut,575,390,grad(0,cut,2,978,'cc8037','8b4222','441f23'))
    for j in range(8):
        ln(-10,cut+3+j*36,570,cut+4+j*36,'612518',.87,1.7)
        ln(-10,cut+4+j*36,570,cut+5+j*36,'f3b553',.72,1.1)
    glow(359,cut+51,147,'ffea92',.29)
    if not cover:drifting(t,4,.82)
    glow(29,211,249,'ffce7e',.31)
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
def digit02(points,r,shade=.94,mature=False):
    q=s.Path().moveTo(*points[0])
    q.cubicTo(*(points[1]+points[2]+points[3]))
    a,b=points[3];u,v=points[2]
    for colr,w,dx,dy,op in [('511c16',2*r+2.82,.7,2.4,.22),('702821',2*r+1.93,0,0,.87),('e9995e',2*r,0,0,1),('ffc77c',1.41*r,-1.3,-.75,.87),('ffd89b',.57*r,-2.22,-.84,.64)]:
        push(dx,dy);c.drawPath(q,paint(colr,op,w));pop()
    theta=degrees(atan2(b-v,a-u))+90
    push(a,b,r/9,theta)
    nail(0,.41,11.1,12.21,0,mature,.87*shade)
    path('M-5 11 Q-1 9 6 11 M-4 13 Q-1 12 3 13','aa4831',.67,.93)
    pop()
def palmDown(t,x,y,k,ang,d,hold,adult=False,flatten=0):
    push(x,y,k,ang);c.scale(d,1)
    # Wrist on the lower edge, the egg sits between the thumb and the far fingertips.
    z=hold;op=1-z
    knuckle=[(-8,15),(9,15),(25,22),(38,30)]
    loose=[((-14,1),(-14,-27),(-13,-42)),((9,-7),(9,-35),(9,-51)),((29,3),(30,-28),(29,-43)),((48,15),(50,-3),(51,-21))]
    tight=[((17,10),(21,-15),(34,-23)),((30,14),(39,-11),(46,-9)),((46,19),(49,8),(51,6)),((47,32),(54,29),(53,21))]
    for i in (3,2,1,0):
        a=loose[i];b=tight[i];v=E(.02*i,.93+.018*i,z)
        pts=[(knuckle[i][0]+12*v,knuckle[i][1]+8*v)]
        for n in range(3):
            pts.append((L(a[n][0],b[n][0],v),L(a[n][1],b[n][1],v)))
        digit02(pts,[9.54,9.82,9.1,7.49][i],1,adult)
    push(9*z,7*z)
    p='M-17 14 Q-13 7 -3 11 Q6 4 17 12 Q25 9 33 19 Q43 19 47 29 Q48 43 42 58 Q37 69 38 102 L-16 100 Q-13 79 -30 53 L-36 29 L-24 20Z'
    path(p,grad(-14,44,38,51,'e18954','ffc97f','f0a569','c9633a'))
    path('M46 34 Q48 44 42 58 Q37 69 38 102 M-16 100 Q-13 79 -30 53','8a3221',.95,1.33)
    path('M18 16 Q18 24 15 41 Q21 24 24 19 M28 22 Q31 30 27 43 Q35 31 34 26 M1 18 Q8 30 5 48 Q11 29 6 21','c66736',.33)
    path('M-11 20 Q-14 51 6 63 M38 46 Q34 59 32 73','ffdda1',.69,1.26)
    path('M-16 78 Q2 84 38 79 L39 97 L-16 97Z','943b2a',.4)
    sleeve02(11,93,.91,-3.9,adult)
    pop()
    digit02([(-14+7*z,45+6*z),(-28,39),(-32-13*op,23),(-34-13*op,10-3*op)],10.74,1,adult)
    path('M-25 52 Q-22 59 -7 69 Q0 47 -11 38 Q-20 27 -30 32Z',grad(-28,33,0,63,'f1a065','fcba72','e98f50'))
    path('M-27 33 Q-17 30 -8 46 M-28 50 L-17 65','a24f2e',.54,.89)
    pop()
def posterC():
    compare(6.78,3.91,.76,True)
    c.save()
    # Keep all petals off the face and the hand silhouettes on the release poster.
    c.clipPath(s.Path().addOval(s.Rect.MakeLTRB(65,306,471,765)),s.ClipOp.kDifference,True)
    drifting(3.91,19,.76)
    pop()
    vignette(.79)
def eggCarrier(t,x,y,eggAng,reach,who,side=1):
    # 手伸近时指间仍有空隙。指腹贴住以后才移动蛋，碗沿最后盖住蛋底。
    adult=who==1
    k=1.17 if adult else 1.01
    h=(655 if adult else 737)*pow(1-reach,2.24)
    hand=E(.71,.978,reach)
    if reach>0:
        push(x,y,k,eggAng);c.scale(side,1)
        push(0,-h,1,4*(1-hand))
        # forearm and the far finger, behind the shell
        palm='M-36 -33 Q-44 -43 -38 -62 L-31 -110 L22 -121 L32 -69 Q53 -45 43 -26 L38 -23 Q23 -39 1 -41 L-21 -36Z'
        strokeFill(palm,grad(-32,-87,27,-6,'ca7847','f0a364','da7544','943923'),'6e2920',1.31)
        path('M-23 -65 Q-6 -73 26 -75 M-27 -61 Q-16 -65 1 -65','a04b2c',.66,1.17)
        push(-4,-89,1,(147+14*(356-x)/215 if adult else 157))
        sleeve02(0,0,1.13,5,adult)
        pop()
        # The far side of the little finger is visible only up to the side of the egg.
        digit02([(31,-52),(45,-45),(51+9*(1-hand),-30),(46+9*(1-hand),-7)],6.8,.64,adult)
        pop();pop()
    if 502<y<620:
        ov(x+6,583,37*E(502,560,y),10,'631a1b',.31*E(502,547,y))
    redEgg(x,y,.78,eggAng)
    if reach>0:
        push(x,y,k,eggAng);c.scale(side,1)
        push(0,-h,1,4*(1-hand))
        b=1-hand
        # Back contour of the hand is drawn once so fingers return to a common palm.
        for j in (2,1,0):
            loose=b*(12+3*j)
            ex=[20,31.71,40][j]+loose
            ey=[4,-3,-12][j]+b*2
            p1=[(-4,-54),(7,-55),(17,-56)][j]
            p2=[(9,-50),(26,-47),(42,-46)][j]
            p3=[(19+loose,-21),(35+loose,-19),(45+loose,-25)][j]
            digit02([p1,p2,p3,(ex,ey)],(8.94,8.37,7.48)[j],.84,adult)
        # thumb opposed to the index
        digit02([(-20,-59),(-36-b*5,-42),(-42-b*14,-19),(-28-b*17,5)],11.47,.97,adult)
        bridge='M-33 -74 L19 -85 L29 -66 Q41 -51 44 -43 Q32 -45 32 -38 Q20 -41 15 -36 Q4 -47 -7 -43 Q-20 -42 -24 -36 L-29 -28 Q-36 -29 -39 -37 L-39 -44Z'
        path(bridge,grad(-29,-79,20,-36,'ad5537','e7a260','f4b372','f4ae6b'))
        path('M-36 -64 Q-34 -59 -35 -43 M-28 -49 Q-21 -40 -21 -33 M-16 -43 Q-9 -40 -6 -41 M6 -45 Q10 -43 15 -40 M15 -54 Q21 -49 23 -43 M25 -58 Q34 -52 35 -46','9f492d',.63,.98)
        path('M-32 -67 Q-18 -65 4 -72 M-29 -52 Q-30 -42 -33 -37 M7 -57 L15 -49','ffdfa3',.63,1.33)
        pop();pop()
# 第一次出现过的那张画。折页随掌心转动，纸角留着折过的印子。
def onTheTable(t,v):
    cam(270,454+22*v,1.35-.3*v,3-6*v)
    topTable(t,1)
    push(294-v*38,421,.97+.13*v,-11+14*v)
    z=t-55.83
    fold=E(.51,2.36,z)
    theta=pi*(1-fold)
    w=max(.002,cos(theta))
    edge=-92-104*w
    # The flap is initially tucked to the reverse of the drawing.
    rect(edge+6,-149,197-edge,308,'30101a',.31,2)
    rect(edge+2,-152,196-edge,309,'541820',.22,2)
    c.save();c.clipRect(s.Rect.MakeLTRB(-92,-160,196,157));pictureArt(t,1);pop()
    if fold>.499:
        push(-92,0)
        c.concat(s.Matrix.MakeAll(w,0,0,.075*sin(theta),1,0,-.00077*sin(theta),0,1))
        c.translate(92,0);c.clipRect(s.Rect.MakeLTRB(-197,-156,-92,155));pictureArt(t,1)
        rect(-197,-158,106,316,grad(-194,0,-92,0,('71311d',.15),('ffecbd',.12),('602516',.54)),sin(theta))
        pop()
    rect(-92,-153,21,306,grad(-92,0,-71,0,('742119',.51),('c57d3c',.18),('fffdb8',0)),sin(theta))
    ln(-92,-154,-92,154,'8a5026',.36+.34*sin(theta),1.33)
    ln(-90,-152,-90,153,'fff0b7',.52,.98)
    if fold<.51:rect(-94,-153,3.2,306,'ffd38c',.91)
    # The fingers follow the visible edge, then flatten briefly and retract to frame left.
    start=E(-.41,.49,z);out=E(2.29,3.09,z)
    xx=edge+9-164*(1-start)-151*out
    yy=64+22*sin(theta)+93*(1-start)+104*out
    a=53+2*sin(theta)+10*out
    if out<1:
        push(xx+7,yy+8,.87,a)
        ov(0,13,47,69,'5c1e1d',.14)
        ov(4,25,43,55,'5c1e1e',.15);pop()
        palmDown(t,xx,yy,.86,a,-1,.12+.23*sin(theta))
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
