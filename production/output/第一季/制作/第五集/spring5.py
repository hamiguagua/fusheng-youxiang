# 恰逢春 · 今天不亲。门环的声音在两只小拳头上重现。
grandCoat=('341c26','71352c','895034','6a342b','391d26')
auntCoat=('502026','924027','b76132','a1422d','521d22')
def springAir(t,w=.08):
    board(t,2,w)
    glow(55,234,241,'ffe193',.17+.04*cos(t*2.1))
    bloomwind(t,14,1)
def knocker5(t,x,y,k,z,d):
    push(x,y,k)
    c.scale(d,1)
    bronze=grad(-96,-72,78,70,'593021','f6bd5c','915424','ffd581','763c1c','402528')
    for i in range(8):
        push(0,0,1,45*i)
        path('M-28 -63 Q-8 -83 0 -94 Q9 -77 27 -62 L11 -39 L-17 -42Z',bronze)
        path('M-18 -61 Q0 -74 0 -85 Q1 -77 19 -61','65341d',.84,2)
        ov(0,-68,4,4,'ffd386')
        pop()
    ov(0,0,65,65,bronze)
    ov(0,0,54,53,'643220',.9,2.77)
    ov(0,0,45,45,grad(-40,-32,44,34,'faca63','7f4820','442122'))
    for j in (-1,1):polishButton(j*32,-16,5.17,.34)
    push(0,8,1,z*d)
    c.scale(1,1-.009*abs(z))
    ov(6,76,52,69,'391b0e',.52,13)
    ov(0,68,56,68,'442222',.97,15)
    ov(0,67,56,68,bronze,1,12)
    path('M-47 33 Q-70 102 -18 125 M50 90 Q60 56 36 27','ffe2a0',.88,1.72)
    pop()
    rect(-13,-16,26,44,bronze,1,11)
    polishButton(-2,-7,7,.78);pop()
def opening5(t):
    board(t,2)
    p=E(1.43,4.82,t)
    for d in (-1,1):
        push(270+d*302*p,0)
        c.scale(d*(1-.23*p),1)
        rect(-1,-3,349,985,grad(0,50,340,40,'471f1e','a8462e','67271f','923a23','55211c'))
        for j in range(28):
            x=10.6*j+3*sin(j*34)
            stroke(x,-20,x+12*cos(j),308,x-13*cos(j),703,x+2,993,'ffb660',.07+.056*cos(j*31),.7+j%3)
        for j in range(3):
            u=14+5*j
            path(f'M{u} 979 L{u} 148 L{u+56} 148 L{u+56} 111 L{u+25} 111 L{u+25} 185 L337 185','ffc578',.54,1.84)
        for i in range(3):
            for y in [61,247,682,829]:
                polishButton(63+92*i,y,11.34,.94)
        knocker5(t,119,403,1.08,13*flash(t,.53,.16)-6*flash(t,.81,.13)+14*flash(t,1.12,.12)-4*flash(t,1.47,.16)+7*sin(t*7)*p,1)
        pop()
    if p:glow(270,365,287,'ffedb8',.71*sin(3.14159*p))
    bloomwind(t,11,1);showTitle(t,2)
def kidIdle(t,x,y,k,turn,go,phase,retreat,**face):
    ov(x,y+401*k,117*k,19*k,'543532',.36)
    push(x,y,k)
    kidLegs5(t,False,phase,go)
    push(0,-5*abs(cos(phase))*go+1.4*sin(2.71*t),1,turn)
    arms=[]
    for d in (-1,1):
        elbow=(d*(100+go*8),210+8*d*go*sin(phase))
        wrist=(d*(102-59*retreat),263+17*d*go*sin(phase)-75*retreat)
        ribbon4((64*d,119),(105*d,149),elbow,27,24,kidCloth(0),'441d29')
        arms.append((d,elbow,wrist))
    torso(t,0,.5)
    cherub(t,0,wind=.48,**face)
    for d,elbow,wrist in arms:
        ribbon4(elbow,(d*(104-21*retreat),242-17*retreat),wrist,24,18,kidCloth(0),'431e2a')
        angle=-d*(175-136*retreat)-9*go*sin(phase)
        fullHand(t,*wrist,.431,angle,-d,0,.46+.17*retreat,.15,0,0)
        stitch(*elbow,.34,10,'b9c8b6',.94)
    pop();pop()
