# 《出生礼》两件信物，左右位置始终一致。阿照红襁褓在右边。
def oneKey(t,x,y,k,th,idx=0):
    push(x,y,k,th)
    metal=[('744123','f7cb70','b87532','ffe395','62341f'),('594839','fee3a2','c4aa73','fff2b7','82644b'),('643423','e79e42','af5921','ffd385','58281b')][idx]
    q=grad(-11,54,10,53,*metal)
    stem='M-6 30 L7 30 L7 107 L26 107 L26 115 L18 115 L18 121 L27 121 L27 134 L18 134 L18 129 L14 129 L14 135 L5 135 L4 140 L-6 140Z'
    edgeShade(stem,3,4,.55);strokeFill(stem,q,'653721',1.24)
    ln(-3,43,-3,138,'fff1b5',.85,1.21)
    ln(1,48,1,134,'89471d',.74,.91)
    for y1 in [33,39,102]:rect(-9,y1,19,4,q,1,1.8)
    for k1 in range(3):
        ov(0,14,19-k1*2,19-k1*2,'52231b',.96,5)
    ov(0,14,17,17,grad(-14,-2,18,29,*metal),1,7.6)
    ov(0,14,13,13,'ffdf93',.87,1.1)
    ov(0,14,18,18,'fff1bc',.67,1.12)
    sheen(-9,1,.58,0)
    if idx==0:star(1,38+61*(.5+.5*cos(1.71*t)),2.16,flash(t%3.6,1.1,.24))
    pop()
def keys(t,x,y,k,theta=0,amp=1):
    push(x,y,k,theta)
    for j,d in [(2,1),(1,-1),(0,0)]:
        a=sin(3.3*t+.59*j)*amp
        oneKey(t,13*d,21-6*abs(d),[1,.9,.77][j],-d*(21+4*a)+a*8.3,j)
    ov(0,0,28,28,'4a2117',1,6.8);ov(0,0,28,28,grad(-23,-23,21,25,'ffdf85','9a5829','ffcd71','81492a'),1,4.9)
    ov(0,0,27,27,'fff2ad',.86,1.1)
    for j in range(4):ln(-9+j*5,-31,-10+j*5,-21,'8e1919',1,4.35)
    path('M-11 -29 Q-6 -27 10 -28 M-10 -23 L6 -24','ff8761',.84,.92)
    star(-21,-18,3.82,.25+.71*flash(t%3.36,.94,.21))
    pop()
def ticket(t,x,y,k,a,hole=True):
    push(x,y,k,a)
    q='M-136 -78 L135 -78 L135 -10 Q119 -1 135 10 L135 78 L-136 78 L-136 10 Q-120 0 -136 -10Z'
    edgeShade(q,5.2,8.1,.38)
    strokeFill(q,grad(-116,-76,86,81,'ce865f','f7c397','e5a375','c67657'),'712b22',1.21)
    c.save();c.clipPath(shape(q),doAntiAlias=True)
    for n in range(33):
        v=-74+n*4.75
        stroke(-150,v,-91,v-46,77,v+38,148,v-7,'a44739',.166,.81)
    for j in range(2):
        x0=-130+3*j;y0=-72+3*j
        path1=s.Path().addRoundRect(s.Rect.MakeLTRB(x0,y0,-x0,-y0),3,3)
        c.drawPath(path1,paint('813226',.81,1.38-j*.61))
    for i in range(22):ln(94,-69+i*6.33,94,-66+i*6.33,'822923',.86,.79)
    for i,txt in enumerate('乘车联'):label(txt,111,-22+i*29,16,'863626',1,0,'STKAITI',False)
    label('客  票',-18,-44,16,'732821',1,2,'STSONG',False)
    label('南 津',-77,-6,22,'37232a',1,0,'STSONG',False)
    label('石 桥',42,-6,22,'37232a',1,0,'STSONG',False)
    ln(-41,-14,4,-14,'54241f',.98,1.31);poly([(4,-14),(-5,-18),(-5,-10)],'54241f')
    label('慢  车     硬  座',-17,22,14,'49212a',.95,2,'STSONG',False)
    ln(-112,34,79,34,'682c24',.8,.77)
    label('甲 0 3 7 4 1',-66,55,13,'8b2020',.97,.19,'STSONG',False)
    label('当日有效',41,55,12,'542926',1,.81,'STKAITI',False)
    path('M-24 -78 L-12 78 M-21 -78 L-9 78','fff3c5',.33,1.17)
    if hole:
        ov(-113,-53,6,6,'773722');ov(-113,-53,4,4,'411c1b')
    pop();pop()
