# Digital ink and mechanical close-ups
def pencil(x,y,t):
    push(x,y,1,39+5*sin(t*3))
    # pencil points down-left; its shadow falls onto the paper
    poly([(0,0),(-18,-31),(-31,-325),(-7,-328),(7,-40)],'4e2b1f',.19)
    poly([(-11,-40),(11,-40),(11,-430),(-11,-430)],'901f19')
    rect(-6,-430,12,399,'cb4121');rect(-10,-430,4,395,'eb995b')
    poly([(-11,-38),(-6,-42),(0,-37),(6,-41),(11,-38),(0,0)],'f3cb85')
    poly([(11,-38),(5,-40),(0,0)],'a46739');poly([(-3,-11),(3,-11),(0,0)],'2d2523');pop()
def ruler(y):
    rect(-180,y-4,1020,83,'452a1b',.19,4)
    rect(-180,y+4,1020,64,grad(0,y,0,y+65,'ffdda1','d29f5b','955529','75401d'),1,5)
    ln(-180,y+3,800,y+3,'fff4cd',.8,3)
    for i in range(-19,109):
        x=i*8-23
        ln(x,y+5,x,y+5+(20 if not i%10 else (15 if not i%5 else 8)),'683720',.94,1.5 if i%5==0 else .82)
    for i in range(14):ln(-45,y+28+2*i,621,y+26+2*i,'884c21',.25*sin(i)**2,.81)
    for j in range(8):ov(121,y+40,j*10+9,j*1.53+2,'814a24',.19,.97)
