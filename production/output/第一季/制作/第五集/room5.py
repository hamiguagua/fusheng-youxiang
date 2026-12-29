# 青帐和枕头。风引起的涟漪会掠过被面，月影沿水流散开。
def quietMoon(t,night=.81):
    board(t,0,.15)
    glow(379,209,125,'ffedbd',.21+.038*cos(.77*t))
    for j in range(15):
        x=371+12*sin(18.01*j)
        y=430+j*2.39
        ln(x-3.4,y,x+3.7+3*sin(3*t+j),y,'ffd886',.57+.36*cos(2*t+j),.83)
    for x,y in [(172,229),(260,244),(241,275),(146,323),(225,225)]:
        star(x,y,1.08,.44*flash((t+x)%4.6,2.1,.25))
    glow(354,676,195,'65a4c6',.133+.04*cos(1.24*t))
def pillow5(t,x,y,k,boy=0):
    push(x,y,k,-6 if not boy else 7)
    st='M-175 -64 Q-192 -111 -134 -101 Q-16 -119 96 -98 Q154 -117 176 -95 Q159 -69 172 -12 L166 83 Q194 127 136 101 Q8 125 -121 98 Q-179 125 -175 89 Q-161 50 -175 -64Z'
    edgeShade(st,5,14,.42)
    strokeFill(st,grad(-156,-81,173,85,'784936','ba8251','f1cd8a','f2d399','ad7046'),'502b2d',1.79)
    c.save();c.clipPath(shape(st),doAntiAlias=True)
    for j in [-1,1]:
        push();c.scale(j,1)
        path('M123 -138 L131 120 L183 126 L199 -107Z',grad(124,-37,185,53,*(['31485c','48777c','223b4b'] if boy else ['76232a','b6492e','5a2227'])))
        path('M123 -108 L131 107 M128 -109 L136 109 M163 -97 Q155 -54 162 88','ffcd80',.89,1.43)
        path('M163 -83 L194 -103 L172 -61 M160 76 L188 45 L171 72 M-37 72 L113 49 L72 69Z','3b1e20',.22)
        for i in range(6):stitch(143+i,-83+32*i,.62,12*i,'ffd28b')
        for h in range(23):
            y1=-96+8.86*h;ln(116+3*sin(h),y1,117+3*sin(h),y1+2.9,'945332',.74,.91)
        pop()
    path('M-146 -76 Q-118 -60 -54 -62 Q-84 -59 -96 -48Z M-154 88 Q-122 63 -61 64 L-110 76 M146 61 Q86 30 42 60 L93 53Z','703025',.19)
    path('M-149 -92 Q-101 -90 -38 -99 M-134 80 Q-41 98 25 96 M130 93 L164 85','fff0b2',.65,1.17)
    pop();pop()
def quilt5(t,x,y,k,blue=False):
    push(x,y+2.4*sin(t*1.87),k,-5 if blue else 6)
    pal=('182a45','284d69','3f7485','18314e') if blue else ('41212d','852936','b24131','62202b')
    st='M-284 26 Q-245 -31 -164 1 Q-108 -26 -36 -11 Q31 -23 109 -8 Q201 -39 252 11 C279 27 310 149 316 420 L-346 455Z'
    edgeShade(st,-2,-6,.34)
    strokeFill(st,grad(-218,52,247,83,*pal),'231825',1.5)
    c.save();c.clipPath(shape(st),doAntiAlias=True)
    path('M-310 39 Q-93 -26 108 27 L266 9 L264 -65 L-323 -64Z','231723',.29)
    for j in range(6):
        for i in range(9):
            u=i*64-253+(j%2)*27;v=j*54+41+7*sin(i*.94)
            if blue:
                path0=s.Path().moveTo(u-12,v+4).lineTo(u-3,v-6).lineTo(u+3,v+1).lineTo(u+7,v-4).lineTo(u+13,v+4)
                c.drawPath(path0,paint('ead8a7',.51,1.51))
            else:
                stitch(u,v,.66+.18*sin(j),29*i,'f2a857',.7)
                push(u,v,.93,37*i);ov(1,0,15.3,15.3,'ffd58d',.31,.71);pop()
    path('M-257 8 Q-245 207 -125 243 Q-182 177 -145 119 M144 17 Q183 111 127 199 L213 160 L269 185 L227 43 M-62 14 Q-80 55 -107 108 Q-22 62 27 53 L-39 59Z','0c1a31',.24)
    path('M-221 14 Q-194 116 -139 144 M-95 116 Q-71 64 17 56 M148 58 Q196 139 157 198','ffe19d',.19,2.9)
    path('M-282 38 Q-204 19 -158 34 Q-105 4 -23 21 Q32 9 128 24 Q204 1 260 26 L263 -42 L-265 -49Z',grad(-223,7,222,-4,'8a543a','e6ab65','eacd8a','c69354','74432b'))
    path('M-275 30 Q-218 8 -160 25 Q-100 -6 -22 13 Q31 -2 126 16 Q202 -7 258 19','fff0b2',.99,1.35)
    for i in range(57):
        x0=-263+9.1*i;y0=4+6*cos(.03*x0)+2*cos(.057*x0)
        ln(x0,y0,x0+4,y0+.1,'7a3822',.75,1.07)
    pop();pop()