def tassel(t,x,y,k,photo=False):
    push(x,y,k,3*sin(t*1.66))
    path('M0 2 Q-34 -33 -51 -18 C-71 7 -26 17 0 2 Q26 -40 47 -22 C79 -6 45 10 0 2 M-3 3 Q-11 11 -31 58 M3 4 Q20 13 27 47','6b1817',1,7.3)
    path('M0 2 Q-34 -33 -51 -18 C-71 7 -26 17 0 2 Q26 -40 47 -22 C79 -6 45 10 0 2 M-3 3 Q-11 11 -31 58 M3 4 Q20 13 27 47','c4311d',1,5.1)
    path('M-51 -19 Q-33 -35 0 0 Q24 -34 45 -21 M-4 6 L-28 52','ff9362',.92,1.2)
    polishButton(0,2,8);pop()
def redLoop(t,x,y,k,kind,tilt=0,amp=1):
    push(x,y,k,tilt)
    if kind==0:
        ln(0,0,0,35,'8a1d1c',1,3.73)
        keys(t,0,60,.73,5*sin(t*3.15)*amp,amp)
    else:
        push(-65,34,.54,8+2.9*amp*sin(t*3.12))
        ticket(t,113,53,1,0)
        pop()
        stroke(-65,35,-63,3,-3,-7,0,-4,'88231a',.98,4.1)
    tassel(t,0,0,.68)
    pop()
def paired(t,first=0,second=0,rock=1,sleep=0,moon=0):
    for j,x in enumerate([136,404]):
        boy=j==0
        ov(x+6,671,124,14,'1f1119',.48)
        phase=1.67*j
        k=.52
        boxcradle(t,x,672,k,boy,moon,(-1 if j else 1)*3.63,rock,sleep,0,phase)
        if [first,second][j]:
            a=2.12*sin(t*2.49+phase)*rock
            redLoop(t,x+.41*a,553,.624,j,a,rock)
def castFloor(t,u,v):
    # 左边的门在光里打开，右边的枕木一根根伸出，最后停在同一条窗棂下。
    door='1e1220';h=239*u
    if u>.001:
        push(134,661)
        c.scale(1,u)
        path('M-63 -5 L55 -5 L85 245 L-115 245Z','ffcf74',.32*v)
        path('M-65 -5 L-117 247 L89 247 L58 -5','25131e',.87*v,9.3)
        path('M-58 1 L-110 239 L83 239 L54 1','ffeaa5',.82*v,1.31)
        push(-63,0);c.skew(-.19,0)
        c.scale(1-.81*E(.48,1,u),1)
        path('M0 0 L111 0 L165 240 L-5 240Z','28141c',.76*v)
        for j in (4,103):ln(j,3,j+floor(j/30)*14,235,'efa353',.36*v,1.94)
        ov(102,105,9,8.7,'ffcd7c',.77*v);pop();pop()
        push(407,662)
        c.scale(1,u)
        for j in range(11):
            p=(j/10)**1.47;yy=8+229*p
            ln(-47-36*p,yy,48+62*p,yy+5*p,door,.76*v,5+9*p)
        for j in (-1,1):
            ln(28*j,1,j*68+12,257,door,.91*v,9)
            ln(28*j-3,1,j*68+9,257,'ffe8a1',.71*v,1.31)
        pop()