def paper(t,other=False):
    if not other:u=E(0,2.8,t);cam(273+15*u,468-24*u,1.18-.12*u,-7+5*u)
    else:u=E(.33,3.9,t);cam(288-22*u,445-142*u,1.06+.28*u,-2+4*u)
    rect(-320,-439,1500,2080,grad(-299,1014,500,-299,'20141a','5d3321','aa6c36'))
    for i in range(108):
        v=-220+13*i
        ln(v,-490,v+35,1500,'c08458',.18*sin(i)**2,1+i%2)
    rect(-52,-139,651,1433,'261514',.42,8)
    rect(-38,-145,612,1400,grad(44,1000,492,-129,'b29467','f0d5a0','e3c287'),1,1)
    # Smaller paper joins the child's sheet at the moment the ruler moves aside.
    rng=random.Random(311)
    for _ in range(225):
        x=rng.randrange(-55,600);y=rng.randrange(-20,1090)
        ln(x,y,x+rng.uniform(-1.8,2.6),y+rng.uniform(-3,4),'572819',.13,.52)
    m=E(2.04,2.66,t) if not other else 1-E(.25,1.6,t)
    # Square exercise grid, the wing deliberately runs over the line.
    for i in (-2,-1,0,1,2):
        y=277+i*330;x=92+330*i
        ln(-42,y,580,y,'a83626',.5+.35*m,1.9)
        ln(x,-200,x,1300,'9d3629',.5+.35*m,1.9)
        for u in range(-100,1201,13):
            ln(u,y+165,u+7,y+165,'af5145',.48,.85)
            ln(x+165,u,x+165,u+7,'af5145',.48,.85)
    trace=['M141 520 C121 473 173 474 200 443 Q219 398 233 380 Q252 359 276 380 L305 369 L295 393 C272 408 279 429 252 450 Q231 477 209 474 L155 548 L164 502 L141 520','M190 452 Q129 447 46 357 Q79 355 101 369 Q71 346 74 320 Q152 347 212 408','M253 421 Q289 360 364 349 Q406 341 454 292 Q455 338 410 380 Q445 374 465 341 Q464 401 411 429 Q436 427 458 413 C423 477 331 474 239 452','M293 422 Q357 399 425 343 M293 438 Q377 428 424 391 M286 449 Q332 460 384 443 M122 388 Q175 412 186 434 M93 343 Q145 365 176 395']
    pct=1 if other else E(-1.25,2.3,t)
    morph=E(1.54,2.24,t) if other else 0
    for j,path0 in enumerate(trace):
        a=[1,1,E(.27,.8,pct),E(.79,1,pct)][j]
        nm=s.PathMeasure(shape(path0),False)
        length=nm.getLength(); sub=s.Path()
        if j==3:sub=shape(path0)
        else:nm.getSegment(0,length*a,sub,True)
        for b in range(4):
            push(b*.52,b*.41);c.drawPath(sub,paint('283245',(.56 if b==0 else .34)*(1-morph)*(a if j==3 else 1),1.83 if b==0 else .86));pop()
        if j==2:tip=nm.getPosTan(length*max(.001,a))[0]
    ov(258,388,4,4,'182337',1-morph)
    for i in range(6):ln(228+i*3,401,205+i*3,457,'864632',.66*(1-morph),1.54)
    if not other:
        tipx=L(tip.x(),648,E(1.65,2.34,t));tipy=L(tip.y(),263,E(1.55,2.22,t))
        if t<2.32:pencil(tipx,tipy,t)
    if other:
        shift=E(.71,1.56,t)
        # In another life, a second unruled sheet slides in to meet the wing.
        off=823-401*shift
        rect(off-4,-304,644,1633,'482d22',.21)
        rect(off,-304,644,1633,grad(off,430,off+150,415,'e8c78e','f8e7bb'))
        c.save();c.clipRect(s.Rect.MakeLTRB(off,-300,795,1050))
        path(trace[2],'344043',.92*(1-morph),2.6);pop()
    if not other:
        ry=1150-743*E(2.08,2.52,t)+18*sin((t-2.51)*22)*E(2.85,2.51,t)*E(2.42,2.52,t)
    else:ry=407+750*E(.32,1.32,t)
    ruler(ry)
    # Broad light filtered by the window sash.
    rect(-320,-258,1412,1500,grad(490,30,40,920,('f6af39',.04),('663d25',.06),('381c16',.49)))
    for j in range(6):
        x=20+j*223-60*t
        poly([(x,-432),(x+25,-432),(x-559,1190),(x-636,1190)],'43271d',.084)
    if not other:
        cover=E(2.27,2.6,t)
        for j in range(7):
            y=95+j*113;v=E(2.35+j*.029,2.94+j*.022,t)
            ln(-150,y,-151+900*v,y,'992319',cover*.77,2.25)
    else:
        x=265+sin((t-1.7)*3)*49-101*E(2.23,3.61,t);y=421-453*E(1.6,3.59,t)
        a=E(1.55,2.22,t)
        glow(x,y,211,'fff8d9',a*.47)
        if a>0:
            ov(x+25,y+19+103*E(1.7,2.66,t),109,21,'4b291a',a*.21)
            bird(t,x,y,1.13+1.5*a,-22+11*cos(t*3),1.18,1,a)
        rect(-240,-460,1411,2100,'fff6d4',E(2.63,3.38,t)*.9)
    dust(t,130,.45);pop()
def wheel(x,y,r,n,ang,cl='b88247'):
    push(x,y,r*.01,ang)
    for j in range(n):
        push(0,0,1,j*360/n);poly([(-7,-79),(-5,-99),(5,-99),(8,-79)],cl)
        ln(5,-99,8,-80,'f4c779',.78,1.5)
        pop()
    ov(0,0,75,75,cl,1,18);ov(0,0,67,67,'291823',.9,2)
    for j in range(6):
        push(0,0,1,60*j);ln(0,0,0,-70,cl,1,12);ln(6,-4,6,-64,'fce2a0',.48,1);pop()
    ov(0,0,21,21,'39212a');ov(0,0,15,15,'ffd894');ov(0,0,8,8,'472722')
    pop()
def watchHand(ang,length,wid,q):
    push(0,0,1,ang)
    poly([(-wid*.29,24),(-wid*.48,-41),(0,-length),(wid*.48,-41),(wid*.26,24)],q)
    ln(0,-length,0,20,'cf9a5b',.73,.66);pop()