def greetingPalm(t,x,y,k,angle,side,spread):
    push(x,y,k,angle);c.scale(side,1)
    shade=('e1975b','ffce8b','ffc682','dc814d')
    # 掌面没有指甲。四指逐节侧分，每个关节留一道浅纹。
    for j in (3,2,1,0):
        a=[-27,-7,13,30][j];b=[-72,-78,-74,-63][j]
        xx=[-43,-11,21,52][j];dx=a+(xx-a)*spread
        h=[53,58,51,40][j]*(.82+.18*spread)
        push(a,b,1,degrees(atan2(dx-a,h)))
        r=[10.1,10.25,9.37,8.3][j]
        rect(-r,-h-r,2*r,h+22,'8a3e28',1,r)
        rect(-r+1.16,-h-r+1.23,2*r-2.23,h+20,grad(-r,-h,r,-h+4,*shade),1,r-1.2)
        for q in [.26,.65]:
            yy=-q*h
            stroke(-r*.66,yy,-2,yy+1.3,3,yy+.1,r*.53,yy-1,'a05232',.76,.91)
        ln(-r+3.2,-h,-r+3.2,-h+9,'fff1b2',.82,1.18);pop()
    q='M-27 8 Q-29 -12 -46 -26 L-66 -49 C-79 -65 -64 -74 -54 -65 L-37 -46 L-37 -72 Q-30 -80 -18 -73 L-12 -79 L2 -77 L7 -73 L21 -73 L27 -63 L39 -64 Q44 -33 35 -22 L28 9Z'
    path(q,grad(-57,-37,42,-42,'ffbd7e','ffd797','f5ab68','d87649'))
    path('M-27 8 Q-29 -12 -46 -26 L-66 -49 C-79 -65 -64 -74 -54 -65 L-37 -46 L-37 -72 M39 -63 Q44 -33 35 -22 L28 9','873928',.98,1.48)
    path('M-40 -48 Q-7 -38 -14 -11 M-33 -59 Q-2 -54 19 -31 M-7 -49 Q11 -48 34 -55 M-54 -38 L-47 -45 M-59 -46 L-53 -51 M-15 -17 Q-11 -16 -8 -9','bc6038',.73,1.41)
    path('M-67 -55 Q-68 -66 -58 -63 M-34 -45 Q-17 -39 -14 -29','fff1ab',.9,1.53)
    pop()
    cuff4(x,y,k,angle,3,0)
def aunt5(t,z,takeBack=False):
    springAir(t,.11)
    if takeBack:
        a=1-E(.13,2.03,z);u=E(.59,2.52,z);h=flash(z,1.18,.31)
    else:
        a=E(.12,2.61,z);u=.31*a;h=gl(z,.38,3.61,.6)*(.63+.34*sin(11*z))
    x=270+6*sin(z*2.35);y=351+35*a+9*flash(z,1.44,.31)
    k=1.42+.174*a
    push(x,y+1.94*sin(t*2.11+2),k,-3.1+7.4*a-1.61*u+1.76*sin(t*1.76+2))
    path('M-142 292 L140 292 L203 670 L-208 679Z',grad(-114,150,122,193,'331e28','bd5527','432628'))
    pop()
    older4(t,2,x,y,k,-3.1+7.4*a-1.61*u,.4*h,down=.82,doze=.71*flash(z,2.97,.12))
    for d in (-1,1):
        shoulder=(x+d*118,y+183)
        elbow=(x+d*(157+15*a),1256-503*a)
        wrist=(x+d*(101+60*a),1141-533*a+10*d)
        ribbon4(shoulder,(x+162*d,597),elbow,56,52,auntCoat,'55222a',1.51)
        ribbon4(elbow,(x+d*(146+34*a),1210-516*a),wrist,50,41,auntCoat,'55212a',1.58)
        stitch(*elbow,1.04,12,'edba7a',.83)
        # 迎面伸手，两只手掌朝内，弧线从腕部延伸到袖口。
        greetingPalm(t,*wrist,.91+.171*a,d*(4+12*a),d,.42+.46*a)
    bloomwind(t,7,1)
    if takeBack:call('“好呀。”',z,.48,2.46)
    else:call('“来，姨姨亲一个。”',z,.38,3.14)
