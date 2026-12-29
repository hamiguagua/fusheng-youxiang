# 一身轻重 · 报喜
def crayon(a,b,x,y,q,w=2,opacity=.92):
    for j in range(4):
        i=j-1.5
        stroke(a+i*.86,b+sin(i),a*.68+x*.32+1.1*i,b*.655+y*.345+i*1.5,a*.37+x*.63+i*2,b*.33+y*.67+2*cos(j),x-.51*i,y+i*.8,q,(.68 if j==1 else .45)*opacity,w*.61)
def doodle(x,y,k,woman,letter,tone,draw=1):
    push(x,y,k,1)
    ink='483429'
    for a in [0,1,2]:
        ov(-1+a,-60+a*.5,21.6+a*.43,20+a*.6,ink,.77,.77)
    for j in (-1,1):
        ov(8*j,-62,1.9,2.68,ink)
        crayon(6*j,-6,10*j,16,ink)
        crayon(10*j,16,17*j,16,ink)
        crayon(8*j,-36,31*j,-24,ink)
        if woman:ov(20*j,-76,6.45,6.45,ink)
    stroke(-7,-54,-5,-48,3,-48,9,-55,'b23420',1,1.84)
    for j in range(10):crayon(-21+j,-70-j,19-j,-72-j,ink,1.5)
    poly([(-9,-40),(9,-40),(16,-6),(-16,-6)],tone,.53)
    for j in range(11):crayon(-10+j*2,-38,-15+j*2.92,-8,tone,1.22)
    label(letter,0,44,20,'4c2e22',draw,1,'STKAITI',False)
    pop()
def pictureArt(t,progress):
    rect(-196,-154,392,308,grad(-186,-108,178,141,'f9daa1','f9e8b8','e6ba86'),1,2)
    for i in range(8):crayon(-180,88+i*2,178,88+2*i,'607b43',1.66,.85)
    for i in range(4):ov(-136,-99,23+i*.45,23-i*.3,'d34222',.88,1.65)
    for i in range(12):
        u=i*pi/6
        crayon(-136+29*cos(u),-99+29*sin(u),-136+39*cos(u),-99+36*sin(u),'d34525',1.6)
    crayon(-91,-41,21,-129,'9e4530',3);crayon(21,-129,138,-38,'9e4530',3)
    for j in range(8):
        crayon(-94+j,-41,21,-125+j*.61,'ca5d2d',1)
        crayon(24,-126+j*.53,139-j,-42,'ca5d2d',1)
    crayon(-71,-54,-71,72,'764536',2);crayon(124,-49,124,74,'764536',2)
    for i in range(3):
        cx=100+i*20
        crayon(cx,-99,cx+40,-99-2*i,'417990',2)
    doodle(-141,77,.94,1,'我','bd4524',progress)
    doodle(-44,70,1.34,0,'爸爸','2a495b')
    doodle(49,72,1.23,1,'妈妈','903022')
    doodle(148,79,.81,0,'弟弟','1f7b75')
    for i in range(15):
        x=105+i*5
        crayon(x,79,x+1,71-i%3,'52843d',1)
def foldedPaper(t,f=0,draw=1):
    rect(-184,-144,389,307,'1a1116',.45,1)
    c.save();c.clipRect(s.Rect.MakeLTRB(-92,-160,196,157));pictureArt(t,draw);pop()
    # A flap of the drawing rotates about the crease to the back.
    theta=f*pi
    if f<.5:
        push(-92,0)
        c.concat(s.Matrix.MakeAll(max(.001,cos(theta)),0,0,.075*sin(theta),1,0,-.00093*sin(theta),0,1))
        c.translate(92,0);c.clipRect(s.Rect.MakeLTRB(-197,-156,-92,155));pictureArt(t,draw)
        rect(-197,-158,106,316,'5e3317',.32*sin(theta));pop()
    ln(-92,-154,-92,154,'9a643e',.19+.5*f,1.34)
    ln(-91,-154,-91,154,'ffeda9',.22+.56*f,.89)
    if f>.48:rect(-94,-153,2+2*f,306,'f7c77e',f*.88)