def bigGift(t,j,z,cover=False):
    # 为孩子系上的信物，红绳固定在藤篮上。推镜后带出抖动的钥匙齿和检票孔。
    board(t,0,.32);tint('18131e',.29)
    u=E(-.17,4.57,z)
    x=270+.7*sin(t*2.49)
    boxcradle(t,270,851,1.39,j==0,.03,2.3*cos(t*1.32),.16,.09)
    h=E(.13,1.82,z)
    y=537
    # 以结为支点，钥匙和硬纸票从摇篮外沿翻落，余摆衰减后停下。
    dt=max(0,z-1.84)
    if j==0:
        push(x,y,1.22,-78*(1-h)+14.7*exp(-1.22*dt)*sin(dt*6.3))
        c.save();c.clipRect(s.Rect.MakeLTRB(-210,0,236,255))
        c.scale(1,.035+.965*h)
        ln(0,0,0,39,'8e1817',1,4.7)
        keys(t,0,53,1.1,0,.37+.61*flash(z,1.91,.69))
        pop();pop()
    else:
        push(x,y,1,5+4*sin(5*dt)*exp(-dt))
        c.save();c.clipRect(s.Rect.MakeLTRB(-210,0,237,275))
        c.scale(1,.029+.971*h)
        stroke(0,0,-52,-1,-94,12,-117,50,'a73523',1,5.4)
        ticket(t,1,125,1.037,0)
        ln(-117,71,-119,43,'a9301d',1,5)
        pop();pop()
    tassel(t,x,y,1.01)
    glow(121,513,176,'ffdd86',.17)
def doorway(t,p):
    # 钥匙孔切到一扇尚未住人的门。光里正好能容下一张小床。
    x=270;w=128+18*p
    push(x,409,1.02+.11*p)
    rect(-510,-540,1020,1220,grad(-224,-40,264,46,'321721','783924','4d2322'))
    for d in [-1,1]:
        push(d*93*p**1.66,0);c.scale(d,1)
        for j in range(9):
            xx=26+33*j;ln(xx,-493,xx,608,'190d18',.64,2);ln(xx+2,-486,xx+2,608,'f4af6f',.26,1.17)
            for m1 in range(3):
                yy=294*m1-317
                stroke(xx+13,yy,xx+26,yy+20,xx-2,yy+114,xx+16,yy+227,'eca256',.18,1.21)
        for y in [-233,246]:
            rect(0,y,272,29,grad(0,y,0,y+29,'bb7d37','50262a','1e121c'))
            for j in range(5):polishButton(25+54*j,y+11,6.2)
        push(74,0,1,0);ov(0,0,54,54,grad(-49,-31,34,43,'995b2c','f1ce7c','63331e'))
        for j in range(16):ov(45*sin(j*pi/8),45*cos(j*pi/8),3,3,'773e21')
        ov(0,0,33,33,'74391b',.91,2)
        ov(0,23,23,33,'220f16',.77,8.6);ov(0,19,23,31,grad(-17,-19,22,28,'9c6736','edbb63','82421d','ffcf73'),1,6.6)
        polishButton(0,-9,10);pop();pop()
    if not p:rect(-3,-474,6,1100,'1d111c')
    if p>0:
        y=4+89*p**1.66
        rect(-y,-503,y*2,1111,grad(0,-180,31,428,'fffbcc','f9d683','ebae59'))
        c.save();c.clipRect(s.Rect.MakeLTRB(-y,-473,y,619))
        for j in range(6):
            x0=(j*73+t*32)%263-138;yy=-64+42*j+11*sin(j+t*1.2)
            ginkgoShadow(t,x0,yy,.83,11*t+j*38,.5,'a76326')
        pop()
        glow(0,81,263,'ffdd9a',.59*p)
    pop()