def shy5(t,z):
    springAir(t)
    a=E(.32,2.4,z);b=E(.86,3.01,z)
    floatcam(z,0,4.6,282,502,1.1,308,483,1.22)
    kidIdle(t,235+147*a,463+19*b,.99,1.9+4.6*b,gl(z,.26,2.51,.37),6.28*a,.09+.83*b,dx=-3.6,dy=-3.8+5.26*b,hurt=.12+.32*b,angle=-4+8*b,shut=.31*flash(z,1.12,.52),bl=blip(z,.88,2.93))
    pop()
    # 前景没有碰到她。她往右躲，手也停在她腾出来的地方。
    v=E(.07,1.57,z)-E(2.09,4.29,z)
    fullHand(t,-157+163*v,711-153*v,1.34,52,1,3,.27-.19*v,.65,0,485)
    bloomwind(t,11,1)
def gramDress(t,x,y,k,tilt):
    push(x,y,1,tilt)
    st='M-141 227 L131 227 L226 817 L-216 837Z'
    strokeFill(st,grad(-177,398,168,371,'221d2b','67372e','703a2e','401f23'),'391b25',1.2)
    path('M58 350 Q52 463 108 554 M-70 331 L-155 638','c79252',.39,2.1)
    pop()
def greet5(t,bend=1,offer=1,approach=1,tap=0,joy=.5,say=0,gaze=None,covering=False):
    springAir(t,.09 if not covering else .126)
    X=127+10*bend;Y=221+240*bend
    A=408-23*approach;B=502+3*cos(t*2.06)
    if covering:Y+=10;B+=2
    kg=1.094;ka=.893
    ang=1.4+9.7*bend
    ov(244,874,294,37,'753e28',.31)
    gramDress(t,X,Y,kg,ang)
    older4(t,0,X,Y,kg,ang,.37*say,down=3)
    # 远端手藏在衣褶后。
    push(A,B,ka)
    kidLegs5(t,False)
    ribbon4((67,111),(111,163),(101,268),28,21,kidCloth(0),'442420')
    fullHand(t,101,266,.48,176,-1,0,.43,.13,0,0)
    torso(t,False,.29)
    if gaze is None:gaze=2.74-5.4*joy
    cherub(t,False,dx=-3.76,dy=gaze,hurt=.21*(1-joy),joy=.12+.84*joy,op=.11*joy,wind=.51,angle=-5.2+2.6*joy,bl=blip(t,28.71,31.91,42.23,44.01,57.71,59.14))
    pop()
    # 两拳之间的空隙由孩子消除。先弯肘，再水平伸出，袖口随腕转动。
    near=267;u=offer
    xg=near-94*.563-104*(1-u);yg=636-179*(1-bend)+79*(1-u)+3.1*sin(t*1.72)
    if covering:yg-=3
    eg=(96+23*u,yg+31*u-57*(1-u))
    sg=(X-63,Y+126)
    ribbon4(sg,(sg[0]-36,eg[1]-35),eg,39,31,grandCoat,'42202a',1.4)
    ribbon4(eg,((eg[0]+xg)/2,yg+27), (xg,yg),31,25,grandCoat,'42212b',1.44)
    for j in range(3):stitch(eg[0]-16+24*j,eg[1]-9*sin(j*4),.47,21*j,'ebbf77',.8)
    bumpFist(t,xg,yg,.563,51*(1-u)-2,1,True,.28*tap,False,.1)
    xk=near+94*.426+54*(1-tap)+8*(1-approach);yk=yg+127*(1-tap)+41*(1-approach)+179*(1-bend)-79*(1-u)
    shoulder=(A-52,B+103)
    elbow=(A-63+38*tap,710+18*(1-approach))
    ribbon4(shoulder,(A-88,662),elbow,21,19,kidCloth(0),'3f2025')
    ribbon4(elbow,(elbow[0]-31,(elbow[1]+yk)/2+16),(xk,yk),19,16.4,kidCloth(0),'471f2c')
    stitch(*elbow,.37,28,'eed195',.85)
    bumpFist(t,xk,yk,.426,-87+88*tap,-1,False,.26*tap,False,.28)
    bloomwind(t,9,1)
    glow(52,322,183,'ffcc70',.21)
