# 向右的侧脸，父亲沿用眼镜和偏分，阿衡保留发旋。二人靠近伤口时嘴形收拢。
def sideFace4(t,x,y,k,tilt,adult=False,blink=1,blow=0,grin=0,look=0):
    push(x,y,k,tilt)
    hair=grad(-51,-81,47,40,'50332c','2c2026','121423','24161e')
    if adult:
        profile='M-72 -11 Q-55 -90 39 -79 Q76 -65 72 -7 L84 13 L74 16 L75 28 L71 31 Q76 39 71 45 Q69 72 53 75 L30 76 L-7 95 L-58 64Z'
        lock='M-56 66 Q-95 36 -95 2 L-103 9 Q-95 -14 -100 -52 L-111 -49 Q-90 -83 -44 -96 L-66 -104 Q-2 -132 45 -109 L84 -110 L73 -99 Q91 -87 95 -63 L85 -67 Q93 -51 87 -39 Q69 -45 61 -66 Q61 -48 49 -42 L40 -59 Q36 -38 6 -31 L-6 5 L-12 7 L-17 4 L-34 38Z'
    else:
        profile='M-71 -22 Q-41 -91 39 -78 Q80 -66 81 -6 L89 12 L83 16 Q96 35 79 55 Q68 79 39 85 Q-35 91 -66 47Z'
        lock='M-54 67 Q-94 58 -103 25 L-91 27 L-108 -4 L-98 -2 Q-106 -35 -90 -66 L-103 -67 Q-79 -97 -43 -100 L-59 -111 Q-34 -119 -9 -114 Q-19 -131 -31 -134 Q-6 -139 8 -117 Q55 -119 72 -88 L89 -87 L84 -78 Q100 -66 95 -47 L78 -55 L84 -35 Q64 -40 53 -58 Q58 -41 36 -26 L39 -43 L8 -28 L-2 6 L-9 -4 L-29 49Z'
    strokeFill(profile,grad(-59,-68,48,85,'ab573f','fab575','ffc286','d97845'),'652a23',1.5)
    glow(42,12,71,'ffe2a1',.38);glow(44,33,36,'df543c',.31 if adult else .5)
    if not adult:path('M82 20 Q92 44 65 66','fff0bf',.8,1.53)
    else:path('M74 29 Q79 64 47 74 M73 -5 L83 12 L75 15','ffe5a8',.91,1.62)
    strokeFill(lock,hair,'291a25',1.34)
    c.save();c.clipPath(shape(lock),doAntiAlias=True)
    path('M-81 -53 Q-46 -95 24 -87 L16 -83 Q-13 -84 -42 -67 L-35 -76Z','ae6748',.28)
    for j in range(14):
        v=-23+j*4
        stroke(v,-113+sin(j*34)*5,v*1.1-21,-113+j*4,-105+13*j,-98+4*j,-98+j*14,-24+sin(j)*11,'d6925e',.34,.97)
    path('M-88 -49 Q-66 -108 11 -110 M-79 -69 Q-42 -114 48 -94','faaa5d',.85,1.51)
    pop()
    ov(-15,14,16.14,21,'ac5436');ov(-14,13,15.7,20,grad(-26,-1,1,17,'ffcb8c','ef985c','db7644'))
    path('M-21 19 Q-28 3 -18 3 Q-9 2 -8 16 Q-17 8 -15 22','994425',.79,1.71)
    push(51,6,.9 if adult else 1.13)
    c.scale(.78,1)
    jointEye(.94,0,0,blink,3.5,look,grin*.64,1)
    pop()
    if adult:
        path('M-11 -6 L45 2 M68 2 L83 1','2a1b23',1,2.4)
        ov(58,7,16,24,'ffe6bb',.13);ov(58,7,16,24,'261b21',1,2.33)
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
def runner(t,x,y,scale,ph,f=0):
    # 支撑期鞋底锁在石面，摆动期屈膝，腾空后重心落至膝盖和掌根。
    push(x,y,scale)
    ov(11+56*f,5,124+105*f,11.5,'1d1020',.36)
    v=f
    h=-164+7*cos(4*pi*ph)
    hip=(0,L(h,-101,v))
    lean=L(12+2*cos(4*pi*ph),55,v)
    sn=sin(radians(lean));cs=cos(radians(lean))
    def anchor(z):return (z*sn,hip[1]-z*cs)
    def pair(x1,x2):return tuple(L(a,b,v) for a,b in zip(x1,x2))
    def leg(far):
        q=(ph+.5*far)%1
        lift=sin(pi*sat((q-.41)/.59))
        a=1-E(.41,1,q)
        U=54-108*q/.41 if q<=.41 else -54+108*(1-a)-23*lift
        A=(U,-21-57*lift)
        z=hypot(A[0],A[1]-h)
        b=sqrt(max(0,86**2-(z/2)**2))
        K=(U/2+(A[1]-h)*b/z,(A[1]+h)/2-U*b/z)
        K=pair(K,(-51,-49) if far else (59,-24))
        A=pair(A,(-132,-67) if far else (-28,-62))
        u,w=K;p,r=A
        pitch=L(31*lift,113 if far else 123,v)
        r=min(r,-.88*(74*sin(radians(pitch))+20*abs(cos(radians(pitch))))+.61)
        A=(p,r)
        palette=['8a4431','ce8351','e19861','99503a'] if far else ['aa5437','eca269','ffca80','dd8452','a34b30']
        ribbon4(K,((u+p)/2+2,(w+r)/2),A,22,14,palette,'642a27',1.31)
        ov(u,w,22,21,grad(u-21,w-11,u+19,w+18,*palette))
        glow(u+5,w-8,20,'fc9451',.54)
        if f>.87 and not far:crescent4(u+8,w+3,.64,False,37)
        pts=(L(u,p,.68),L(w,r,.68))
        ribbon4(pts,((p+pts[0])/2,(r+pts[1])/2),A,16,14,('9f7246','f4cc92','efd196','ae875a'),'552627',.98)
        shoe(p,r,.88,pitch,False,far)
        # The short trouser cuff rotates with the femur.
        ang=degrees(atan2(hip[0]-u,w-hip[1]))
        push(0,hip[1],1,ang)
        strokeFill('M-32 -20 L33 -21 L32 60 L-29 62Z',grad(-31,0,33,0,'131a28','33455a','182639'),'191425',1.3)
        rect(-33,50,69,15,grad(-31,0,33,0,'243344','416275','2b394d'),1,2)
        ln(-31,62,33,62,'e6c082',.81,1.3);pop()
    def arm(far):
        h1=anchor(111)
        q=2*pi*(ph+.5*far)
        deg=8+61*sin(q-.4)-47*far*(1-abs(sin(q-.4)))**1.5
        el=(h1[0]+73*sin(radians(deg-24)),h1[1]+73*cos(radians(deg-24)))
        fore=deg+72
        wrist=(el[0]+58*sin(radians(fore)),el[1]+58*cos(radians(fore)))
        el=pair(el,(136,-111) if far else (97,-88))
        wrist=pair(wrist,(191,-24+3.1*flash(t,11.64,.09)) if far else (135,-15-6*flash(t,11.61,.11)))
        palette=kidCloth(1) if not far else ('7a422f','b56c31','b77036','73372a')
        ribbon4(h1,((el[0]+h1[0])/2-12,(el[1]+h1[1])/2),el,24,21,palette,'642721')
        ribbon4(el,((el[0]+wrist[0])/2,(el[1]+wrist[1])/2),wrist,22,16,palette,'612820')
        a=L(180-fore,100,v)
        push(*wrist);c.scale(1,1-.49*v)
        fullHand(t,0,0,.40,a,1 if not far else -1,1,.9*(1-v),.04,0,0);pop()
    leg(True);arm(True);leg(False)
    push(0,hip[1],1,lean)
    c.scale(.76,.86);c.translate(0,-247)
    torso(t,True)
    rect(-49,8,63,89,grad(-20,53,15,101,'96432e','ea935f'),1,18)
    pop()
    arm(False)
    u,w=anchor(217)
    sideFace4(t,u,w,.978,4+19*v-14*E(12.18,12.93,t),False,max((1-v)*blip(t,6.35,9.4),.81*E(12.32,12.87,t)),0,.64-1.59*E(0,.34,f),3*f)
    pop()