def smallthumb(x,y,sz,side,a=0):
    push(x,y,sz,a);c.scale(side,1)
    path('M-10 -11 C-15 -44 10 -56 24 -31 Q30 -20 33 14 L17 39 L-7 22 Z',grad(-11,16,26,-39,'bd6341','f5ad6a','ffd98c'))
    path('M-4 -20 Q-3 -42 16 -34 L22 -19 Q7 -11 -4 -20','ffcca0',.83)
    path('M-8 -1 Q10 4 21 -5','b3613c',.81,1.1)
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
    foldedPaper(t,fold,E(1.49,3.16,t) if not finish else 1)
    if not finish:
        x=L(-144,305,E(3.2,4.9,t))+9*sin(11*t)
        y=116+6*sin(t*1.81)-266*E(3.19,5.88,t)
        if t<5.31:M.pencil(x,y,t)
    else:
        for side in (-1,1):
            x=-184+96*sin(min(.5,fold)*pi) if side<0 else 184
            y=104-94*sin(fold*pi) if side<0 else 117
            push(x,y,1,-side*11)
            path('M-35 77 Q-39 6 -27 -12 L27 -6 L24 71 L26 381 L-32 384Z',grad(-35,50,20,117,'c66b49','efa570'))
            rect(-44,60,92,561,grad(-46,68,45,120,'502333','95382b','5e2630'),1,11)
            rect(-43,60,90,11,'efac56',1,3)
            smallthumb(-8*side,6,1,-side,-7*side)
            pop()
    pop()
def sister(t,x,y,k,joy,f,lower,carry=1):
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
    push(0,0,1,-4.5*joy+7.2*E(.32,.9,lower)+.9*sin(t*2))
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
        dx=3.3*sin(.81*t) if lower<.37 else -1
        dy=-4*joy+6*max(0,lower)
        jointEye(1.18,d*37,9,1-max(flash(t%3.31,1.9,.102),flash(t,34.56,.131)),dx,dy,0,d)
    pop()
    path(outline,'70291f',.81,1.6)
    path('M-99 -3 Q-113 -124 -8 -125 Q94 -129 99 -19 L86 6 L73 -37 L47 -21 L36 -39 L31 -19 L4 -18 L-2 -32 L-3 -18 L-43 -17 L-42 -34 L-55 -21 L-77 -21 L-86 17 Z',grad(-20,-130,41,-16,'43201e','241722','14121d'))
    path('M-97 -39 Q-76 -135 11 -125 M7 -124 Q80 -120 94 -51','fb984b',.84,1.94)
    for i in range(8):stroke(-29+4*i,-100,-57+13*i,-73,-89+20*i,-64,-75+21*i,-37,'955948',.28,1.08)
    ov(1,34,2.63,1.75,'bc542d')
    y0=59-6*joy
    p=s.Path().moveTo(-12-5*joy,y0).quadTo(0,51+14*joy,12+5*joy,y0).quadTo(0,56+27*joy,-12-5*joy,y0)
    c.drawPath(p,paint('732a24'))
    if joy>.52:ln(-4,y0+10*joy,4,y0+10*joy,'f9ab72',.98,1.6)
    pop()
    down=max(0,lower)
    xpos0=-6-4*f;yp=200+down*140-31*joy;ang=-6+10*down
    for side in (-1,1):
        push();c.scale(side,1)
        knx=131 if down<.32 else 119; kny=254+60*down
        ln(77,136,knx,kny,'78251e',1,53)
        ln(81,134,knx+7,kny-4,'ce6028',.52,2.05);pop()
    if carry:
        push(xpos0,yp,.59,ang)
        foldedPaper(t,f)
        pop()
    for side in (-1,1):
        push();c.scale(side,1)
        xx=(183 if side>0 else -184+96*min(1,f*2))
        yy=54
        X=side*(xpos0+.59*(xx*cos(radians(ang))-yy*sin(radians(ang))))
        Y=yp+.59*(yy*cos(radians(ang))+xx*sin(radians(ang)))
        dx=X+10;dy=Y+29
        knx=131 if down<.32 else 119; kny=254+60*down
        ln(knx,kny,dx,dy,'953127',1,44)
        ln(dx-18,dy-2,dx+18,dy-9,'f2b362',1,6.8)
        ov(X+8,Y,14,21,'c97d4c')
        for i in range(3):ln(X+10,Y+2+i*5,X+18,Y-2+i*5,'8c4128',.72,1.1)
        smallthumb(X+2,Y+2,.53,1,-43)
        pop()
    pop()
def scatters(t,seed=17,v=1):
    u=random.Random(seed*193).uniform
    for j in range(105):
        z=(u(0,1)+t*u(.13,.32))%1
        x=u(-52,611)+18*sin(6*z+j)+24*sin(t*2+11*j);y=z*1103-68
        k=u(.37,1.57);push(x,y,k,j*13+t*u(120,390))
        c.scale(.52+.47*sin(7*t+j),1)
        poly([(-5,-6),(5,-7),(4,6),(-5,7)],['912217','e14220','f4792a','ed351e'][j%4],v)
        ln(-5,5,3,6,'ffc14e',v*.94,1.5);pop()