def sleep5(t,x,y,k,boy=False,shut=1,relax=0):
    push(x,y,k)
    pillow5(t,0,14,1,boy)
    push(6+1.52*sin(t*1.83),-3+2.2*sin(1.83*t),.987,(12 if boy else -13)+.66*cos(t*1.78))
    ov(2,12,112,101,'37202b',.39)
    cherub(t,boy,dx=-2,dy=4,joy=.025*relax,hurt=.11*(1-relax),shut=shut,op=.024+.024*cos(t*1.82),angle=2*relax)
    pop()
    quilt5(t,-8,89,1.14,boy)
    glow(-82,4,151,'ffbd73',.09 if boy else .06)
    pop()
def sideTable(t,x,y,k=1):
    push(x,y,k)
    rect(-111,9,213,414,grad(-109,20,106,50,'211722','613121','331b21','221722'),1,4)
    rect(-110,9,224,30,grad(0,8,0,31,'522425','ac6234','321922'),1,3)
    path('M-96 54 L95 54 L95 197 L-96 197Z M-90 60 L89 60 L89 191 L-90 191Z','9b603c',.64,1.44)
    path('M-84 87 L-84 63 L-58 64 M77 85 L77 66 L57 66','efad61',.74,1.51)
    ov(6,88,16,14,'2e151b')
    polishButton(5,84,12.1,1)
    ov(6,100,12,14,'dea352',.84,2.6)
    path('M-136 1 L-98 -42 L90 -42 L135 1Z',grad(-112,-16,136,-13,'442128','744027','975832','3e2125'))
    rect(-136,0,271,16,grad(0,0,0,16,'e29f55','754125','341a23'),1,2)
    for j in range(7):ln(-97+j*4,-3-5*j,69+24*sin(j),-4-5*j,'ffd081',.31,.72)
    ln(-134,4,131,4,'ffcf7e',.68,.82)
    pop()
def runoff5(t,u,k):
    # 水线从瓶口翻过肩，再分流落到床沿。
    if u<=0:return
    for j in (-1,1):
        push();c.scale(j,1)
        p=s.Path().moveTo(28,-97).cubicTo(36,-96,32,-60,48,-53).cubicTo(72,-44,62,23,66,53).quadTo(69,82,98,88).lineTo(129,91).quadTo(143,98,151,224)
        length=s.PathMeasure(p,False);q=s.Path()
        length.getSegment(0,length.getLength()*sat(u*(1.17+.16*j)),q,True)
        c.drawPath(q,paint('68c9d7',.73,6.4+5.11*k))
        c.drawPath(q,paint('91f7f7',.84,2+1.6*k))
        c.drawPath(q,paint('fcfff3',.73,.92))
        for i in range(8):
            z=((t*.83+i*.123)*1.06)%1
            if z>u:continue
            pos=length.getPosTan(z*length.getLength())
            if pos:
                X,Y=pos[0].x(),pos[0].y();ov(X-2.3,Y,1.64,2.78,'eafffa',.72)
        pop()
def current5(t,h,alpha=1,a=1):
    if h>1000:return
    pts=wave5(t,-120,670,h,4.3*a,.31,1.6,30)
    poly(pts+[(690,1160),(-120,1160)],grad(0,h,0,1060,('5fbbcc',.67),('276d91',.85),('17476b',.93),('0c2547',.99)),alpha)
    poly(pts,'d1f8ed',alpha*.95,1.49)
    c.save();c.clipPath(s.Path.Polygon(pts+[(680,1160),(-120,1160)],True),doAntiAlias=True)
    for j in range(18):
        x=270+302*sin(j*9.48)+42*sin(.56*t+j*.6);y=h+1.6+j*17.65
        seq=wave5(t,x-149,x+114,y,5+j*.52,17.4*j,1.57,26.76+j)
        poly(seq,'83dbdd' if j%3 else '123554',(.52-j*.014)*alpha,1.32+1.84*sin(.51*j)**2)
    for j in range(62):
        xx=293+272*sin(58.13*j+t*.228)+10*sin(2*t+j)
        yy=h+((j*117.78+t*12)%334)
        ln(xx,yy,xx+4.8+19*cos(j*24+2.08*t),yy-1.04,'acf5ec',(.38+.26*cos(t*2.02+j))*alpha,.71+j%2*.42)
    # 窗上的月亮在水里的倒影
    glow(380,h+64,146,'88bfc4',.39*alpha)
    for j in range(39):
        y=h+13+6.26*j;x=374+8*sin(j*17+t*.89)+21*sin(j*.72-2*t)
        w=14+13*sin(j*58+1.53*t)
        ln(x-w,y,x+w,y+.65,'ffedb9',(.26+.25*cos(t*1.18+j)+.24*exp(-((j-5)*.26)**2))*alpha,1.77)
    for j in range(4):
        x=(81+144*j+21*sin(j+t*.44))
        rim5(t,x,h+46+39*j,28+10*cos(t*2.05+j),4.25+cos(t+j),.42*alpha)
    pop()
def roomA(t,lev=.13,sleep=1,wet=0,height=1100):
    quietMoon(t)
    sleep5(t,353,537,.981,False,sleep,.42)
    sideTable(t,83,669,.83)
    ov(89,657,59,11,'121729',.68)
    jar5(t,94,578,.94,lev,0,1,.21+wet,.51+.32*cos(t*3.4))
    if wet>0:
        push(94,578,.94)
        runoff5(t,wet,E(0,1,wet));pop()
    tint('0b2144',.18)
    glow(363,577,126,'a7eaff',.15)
    current5(t,height,1,1)