def watch(x,y,k,tilt,a,b,sec,t=0):
    push(x,y,k,tilt)
    for sg in [-1,1]:
        push();c.scale(1,sg)
        rect(-69,-510,138,390,grad(-69,-185,69,-185,'341f19','955738','603521','301d1a'),1,5)
        for i in range(27):
            v=-169-i*12
            for g in (-1,1):ln(60*g,v,60*g,v-6,'ffd5a6',.62,1.28)
            ln(-55,v,55,v-1,'b06a45',.21,.95)
        rect(-78,-194,156,67,grad(-77,-133,76,-132,'8f5a38','f1c47a','87572d'),1,9)
        rect(-65,-201,130,33,'532e1d',1,4);pop()
    rect(164,-18,27,36,grad(179,-18,179,18,'8b5224','fff7ad','a0662d'),1,5)
    for j in range(5):ln(167+4.8*j,-15,167+4.8*j,15,'483624',.8,.92)
    for radius,cl in [(177,'291e21'),(174,'d7924a'),(172,grad(-125,-121,81,156,'f8d38d','925a2a','724021','ffdd95','86512f')),(164,'563828'),(161,'f4d088'),(155,'6d4126'),(151,'241d22'),(148,grad(-23,-151,41,139,'e3b370','ffe9bc','ffdda2','bf8752'))]:
        ov(0,0,radius,radius,cl)
    for i in range(60):
        push(0,0,1,i*6)
        ln(0,-141,0,-(121 if not i%5 else 137),'52301f',1,3.33 if not i%5 else 1.12)
        if not i%5:ln(-1.2,-141,-1.2,-121,'281b21',.65,1)
        pop()
    for j in range(1,13):
        r=110
        label(str(j),r*sin(j*pi/6),-r*cos(j*pi/6)+7.5,21,'432422',1,.15,'STZHONGS',False)
    for rad in (82,84):ov(0,0,rad,rad,'895021',.52,.74)
    for i in range(30):
        push(0,0,1,i*12)
        ln(0,-18,0,-78,'7e512e',.21,.64);pop()
    # Exposed oscillating escapement
    ov(0,55,26,26,'895622');ov(0,55,23,23,'21171a')
    wheel(0,55,21,14,42*sin(t*12),'c58941')
    watchHand(a,84,16,'282430');watchHand(b,124,9,'151d29')
    push(0,0,1,sec)
    ln(0,31,0,-134,'a6291e',.99,2);ov(0,-105,5,5,'a62e1c',1,1.8);pop()
    ov(0,0,9,9,'4a271a');ov(0,0,6,6,'cd762f');ov(-2,-2,2,2,'fff4a5')
    c.save();c.clipPath(s.Path.Circle(0,0,154),doAntiAlias=True)
    push(-36+89*sin(t*1.42),0,1,30)
    rect(-54,-350,96,720,grad(-52,2,43,2,('fff2bd',0),('ffffee',.24),('fff2de',.05)))
    rect(48,-356,8,742,'fffac8',.16);pop();pop()
    path('M-157 -63 Q-120 -173 -9 -168 M148 71 Q131 127 75 149','ffefb0',.88,2)
    star(119,-121,6,.24+.74*max(0,sin(2*t)))
    pop()
def clockshot(t,last=False):
    rect(0,0,540,960,grad(0,0,0,960,'071521','402d27','181522'))
    for i,(x,y,r) in enumerate([(36,263,179),(450,186,259),(503,665,176),(57,900,220),(509,929,117)]):
        wheel(x,y,r,32,(-1)**i*(23*t+49*i)*(2 if last else 1),'6c442a' if i%2 else '6f482d')
    rect(-220,-30,925,1200,'11101e',.43)
    if last:
        accel=E(0,1.07,t);f=208+571*accel
        k=1.54+1.61*E(.27,1.97,t);q=12.7*exp(-((t-1.06)/.31)**2)*sin(53*t)
        watch(276+q,485-31*accel,k,-24+15*accel,66+f/12,180+f,176+f*7+q,t+2.9)
        rect(0,0,540,960,'270e12',.18*accel)
    else:
        f=1040*E(1.14,4.56,t)
        a=303+f/12;b=51+f;sec=84+6*int(t*2)+f*6
        watch(258+12*sin(t),469+10*sin(1.89*t),1.08+.53*E(0,3.8,t),-29+18*E(0,3.59,t),a,b,sec,t)
    dust(t,150,.57)
