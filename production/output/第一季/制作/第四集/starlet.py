# 纸上身 04 · 乖。仅两句话。纸上的手终于碰到那只鸟。
def birdwindow(t):
    board(t,0,.29)
    push(270,453)
    for r,q in [(240,'20141c'),(236,'bd6b30'),(232,'683222'),(225,'421f1a'),(221,'edba6b'),(219,'985425')]:
        ov(0,0,r,r,q)
    c.save();c.clipPath(s.Path().addCircle(0,0,216),doAntiAlias=True)
    rect(-224,-224,452,451,grad(-209,-117,221,103,'844326','e7a24a','f5c476','df9445','814125'))
    glow(21,-11,254,'fff9c7',.64+.083*sin(3*t))
    for j in range(9):ln(-219,-203+53*j,219,-203+53*j,'813d1d',.092,1)
    for j in range(9):ln(-203+53*j,-220,-203+53*j,220,'813d1d',.09,1)
    for j in range(34):
        yy=(j*763)%418-210;xx=(j*141)%371-204
        ln(xx,yy,xx+17+12*cos(j),yy+.9*sin(j),'76441f',.18,.74)
    rect(-246,74,520,187,'2c1720')
    ln(-243,72,234,72,'532325',1,2.94)
    c.translate(-270,-453)
    z=t-52.58
    u=E(0,5.62,z)
    # A brief impossible departure from the shop floor: the child's hand shadow remains.
    v=E(.74,4.12,z)
    w=E(4.16,5.06,z)
    p=s.Paint(Alphaf=.92);p.setColorFilter(s.ColorFilters.Blend(col('291526'),s.BlendMode.kSrcIn))
    c.saveLayer(None,p)
    birdToy(t,352,485,.7,0,.14+.56*w*(.57-.47*cos(5.07*z)),0,True)
    fullHand(t,128+36*v,540-15*v-.4*w,.94,66+1.48*v,1,0,.06,.16,.61)
    pop();pop()
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M180 141 L180 167 L149 167 L149 193 L122 193 M-180 -141 L-180 -167 L-149 -167 L-149 -193 L-122 -193','ffce73',.91,1.41)
        pop()
    pop()
    counter4(t,738)
    birdToy(t,389,785,.71,0,.04,0,False,.08)
def reach4(t,p,flex=0,hesitate=0):
    board(t,0,.43)
    counter4(t,452)
    birdToy(t,391,522,.89,-87,.14+.093*cos(2.34*t),1.16*sin(t*2.14),False,.41+.43*cos(4.2*t),True)
    x=135-363*(1-p)-7.1*hesitate
    y=572+46*(1-p)+5*flex+1.46*cos(3.14*t)
    a=68+8*(1-p)+2.52*flex+.68*sin(3*t)
    u=sat(.04+.78*flex+.12*(1-p))
    h=sat(.58-.35*flex+.04*sin(2.09*t))
    if p>.03:
        paintsh=s.Paint(Alphaf=.27)
        paintsh.setColorFilter(s.ColorFilters.Blend(col('271018'),s.BlendMode.kSrcIn))
        c.saveLayer(None,paintsh)
        fullHand(t,x+17,y+41,1.21,a,1,0,u,.08,h)
        pop()
        fullHand(t,x,y,1.22,a,1,0,u,.08,h)
def reward4(t,at,ret):
    # 手指和纸星共用触点。贴紧后，手先松再离开。
    x=12+218*(1-at);y=158-64*(1-at)
    q=E(0,1,ret)
    ang=-74+8*(1-at)+14*q
    scale=.949
    dx=(-36.9*cos(radians(ang))+126*sin(radians(ang)))*scale
    dy=(-36.9*sin(radians(ang))-126*cos(radians(ang)))*scale
    a=at
    starpaper(x,y,28,-8+18*(1-at),.33+.64*flash(t,32.77,.52))
    if q<1:
        px=x+6-dx+216*q;py=y+4-dy+61*q
        hand4(t,px+.9,py+3,scale,ang,1,.05,.036,.91,True,True)
        fullHand(t,px,py,scale,ang,1,3,.058+.09*q,.06,.92-.26*q)
def awardScene(t,z):
    u=E(.19,2.14,z);v=E(2.97,4.49,z)
    cam(282,540,1.65+.34*E(0,4.49,z))
    board(t,0,.45)
    push(261,259,1.79,1.5)
    path('M-79 224 L-87 429 L-6 429 L0 293 L8 429 L88 429 L79 211Z',grad(-78,272,77,273,'121826','29364a','151c2b','314054','181928'))
    for d in (-1,1):jacket4(t,0,d)
    torso(t,False)
    cherub(t,False,dy=4.3,nod=u,hurt=.21,bl=blip(z,1.1,3.78))
    reward4(t,u,v);pop();pop()
def zhao(t,x,y,k,st=0,angle=0,turn=0,**kwargs):
    sleevePortrait(t,x,y,k,0,angle=angle,turn=turn,**kwargs)
    if st:
        push(x,y+2.7*sin(t*2.34),k,turn)
        starpaper(12,158,28,-8,.29+.34*(1+sin(t*3.1)));pop()