def grandmaHere(t,z,saying=False):
    springAir(t,.061)
    a=E(.03,2.86,z)
    v=gl(z,.56,2.31,.37)*(.64+.27*sin(z*11.61))
    older4(t,0,244+24*a,402+39*a+6*sin(t*3.53),1.88+.16*a,12-6*a,talk=v*.66,down=3)
    if not saying:
        bumpFist(t,154+21*a,738-53*a,1.13,4-11*a,1,True,.17,True,.11)
    bloomwind(t,18,1)
    call('“是奶奶。”' if saying else '“那……敲敲门？”',z,.26,2.28 if saying else 3.39)
def springFace(t,z,mood):
    springAir(t,.22)
    v=E(.39,2.11,z);f=1 if mood else 0
    y=410+24*(1-f)-26*f*v
    h=gl(z,.61,2.17,.21)*(.38+.23*cos(15*z))
    sleevePortrait(t,273-11*v,y,1.86+.29*v,False,wind=.56,dx=-2.7-.82*v,dy=2.31-5.3*v,angle=5.3-11*v+1.42*sin(z*3),joy=f*(.48+.42*v),hurt=(1-f)*(.42-.32*v),op=h,bl=blip(z,.42,2.59,3.13))
    bloomwind(t,14,1);glow(69,243,160,'ffb44a',.26)
    call('“谁呀？”' if mood else '“今天不亲。”',z,.38,2.91)
def posterC():
    t=57.18
    cam(270,490,1.035)
    greet5(t,1,1,1,1,.95,0,.92,True);pop()
    bloomwind(t,26,1)
def visitC(t):
    if t<5:opening5(t)
    elif t<9.8:
        z=t-5;q=E(.17,4.27,z)
        springAir(t)
        k=.62+.45*q
        kidIdle(t,253+27*q,525-91*q,k,-1.3,gl(z,.12,4.26,.65),q*12.57,.01,joy=.44-.19*q,angle=2.81*sin(z*1.5),dx=-3.16*q,dy=.2-3.91*q,bl=blip(z,.91,2.8,4.17))
        bloomwind(t,16,1)
    elif t<13.7:aunt5(t,t-9.8)
    elif t<18.5:shy5(t,t-13.7)
    elif t<22.45:springFace(t,t-18.5,0)
    elif t<26.6:aunt5(t,t-22.45,True)
    elif t<32.1:
        z=t-26.6;u=E(.37,4.24,z)
        floatcam(z,0,5.5,256,441,1.26,270,476,1.037)
        greet5(t,u,0,0,0,.16+.21*u,gaze=-3.4+2.56*u);pop()
    elif t<35.6:
        z=t-32.1;u=E(.17,2.72,z)
        floatcam(z,0,3.5,199,580,1.79,216,596,2.28)
        greet5(t,1,u,0,0,.31,gaze=3.6);pop()
    elif t<39.9:grandmaHere(t,t-35.6)
    elif t<44.7:
        z=t-39.9;v=E(1.13,3.79,z)
        cam(289,535,1.34-.13*v)
        greet5(t,1,1,v,.45*E(2.59,4.62,z),.22+.57*v,gaze=3.2-5.79*gl(z,.52,3.1,.68));pop()
    elif t<49.96:
        bumpClose(t,t-44.7);bloomwind(t,20,1)
    elif t<53.7:springFace(t,t-49.96,1)
    elif t<56.4:grandmaHere(t,t-53.7,True)
    elif t<60:
        z=t-56.4;v=E(.06,1.06,z);a=.41+.59*v-.39*E(1.34,1.99,z)
        floatcam(z,0,3.6,275,534,1.36,270,480,1.016)
        greet5(t,1,1,1,a,.85+.14*v,gaze=2.4-6.11*E(.91,1.84,z));pop()
        call('“请进。”',z,.62,2.61);bloomwind(t,15,1)
    else:endcard(t-60,2)
    end5(t,2)