def runview(t,e):
    if t<5:
        floatcam(t,0,5,270,480,1.01,270,536,1.16)
        board(t,e,.11)
        u=E(.49,4.46,t)
        ball(t,292+94*u,578+141*u,12+38*u,55+513*u,41*abs(sin(3*pi*u))*(1-u))
        pop();showTitle(t,e)
    elif t<7.42:
        z=t-5;u=z/3.25
        board(t,e,.14)
        ph=(z/.753+.16)%1
        x=-142+847*u
        ball(t,x+224-48*u,765,44,x*1.36,10*abs(sin(z*6.24)))
        runner(t,x,763,.755,ph)
    elif t<10.6:
        z=t-7.42;u=z/3.18
        cam(255,777,3.46+.21*u)
        push(116-804*u,-908,2.26)
        board(t,e,.14);pop()
        x=216+27*u
        brick(1138-804*u,765,.74)
        runner(t,x,763,.755,((t-5)/.753+.16)%1)
        pop()
    elif t<12.91:
        z=t-10.6
        f=E(.26,1.18,z)-.043*flash(z,1.32,.082)-.035*E(1.67,2.29,z)
        hit=flash(z,1.16,.088)
        cam(264+16*f+3*hit,582-6*hit,1.36-.115*f,1.1*hit)
        board(t,e,.07)
        brick(267,764,.77)
        runner(t,134+64*E(0,1.22,z),763,.941,(.09+.49*min(z,.32)),f)
        for j in range(12):
            d=sat((z-1.03-.01*j)/.76)
            if 0<d<1:ov(271+(-1)**j*d*(13+12*j),761-(15+3*j)*sin(d*pi),1.5+j%2,1.24,'f2bf79',.86*(1-d))
        pop()
    elif t<15.62:
        z=t-12.91;u=E(0,2.71,z)
        cam(297,681,2.16)
        board(t,e,.05)
        ball(t,172+199*u,760,46,233*u,72*(1-u)*abs(sin(4.73*z)))
        pop()