def sleeper(t,z):
    # 车票上的印花变成车窗下的一条路。
    rect(0,0,540,960,grad(0,56,0,918,'1b1821','744231','341922','170f1a'))
    for j in range(13):
        y=j*82;ln(0,y,540,y,'1a0f14',.86,2.63);ln(0,y+2,540,y+2,'ffa853',.42,.85)
    rect(23,171,494,546,'211923',1,47)
    rect(27,175,486,538,'d39755',1,44)
    rect(31,179,478,530,'391c1c',1,42)
    c.save();c.clipRRect(s.RRect.MakeRectXY(s.Rect.MakeXYWH(41,191,458,502),31,31),doAntiAlias=True)
    rect(35,180,481,520,grad(0,184,0,716,'245075','8eabb1','ffd593','fb935a','2e3742'))
    glow(183,418,151,'ffedb1',.86);ov(183,417,33,33,'fff1bb')
    for n in range(4):
        col0=['638188','466774','294b5e','192c40'][n]
        pts=[(-29,735)]
        for x in range(-30,606,10):
            v=x+z*(12+n**2*12)
            pts.append((x,421+n*54-43*cos(.021*v+n)-12*sin(.014*v+9*n)-6*sin(.103*v)))
        poly(pts+[(590,737)],col0,.94)
    for j in range(11):
        x=910-((j*99+z*172)%1150)
        y=565+22*cos(j)
        push(x,y,.66+.35*sin(2*j)**2)
        rect(-31,0,72,85,'203043')
        path('M-52 0 Q-22 0 1 -34 Q31 -4 57 -1 L41 10 L-33 9Z','141c2c')
        for r0 in range(3):rect(-24+r0*19,13,11,24,'e4a963',.74)
        pop()
    for j in range(3):
        x=710-(z*446+321*j)%963
        ln(x,290,x-8,800,'132232',.95,14);ln(x-71,320,x+69,320,'132232',.93,9)
        stroke(x,311,x+66,344,x+232,344,x+321,311,'182331',.89,1.72)
    poly([(117,192),(199,192),(48,643),(41,411)],'ffffd8',.14)
    poly([(236,189),(257,190),(107,703),(91,701)],'fff6c1',.15)
    for j in range(22):
        x=(j*73.25-t*2)%469+41
        y=(j*95+t*18)%492+181
        ln(x,y,x+4,y-21,'cde2df',.48,.91);ov(x,y,1.47,2,'faffdc',.67)
    pop()
    rect(0,698,540,22,grad(0,698,0,721,'c28143','30151a'))
    ticket(t,297,711,.86,7.4+sin(t*6));vignette(.56)
def posterA():
    board(3.2,0,.42)
    glow(242,404,216,'ffeea4',.34)
    castFloor(7,1,1)
    paired(5.51,1,1,.69,0,.08)
    c.save();c.clipRect(s.Rect.MakeLTRB(0,0,540,467))
    ginkgoShadow(3.97,271,428,1.32,25,.62,'552323')
    pop()
    vignette(.74)
def visitA(t):
    if t<5:
        floatcam(t,0,5,270,480,1,270,509,1.13)
        board(t,0,.17);paired(t,0,0,.66,.64*(1-E(1,5,t)))
        pop();showTitle(t,0,801)
    elif t<9.5:
        z=t-5
        floatcam(t,5,9.5,193,475,1.76,332,489,1.74)
        board(t,0,.24);paired(t,0,0,1,.23)
        pop()
        call('“赶巧，同一个时辰。”',z,.51,3.58,765)
    elif t<13.7:
        z=t-9.5;u=E(.23,3.68,z)
        board(t,0,.92)
        family(t,0,245+24*u,465-43*u,1.83,-5+8*u,.93*E(.2,.61,z)*E(3.51,2.93,z))
        glow(45,312,281,'ffb547',.26)
        call('“南边那间，给孩子留着。”',z,.23,3.76)
    elif t<19.6:
        z=t-13.7
        floatcam(z,0,5.9,270,481,1.02,268,570,1.36)
        bigGift(t,0,z);pop()
    elif t<23.42:
        z=t-19.6
        board(t,0,.48);boxcradle(t,269,807,.98,True,.13,2.55,.74)
        redLoop(t,271,581,1.18,0,1,.76)
        glow(96,431,243,'ffda85',.22)
    elif t<27.6:
        z=t-23.42;u=E(.26,3.72,z)
        board(t,0,.74)
        family(t,2,294-27*u,453,1.77,6-9*u,.88*E(.42,.87,z)*E(3.58,3.15,z))
        glow(362,520,251,'ffda87',.18)
        call('“车票收好，明早回家。”',z,.38,3.51)
    elif t<33.34:
        z=t-27.6
        floatcam(z,0,5.72,270,480,1.01,261,564,1.34)
        bigGift(t,1,z);pop()
    elif t<37.6:
        z=t-33.34;u=E(.21,3.96,z)
        board(t,0,.57);boxcradle(t,269,807,.98,False,0,5-9*u,.74)
        redLoop(t,271,581,1.31,1,1,.82)
        glow(364,409,306,'f7d893',.16)
        call('“坐一宿，就到了。”',z,.31,3.3)
    elif t<41.68:
        z=t-37.6
        floatcam(z,0,4.08,270,506,1.18,270,481,1.013)
        board(t,0,.51);paired(t,1,1,1)
        pop()
    elif t<45.77:
        z=t-41.68
        doorway(t,E(.61,3.99,z))
        glow(257,511,182,'ffbd63',.1)
        tint('ffe9b1',.53*E(3.67,4.09,z))
    elif t<50.57:
        z=t-45.77
        floatcam(z,0,4.8,246,479,1.22,270,452,1.1)
        sleeper(t,z);pop();tint('ffeab8',.53*E(.51,0,z))
    elif t<54.71:
        z=t-50.57;u=E(0,4.1,z)
        cam(275,377,1.31-.21*u,-3+3*u)
        infant(t,0,0,1-E(2.71,3.51,z),5-9*u,3-4*u)
        for i in range(6):
            x=794-((211*z+i*171)%1041)
            rect(x,0,22,960,'282138',.27*E(3.78,.33,z))
        pop()
    elif t<60:
        z=t-54.71;u=E(.13,3.41,z);v=E(0,5.18,z)
        floatcam(z,0,5.17,270,493,1.047,270,480,1)
        board(t,0,.45+.38*u)
        castFloor(t,u,1)
        paired(t,1,1,1-.78*v,1)
        leaf(275+41*sin(z*1.72),309+102*z,.92,57*cos(t*1.9),1.2*t,True)
        pop()
    else:endcard(t-60,0)
    end3(t,0)