def posterA():
    board(6.13,0,.22)
    glow(58,478,213,'ffb43e',.26)
    zhao(5.65,264,463,1.32,1,5.8,0,dx=3.21,dy=3.97,hurt=.16,bend=True)
    counter4(1.8,710)
    birdToy(5.69,378,756,.822,16,.32,1,False,.94)
    ribbon4((118,699),(119,724),(156,731),34,29,kidCloth(0),'36202a')
    fullHand(4,158,723,.737,108,1,0,.09,.11,.6,0)
    glow(295,661,81,'ffbf46',.26)
def visitA(t):
    if t<5:
        p=E(.45,3.56,t)
        floatcam(t,0,5,270,480,1.016,275,472,1.15)
        board(t,0,.12);counter4(t,455)
        x=464-194*p
        birdToy(t,x,522,1.21,-352*p,.18+(.44-.39*cos(p*13))*(1-.72*p),1.5*sin(p*13),False,.79)
        pop();showTitle(t,0)
    elif t<9.7:
        z=t-5;u=E(.1,1.6,z);v=E(1.72,3.5,z)
        board(t,0,.28)
        zhao(t,275-15*u,451+16*v,1.81+.26*u,angle=-5+11*u,dx=-5+9*E(.1,.79,z),dy=-2+6*u,joy=.08+.41*v,op=.07+.44*flash(z,2.7,1.09),bl=blip(z,.41,3.56))
        glow(81,599,218,'ffc374',.19)
    elif t<13.43:
        z=t-9.7
        floatcam(z,0,3.73,308,520,1.86,195,467,2.07,-3,.7)
        board(t,0,.52);counter4(t,494)
        p=E(.22,2.77,z)
        birdToy(t,274-32*p,540,1.36,-55*p,.51-.47*cos(8.55*z)*E(3.69,1.66,z),2.59*sin(z*8),False,flash(z,2.91,.43))
        pop()
    elif t<18.56:
        z=t-13.43
        floatcam(z,0,5.13,270,480,1.03,267,472,1.44)
        reach4(t,E(.31,3.74,z),.057*flash(z,2.4,.32),flash(z,4.41,.36));pop()
    elif t<21.66:
        z=t-18.56
        u=E(.09,2.91,z)
        board(t,0,.55)
        family(t,2,282-22*u,393+21*u,2.09,-6-5*u,.38*flash(z,1.17,.44),False,0,-1)
        rect(0,0,540,960,grad(0,240,0,698,('090e22',.52),('0b1224',.06),('0d101e',.13)))
        call('“阿照。”',z,.51,2.28)
    elif t<26.1:
        z=t-21.66
        floatcam(z,0,4.44,267,472,1.44,271,485,1.09)
        reach4(t,1-E(1.36,4.12,z),E(.47,2.1,z),E(.19,1.34,z));pop()
    elif t<30.2:
        z=t-26.1;u=E(.1,1.2,z);v=E(1.47,3.86,z)
        board(t,0,.39)
        zhao(t,277,448-19*v,2.21-.43*v,angle=3.31-10.17*u+5.92*v,dx=3.4-7*u+4*v,dy=3.1-7.3*u+3.71*v,hurt=.26-.17*v,joy=.24*v,op=.025,bl=blip(z,1.21,2.97))
    elif t<34.84:
        awardScene(t,t-30.2)
    elif t<39.4:
        z=t-34.84;u=E(.36,2.39,z);v=E(2.58,4.35,z)
        board(t,0,.24)
        zhao(t,274,426-21*u+25*v,1.65+.18*u,1,angle=5-10*u+6*v,dx=1.1-4*u+5*v,dy=4.4-8*u+8*v,joy=.08+.53*u-.62*v,hurt=.27*v,bl=blip(z,1.23,3.28),op=.29*flash(z,2.7,.7))
        glow(294,684,118,'ffb533',.21+.18*u)
        call('“真乖。”',z,.37,2.9)
    elif t<42.38:
        z=t-39.4;u=E(0,2.87,z)
        cam(267-27*u,516-36*u,1.44+.43*u)
        board(t,0,.42);counter4(t,450)
        birdToy(t,324-59*u,520,1.28,-106*u,.12+.69*flash(z,1.03,.39)+.26*flash(z,1.79,.23),2*sin(z*7),False,.79)
        pop()
    elif t<47.64:
        z=t-42.38
        scratch=E(.036,2.14,z)*E(4.99,2.78,z)
        floatcam(z,0,5.26,270,480,1.15,269,502,1.34)
        reach4(t,.924*scratch,.63*E(2.26,3.26,z),1.09);pop()
    elif t<52.58:
        z=t-47.64;u=E(.16,1.87,z);v=E(2.26,4.05,z)
        board(t,0,.53)
        zhao(t,268,409,1.76+.08*v,1,angle=2.32-3.51*v,dx=3.09-3.56*u+5.1*v,dy=2.93+1.78*u-2.4*v,hurt=.18+.38*u,bl=blip(z,.89,3.41),shut=.11*u,nod=u,bend=True)
        # 右手贴住那颗星，指尖慢慢松开。
        x=139+87*u;y=974-218*u+2*sin(t*1.65)
        ribbon4((89,803+13*v),(118+24*u,918-79*u),(x,y),47,39,kidCloth(False),'321820')
        fullHand(t,x,y,1.01,146-111*u,1,0,.31*(1-v),.01,0,0)
        glow(303,686,106,'ffc236',.23+.28*v)
    elif t<60:
        z=t-52.58
        floatcam(z,0,7.42,270,480,1.027,270,460,1.303)
        birdwindow(t);pop()
    else:endcard(t-60,0)
    finish4(t,0)
