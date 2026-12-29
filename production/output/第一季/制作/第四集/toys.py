# 余家 · 橱前的一只木燕子。
def counter4(t,y,a=1):
    push(0,y)
    rect(-300,0,1170,911,grad(-124,4,665,173,'331921','784020','a85a30','6f351e','391f20'))
    for j in range(6):
        v=34*j+3.68*j*j
        ln(-250,v,900,v,'3b161a',.9,2.3)
        ln(-250,v+2,900,v+2,'ffad54',.74,.91)
        for i in range(16):
            x=-154+(i*83+193*j)%841;u=v+4+(j*35+i*17)%27
            stroke(x,u,x+36,u-5,x+138,u+4*sin(i*149),x+169,u,'ef995d' if i%3 else '36131b',.22,.74)
    rect(-320,190,1100,645,grad(0,190,9,405,'7b4027','4b221e','24151c'))
    rect(-331,181,1100,26,grad(0,181,0,203,'f5b461','884326','37181b'),1,2)
    path('M-160 212 L733 212 M-121 216 L818 216','b87839',.81,1.4)
    for x in range(-3,10):
        push(x*81,245,1,45)
        rect(-18,-18,36,36,'692c22',1,1)
        path('M-18 -18 L18 -18 L18 18 L-18 18Z M-14 -13 L13 -13 L13 13 L-14 13Z','d07b39',.77,1.43)
        stitch(0,0,.75,52,'e29d55',.82);pop()
    glow(156+40*sin(t*.84),71,235,'ffb653',.22*a)
    pop()
def starpaper(x,y,r,angle=0,light=.5,alpha=1):
    push(x,y,r/32,angle)
    pts=[((33 if j%2==0 else 15)*sin(.2*pi*j),-(33 if j%2==0 else 15)*cos(.2*pi*j)) for j in range(10)]
    glow(.1,-1,56,'ffba22',.54*light*alpha)
    poly([(a+1.7,b+3.1) for a,b in pts],'180b18',.57*alpha)
    poly(pts,grad(-23,-17,25,17,'b2501a','ffe581','efa42d','fff097'),alpha)
    for j,(a,b) in enumerate(pts):
        poly([(0,0),(a,b),pts[(j+1)%10]],'fffcca' if j%2==0 else 'b44714',(.28 if j%2 else .48)*alpha)
    poly(pts+pts[:1],'fff1a2',alpha,.99)
    for a,b in pts[::2]:ln(0,0,a,b,'fff2a3',.89*alpha,.71)
    star(-7.7,-9,1.97,light*alpha)
    pop()
def wing4(deg,far=False,black=False):
    push(-2,-23,.89 if far else 1,deg)
    st='M-31 -9 Q-19 -43 16 -49 L103 -66 Q95 -42 79 -37 L91 -38 Q78 -20 57 -16 L72 -16 Q35 12 5 9 Q-23 11 -31 -9Z'
    if black:
        path(st,'271822')
    else:
        strokeFill(st,grad(-12,-43,28,4,'749b8a' if far else '97c5ad','316c74','1d3b50','162438'),'2b2027',1.56)
        path('M-27 -10 Q-13 -43 30 -47 L99 -64 M-23 -13 Q3 -41 42 -40 L77 -50','ffcd71',.95,1.69)
        path('M-3 -5 Q32 -11 80 -43 Q52 -16 -3 -5 M4 -17 Q25 -29 67 -40 Q37 -26 4 -17','ffe094',.73)
        for j in range(4):
            ov(16+j*8.6,-2.5-j*3.3,1.57,1.69,'f6d983')
        path('M-21 -16 Q-10 -28 14 -30 M-19 -13 Q-5 -23 23 -24','f6b150',.85,1.36)
    pop()
def birdToy(t,x,y,k,rotation=0,flap=0,rock=0,black=False,alert=.7,cord=True):
    push(x,y,k)
    if not black:
        ov(4,54,122,11,'1d0f1e',.27)
        ov(3,53,85,5,'1a0a12',.55)
        if cord:
            stroke(-80,15,-153,30,-62,56,-173,67,'54161d',.98,3.1)
            stroke(-80,14,-153,29,-62,55,-173,66,'f34c26',.98,1.79)
            ov(-176,67,9.5,7.2,'571922');ov(-177,66,8.8,6.44,'d02e22');ov(-179,63,2.38,1.31,'ffcd63')
    push(0,1,1,rock)
    wing4(-10-flap*39,True,black)
    body='M-97 -54 Q-101 -93 -69 -99 Q-40 -102 -26 -78 Q-3 -53 37 -54 L125 -74 L99 -51 L141 -55 L66 -12 Q38 15 -27 9 Q-87 8 -97 -54Z'
    beak='M-94 -74 L-132 -57 L-94 -48 L-76 -57Z'
    if black:
        path(body,'271822');path(beak,'271822')
    else:
        strokeFill(beak,grad(-119,-69,-103,-49,'fff09c','ef8735','a6431f'),'6d2c1f',1.68)
        path('M-128 -57 L-92 -59 M-97 -63 L-78 -63','8a371f',.96,1.14)
        strokeFill(body,grad(-39,-99,17,12,'7caca2','367480','142e42','101b2a'),'432323',2.38)
        c.save();c.clipPath(shape(body),doAntiAlias=True)
        path('M-106 -68 Q-62 -71 -53 -38 Q-27 4 44 -4 L33 18 L-83 16Z',grad(-88,-62,-23,6,'fff4b7','e8b362','c16e33'))
        path('M-99 -56 Q-68 -39 -51 -63 L-36 -51 Q-68 -19 -96 -36Z',grad(-87,-49,-46,-46,'b22d1f','e6542b','752020'))
        path('M-95 -46 Q-65 -23 -44 -57 M-93 -42 Q-55 -24 -40 -53','ffda75',.85,1.4)
        for i in range(8):
            stroke(-92,-89+11*i,-36,-113+14*i,29,-31+i*3,119,-71+i*4,'f3ce84' if i%2 else '42201c',.31,1.26)
        pop()
        path('M-96 -80 Q-79 -114 -43 -88 M53 -15 L128 -52 M74 -47 L117 -70','ffe087',.91,1.65)
        ov(-69,-74,13,13,'ffce71');ov(-69,-74,10.6,11,'30141c')
        ov(-65,-72,5.7,5.95,'854126',.69);ov(-73,-77,3.1,3.4,'fffcd8');ov(-66,-70,1.7,1.7,'ffca78')
        star(-73,-77,1.56,alert)
        for j in [0,1,2]:ov(-82+4*j,-58,1.04,1.38,'bd4721')
    wing4(22-56*flap,False,black)
    if not black:polishButton(-12,-32,9.24,1,rotation*.5)
    pop()
    rect(-81,6,166,17,'271822' if black else grad(0,6,0,21,'f3bc65','b34d26','783421'),1,5)
    if not black:ln(-73,9,76,9,'ffdb7e',.94,1.33)
    for w in (-54,54):
        push(w,29,1,rotation)
        ov(0,0,25.6,25.6,'271822')
        if not black:
            ov(0,0,24,24,grad(-22,-21,17,18,'ff9051','b42c1d','6e1720'))
            ov(.5,.2,19.78,19.7,'f7ae4e',1,1.64)
            ov(.5,.2,16.21,16.21,'5a171f',.8,1.44)
            for j in range(6):
                push(0,0,1,60*j)
                path('M0 -4 Q-8 -17 0 -15 Q7 -17 0 -4Z','efa140')
                pop()
            polishButton(0,0,5.13)
        pop()
    pop()