def celebration(z):
    cam(285,446,1.39+.19*E(0,6,z))
    board(z,1);tint('240b14',.24);pop()
    bottom=745-603*E(0,6.96,z)
    ln(263,-70,270,bottom,'6f2a19',1,6)
    for j in range(32):
        h=j*26-44
        if h>bottom:continue
        push(268+sin(j+z)*3,h,1,(-1)**j*(51+8*sin(j*4+z*3)))
        rect(-10,-4,20,63,grad(-11,0,11,0,'862213','e32f12','fc6220','6c140a'),1,4)
        rect(-10,1,20,4,'ffbf43');rect(-10,46,20,5,'ffc457');ov(0,56,10,4,'84301c');pop()
    u=random.Random(1387).uniform
    for i in range(159):
        v=(z*u(1.4,2.61)+i*.837)%1;ang=u(0,2*pi)
        speed=u(73,316)
        x=270+speed*sin(ang)*v;y=bottom+speed*cos(ang)*v+212*v*v
        if i%6==1:glow(x,y,10,'ff7b20',.6*(1-v))
        ln(x,y,x+sin(ang)*12,y+12*cos(ang)+19*v,'ffde80',1-v,2)
    glow(270,bottom,187,'ff6913',.7+.18*sin(z*15));glow(270,bottom,53,'ffe480',.9)
    for j in range(11):
        q=(z*.68+j*.179)%1
        glow(270+sin(j+z)*161*q,bottom-136*q,133*q,'eaa686',.24*(1-q))
    scatters(z,7,.86)
def crowd(z):
    for j in range(6):
        q=(z-.52*j)/2.34
        if q<0 or q>1:continue
        x=L(-280,850,q) if j%2 else L(880,-291,q)
        push(x,306+15*sin(z*10+j),1.73+j*.21,7*cos(3*z))
        ov(0,-20,67,84,'0b101c')
        path('M-38 14 L35 13 L38 64 Q121 67 137 168 L150 552 L-177 548 L-149 138 Q-126 92 -42 62 Z',grad(-127,142,141,221,'1b2128','0b1221','110f1b'))
        path('M37 61 Q123 73 136 162','dd7845',.54,1.53);pop()
def visitB(t):
    if t<5:
        cam(270,466-32*E(0,5,t),1.06+.1*E(0,5,t));board(t,1);pop()
        dust(t,161,.4);showTitle(t,1)
    elif t<10.75:drawing(t-5)
    elif t<15.75:
        z=t-10.75;board(t,1);tint('0e121d',.28)
        sister(t,266,434-29*E(0,4,z),1.38+.2*E(0,5,z),.98,0,-.1)
        dust(t,106,.68)
    elif t<19.42:
        z=t-15.75;cam(277,440,1.45+.17*E(.05,3.44,z));board(t,1)
        c.save();c.clipRect(s.Rect.MakeLTRB(222,258,310,539))
        x=201+89*E(.1,2.01,z);ov(x,405,22,31,'382524',.96);ov(x,507,59,84,'271c24',.95)
        pop();pop()
        call('“是个男孩！”',t,16.04,3.26)
    elif t<26.3:celebration(t-19.42)
    elif t<33.36:
        z=t-26.3;board(t,1)
        sister(t,271,459,1.16,.95-.58*E(.67,4.54,z),0,0)
        scatters(z,5,.53*E(6.9,.1,z))
        crowd(z-.31)
    elif t<40:
        z=t-33.36;a=E(.64,5.57,z)
        cam(269+9*a,465-26*a,1.04+.21*a)
        board(t,1);tint('130b1a',.48)
        sister(t,269,429,2.09+.13*a,.37*(1-a),0,a*.64)
        scatters(t,4,.25*(1-a));pop()
    elif t<46.8:
        z=t-40;drawing(z,E(.87,4.67,z),True)
    elif t<55:
        z=t-46.8;cam(270,490,1.39-.35*E(.41,6.5,z));board(t,1)
        tint('0c1b30',.31)
        sister(t,264,441,1.29,0,1,.12+E(.24,4.72,z)*.63)
        pop();scatters(t,8,.18*E(6,0,z))
        if z>5:crowd(z-5.01)
    elif t<60:
        z=t-55;cam(272,674,1.86+.17*E(0,5,z));board(t,1);pop()
        for i in range(42):
            push(287+268*cos(i*54),711+212*sin(i*21),.92,47*i)
            rect(-9,-5,20,12,'bb271a',.8);ln(-7,-1,-6,6,'ff9241',.72,1.3);pop()
        # The drawing is folded into the child's pocket; only scraps remain outside.
        push(92+21*sin(t*2),878-26*E(0,4,z),1.22,8)
        path('M-197 -540 L74 -391 L26 -139 L-35 113 L-184 141Z',grad(-98,-73,74,-165,'381320','92311f','611920'))
        push(-57,-169,.33,-17)
        c.save();c.clipRect(s.Rect.MakeLTRB(-120,-180,149,27));foldedPaper(t,1);pop();pop()
        path('M-145 -191 L18 -161 L-16 7 L-168 -8Z','872722')
        ln(-134,-186,17,-159,'e89552',1,2.6);pop()
        scatters(z,8,.18)
    else:endcard(t-60,1)
    vignette(.24)