def windowChild(t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
    # The two halves of the folded swaddle overlap below the chin.
    push(x,y+1.6*cos(3.21*t),k,twist)
    cloth=('453036','924135','c85f3f') if not boy else ('513123','ae6834','c99c4a')
    wrap=grad(-134,42,141,110,*cloth)
    ov(3,98,160,246,'331a1b',.44)
    path('M-140 98 Q-185 -89 -60 -124 C118 -171 165 -31 143 101 L131 219 C112 372 -110 370 -134 213Z',wrap)
    for j in range(23):
        u=pi*2*j/23;ov(135*cos(u),88+204*sin(u),2,2,'f4bd7b',.49)
    ov(0,-1,137,134,grad(-72,-110,115,69,'9c6b47','fff0c2','dcad72'))
    for side in [-1,1]:
        push();c.scale(side,1)
        path('M120 44 Q115 88 45 125 Q73 95 120 44 M118 7 Q123 -45 85 -88 Q126 -58 118 7','995d4d',.35)
        path('M130 19 Q145 -98 32 -129 M110 -61 Q95 -101 51 -111','ffe8aa',.91,1.74)
        for x1 in range(11):ov(130*sin(.167*x1),-126*cos(.167*x1),1.31,1.62,'ab6039',.63)
        pop()
    ov(1,17,113,105,'7e392c',.35)
    push(sin(t*.95)*2,3+2*cos(t*3.7+1)+cry*3*sin(t*11),1,4*sin(t*1.4)+2*cry*sin(t*12))
    for side in (-1,1):
        ov(side*99,11,18,21,'dc875c');ov(side*100,12,9,13,'b4513a')
    face='M-103 3 C-117 -57 -79 -116 0 -113 C78 -114 114 -63 103 4 Q119 53 67 84 Q4 120 -68 85 Q-117 62 -103 3 Z'
    path(face,grad(-86,-83,76,96,'c37650','ffc084','f6ae75','d08253'))
    path(face,'733b27',.77,1.5)
    c.save();c.clipPath(shape(face),doAntiAlias=True)
    glow(-28,3,127,'fff1b5',.37)
    path('M-112 -21 Q-110 73 -5 91 Q77 85 109 25 Q93 103 20 115 L-102 115Z','a95038',.27)
    path('M-107 8 C-106 75 -30 97 3 97 Q-56 107 -99 59Z','fff0a6',.76)
    path('M67 76 Q99 51 100 23 Q102 63 67 76Z','ffd996',.83)
    path('M-99 1 Q-93 -54 -61 -66 Q-33 -47 -10 -63 Q28 -56 60 -61 Q90 -39 105 -3 L97 -86 L-102 -95Z','b05630',.18);pop()
    path('M-101 0 Q-107 -116 -3 -115 Q91 -117 105 -28 Q73 -78 28 -77 Q41 -67 50 -51 Q8 -79 -9 -74 Q-31 -56 -66 -61 Q-47 -68 -45 -83 Q-95 -64 -101 0',grad(-55,-90,21,-16,'201623','412127','70362b'))
    for i in range(10):
        stroke(-17+3*i,-98,-38+i*6,-82,-21+i*6,-76,-19+i*6,-77+4.1*sin(i),'502820',.74,1.14)
    path('M-12 -69 C-4 -61 4 -38 21 -57 C6 -43 -2 -77 -16 -80','442020')
    if boy:
        path('M-59 -83 Q-32 -53 -51 -41 Q-22 -47 -29 -77 Q13 -38 47 -45 Q57 -62 41 -63 Q61 -53 36 -54 L-21 -98Z','331923')
        path('M-26 -93 Q-21 -73 -49 -47 M19 -74 Q32 -59 49 -60','cc7846',.75,1.14)
        for u in (-1,1):path('M-72 -89 Q-66 -108 -97 -105 L-88 -96Z','41252a')
    path('M-100 -30 Q-57 -137 48 -101 M59 -97 Q82 -82 92 -62','f8ab5c',.84,1.23)
    for j in range(5):
        stroke(-27+2*j,-103-j,-50,-102+j,-66,-85,-66-3*j,-81+2.36*j,'d58653',.56,.88)
        stroke(21,-104+j,41,-105+2*j,64,-86+j,74-j,-70+j,'ea8d55',.51,.77)
    for side in (-1,1):
        glow(side*66,34,37,'e0482e',.34+emotion*.14)
        for j in range(4):ln(side*(55+6*j),33+j%2*2,side*(52+6*j),39+j%2*2,'cd6046',.64,.97)
        jointEye(1.04,side*44,9,blink*(1-.91*emotion)*(1-min(1,2.2*cry)),gaze,0,emotion,side)
    path('M-5 70 Q-1 73 6 69 Q1 75 -5 70','b54632',.47)
    path('M-3 33 Q1 32 5 30 Q3 35 -3 33','c04e38',.54)
    path('M-1 22 Q-6 30 1 30 L6 29','b64f30',.79,1.36);ov(-1,20,2.9,1.8,'ffdf9d')
    q=s.Path();u=10+12*emotion+4*cry
    q.moveTo(-u,54-7*emotion);q.quadTo(0,52+12*emotion-18*cry,u,54-7*emotion);q.cubicTo(u-1,60+29*cry+14*emotion,-u+1,60+29*cry+14*emotion,-u,54-7*emotion)
    c.drawPath(q,paint('70242a'));c.drawPath(q,paint('802720',1,1.33))
    if cry+emotion>.15:
        c.save();c.clipPath(q,doAntiAlias=True)
        ov(0,65+cry*10,14,7,'e87c67');pop()
    else:ln(-3,62,4,62,'ffdfa3',.78,1.8)
    if not boy:ov(68,28,1,1,'b45e46',.74)
    pop()
    path('M-139 54 Q-42 143 131 188 L115 257 Q-5 247 -138 120Z',grad(-72,90,-21,204,'f4dea4','e3bb83','aa744d'))
    path('M138 60 Q34 130 -135 212 Q-123 308 -52 324 Q139 379 144 156Z',wrap)
    path('M141 64 Q61 126 -134 208 L-130 229 Q47 155 143 82 Z',grad(-77,212,116,70,'ac794f','ffe3a1'))
    path('M139 90 Q42 174 -128 238 Q76 169 132 116 M134 125 Q83 161 46 167 Q120 153 134 125 M-115 287 Q-69 313 -21 313 Q5 312 52 304 Q-32 344 -115 287','5a1d29' if not boy else '193040',.45)
    path('M-130 208 Q63 129 139 66 M-138 54 Q-103 97 -23 129','fff0af',.78,1.53)
    path('M-137 83 Q-106 113 -56 129 L-100 118 L-135 104Z','81452d',.21)
    for i in range(19):
        push(-112+i*13.7,220-i*6.61,1,-24)
        ov(0,0,1.56,1.56,'8c4925',.88);pop()
    for i in range(27):
        u=112*sin(7*i);v=231+53*cos(i*1.75)
        if v<194-u*.36:continue
        ov(u,v,2,2,'ebc588',.52)
        for j in range(4):ov(u+4*cos(j*1.57),v+4*sin(j*1.57),1.4,1.5,'ecc78d',.47)
    pop()



identityBaby=baby
def baby(t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
    if edition==3 and sceneId==0 and boy:
        windowChild(t,x,y,k,emotion,cry,blink,gaze,twist,True)
    else:identityBaby(t,x,y,k,emotion,cry,blink,gaze,twist,boy)
