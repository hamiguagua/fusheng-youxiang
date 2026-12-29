# 香火。以笔锋为原点，拇指托在后侧，食指和中指从前方钩住，余指在笔管下方托住。
def bamboo(t,pressure):
    rect(-5.55,-446,11.1,392,grad(-5.55,-110,5.55,-110,'371817','d68a39','ae612c','562a19'),1,4)
    ln(-3.5,-432,-3.5,-71,'ffde85',.66,.86)
    for n in [-425,-357,-275,-97,-84,-73]:
        rect(-5.73,n,11.47,1.85,'64301c',.88,.67)
        ln(-4.61,n+1.31,3.2,n+1.41,'eeb455',.92,.92)
    rect(-6.8,-78,13.6,38,grad(-6.8,-54,6.8,-54,'160e19','452826','27171c','120f19'),1,2)
    for n in [-77,-73,-44]:
        rect(-6.8,n,13.6,2.11,grad(-7,n,7,n,'9b5726','ffda83','985325'))
    ln(-4,-67,-4,-49,'ddab6d',.84,.91)
    ln(-4,-69,-1,-69,'f7cd83',.98,.89)
    push(0,0,1,0)
    w=1.26*pressure
    p=s.Path().moveTo(-6.1,-42).cubicTo(-11.5,-27,-6.8,-8,-w,0).lineTo(w,0).cubicTo(6.4,-11,11.1,-26,6.1,-42).close()
    c.drawPath(p,paint(grad(-6,-42,-1,-1,'dbc39d','907562','33262b','170f17','12101b')))
    c.drawPath(p,paint('21181d',.69,.87))
    for j in range(6):
        a=-5.5+1.73*j
        stroke(a,-41,a*1.4,-33,a*1.35,-23,a*.81,-14+3*cos(j*3),'f1c980' if j%2==0 else '362021',.68,.46)
    path('M-5 -26 Q-6 -14 -2 -7 Q-7 -18 -5 -26','fff3ba',.67)
    pop()
def writingPalm(t,power):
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
    for j,q in enumerate([103,111,119]):
        stroke(q,10,q+6,16,q+1,39,q-4,44-3*j,'843725',.62,.94)
    coat='M125 -48 L156 -58 Q169 -61 180 -54 L571 -31 L594 303 L118 100 Q117 74 125 49 Q134 20 125 -48Z'
    strokeFill(coat,grad(176,-47,158,107,'4d3632','2e2329','23202b','13101d'),'171321',1.6)
    path('M120 -38 L133 -47 Q151 25 120 86 L109 79 Q130 24 120 -38Z',grad(118,-32,121,79,'f9d390','a47249','653428'))
    path('M137 -43 Q154 23 125 91 M143 -44 Q161 27 131 96','e1b46e',.8,1.13)
    path('M174 -49 Q207 -22 279 -31 Q198 -17 173 -29 L158 -6Z','ffe39c',.12)
    path('M174 56 Q247 91 317 60 Q248 109 178 87 M161 -11 Q182 6 161 62 Q168 21 161 -11','121223',.52)
    for j in range(5):
        push(160+j*16,51+9*j,.46,-19)
        path('M-12 -9 L-2 12 L16 -5 L10 -11 L-1 1 L-5 -6Z','a9885a',.58,1.35);pop()
def writingFingers(t,power):
    # The middle phalanx rolls slightly towards the shaft on contact.
    push(.7-1.6*power,.78*power,1,1.81*power)
    middle='M88 6 Q68 -10 51 -12 L7 -14 Q-10 -14 -15 -2 Q-20 12 -15 20 C-9 29 2 28 8 22 L20 12 Q30 12 45 18 L66 31 Q83 36 97 24'
    edgeShade(middle,0,4,.24)
    path(middle,grad(31,-19,19,35,'94452e','edaa69','dd8652','b5583b'))
    path(middle,'722a21',.81,1.41)
    path('M12 15 Q13 3 17 1 Q33 2 50 16 L22 13 L8 24Z','a1462f',.49)
    nail(-5,13,15.7,16.3,197,True,.9)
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
    nail(-7,-13,16.9,19.7,213,True)
    path('M9 -35 Q12 -28 18 -22 M14 -36 Q17 -32 19 -27 M42 -51 Q52 -46 50 -35 M47 -56 Q55 -53 55 -42 M62 -56 L67 -47 M92 -27 Q90 -20 88 -15','9f452b',.84,1.24)
    path('M-1 -33 L12 -43 M26 -42 L37 -49 M58 -60 Q75 -52 88 -40','ffda8a',.84,1.15)
    for a,b,k in [(26,-35,.83),(28,-39,.97),(72,-40,1.47),(96,-24,.73),(74,-35,.8)]:ov(a,b,k,k*.82,'86331c',.6)
    pop()
def oldhand(t,x,y,k,tilt,hold=True,force=.4,table=False):
    if table:
        push(x+5,y+4,k,tilt+8)
        path('M-3 0 L-12 -55 L-9 -206 L85 -235 L528 -168 L529 -29 L74 -152 L8 -154 L8 -40Z','521c1e',.15)
        pop()
    push(x,y,k,tilt)
    if hold:
        push(0,-190,1,-1.3+2.4*force);writingPalm(t,force);pop()
    bamboo(t,force)
    if hold:
        push(0,-190,1,-1.3+2.4*force);writingFingers(t,force);pop()
    pop()
# 每一笔用累计弧长定位。提腕移到下一笔后才能落纸。
@lru_cache(None)
def calligraphy(j):
    pts=heng[j]
    q=s.Path().moveTo(*pts[0])
    for m in range(1,len(pts)):
        x,y=pts[m-1];u,v=pts[m]
        bend=1.2 if abs(u-x)>abs(v-y) else -.59
        if j in (0,1,3,11):bend=-1.68
        q.quadTo(.5*(x+u)-.034*(v-y)*bend,.5*(y+v)+.038*(u-x)*bend,u,v)
    mm=s.PathMeasure(q,False)
    return mm,mm.getLength()
def pointOn(j,u):
    mm,dist=calligraphy(j)
    xy,_=mm.getPosTan(u*dist)
    return xy.x(),xy.y()
def press(j,u):
    v=.47+.39*cos(u*5.73+.33)
    if j in (0,1,3,11,15):v*=1-E(.53,1,u)
    if j==12:v+=.41*flash(u,.76,.21)-.74*E(.79,1,u)
    return max(.012,min(1,v))
def brushMove(progress):
    j=min(15,int(progress*16));raw=progress*16-j
    if raw<=.63 or j==15:
        a=sat(raw/(.63 if j!=15 else .98))
        x,y=pointOn(j,a);return x,y,0,press(j,a)
    u=sat((raw-.63)/.37)
    x,y=pointOn(j,1);xx,yy=pointOn(j+1,0)
    w=E(0,1,u)
    return L(x,xx,w),L(y,yy,w),sin(pi*u),0
def newName(u,x,y,k):
    push(x,y,k)
    for j in range(16):
        z=sat((u*16-j)/(.63 if j!=15 else .98))
        if z<=.0001:break
        a,b=pointOn(j,0)
        for n in range(1,19):
            v=z*n/18;d,e=pointOn(j,v)
            p=press(j,v)
            lw=1.24+4.14*p+.26*sin(j)
            ln(a,b,d,e,'23171b',.98,lw)
            if n%4!=2:ln(a+.47*lw,b,d+.51*lw,e,'361d19',.66,.53)
            a,b=d,e
        if z>.997 and j in (2,6,9,10,12,14):
            pathTip=s.Path().moveTo(a-4,b+1).lineTo(a-1,b-4.2).lineTo(a+3,b+1.78).close()
            c.drawPath(pathTip,paint('20151c',.89))
    pop();xx,yy,_,_=brushMove(u)
    return x+xx*k,y+yy*k
def register(t,progress,hand=False,gather=0,fall=0):
    topTable(t)
    rect(40,43,483,873,'141424',.76,4)
    rect(22,32,487,878,'1c2942',1,4)
    rect(24,40,481,853,grad(28,73,493,337,'9f764d','efd59e','ecc58a','f1ce98','956843'))
    for j in range(4):
        w=j*1.92
        ln(25,887+w,506,887+w,'6c3c30',.8,.9)
    for j in range(6):
        y=91+141*j;ov(480,y,3.3,5,'431f24');ln(481,y,506,y,'f8dfb7',1,2.81)
        if j:ln(480,y-142,480,y,'e1b873',1,2.74)
    for k1 in [0,5]:
        x=52+k1;y=73+k1
        c.drawRect(s.Rect.MakeLTRB(x,y,454-k1,857-k1),paint('962c23',.9,1.3))
    for j in range(6):
        x=63+63*j;ln(x,145,x,844,'a8412f',.35,1.23)
    for j in range(4):ln(57,147+179*j,448,147+179*j,'9b3422',.68,.74)
    label('梁氏世系',250,128,34,'542419',1,12,'STKAITI',False)
    for j,ident in enumerate(['十七世','十八世','十九世']):
        for a,ch in enumerate(ident):label(ch,415,195+179*j+a*38,24,'95341e',1,1,'STKAITI',False)
    for j,nm in enumerate(['梁守义','梁承礼']):
        for i,ch in enumerate(nm):label(ch,254,189+179*j+42*i,42,'261a1e',1,0,'STXINGKA',False)
        ln(254,281+179*j,254,322+179*j,'883023',.97,1.7)
    label('梁',254,565,59,'311e1c',1,0,'STXINGKA',False)
    xx,yy=newName(progress,221,581,.65)
    if hand:
        _,_,lift,force=brushMove(progress)
        x=xx+109*fall+lift*3.7;y=yy-163*fall-14*lift
        ang=12.7+1.8*cos(1.3*t)+.069*(xx-256)+1.3*lift
        strength=(1-fall)*(1-.69*lift)
        push(x+3.7+lift*6,y+4.5+lift*14,.76,ang+5)
        for n in (.5,1,1.6):
            ln(0,-4,0,-174,'5c231d',.06*strength,n*13)
            ov(56,-174,80+n*6,51+n*9,'54201a',.049*strength)
        pop()
        ov(x+2+lift*3,yy,2.1+5*lift,1.4+1.1*lift,'4c2018',.44*strength)
        oldhand(t,x,y,.76,ang,True,force*(1-fall))
    if gather:
        r=4+3*sin(t*2.9)
        ov(xx+2,yy-1,r*gather,r*gather,'211820')
        ln(254,657,254,657+169*gather,'26181e',.91,.72)
        for n in range(9):
            h=sat(gather*10-n)
            if h:
                push(254,667+n*19,.041*h,-5*sin(t+n));shadePerson(t,n,0,.99);pop()
    rect(54,733,396,137,grad(0,731,0,875,('6b4331',0),('3f1617',.27)))
    glow(146,183,226,'ffb459',.1)
def forefather(t):
    # The same family palette, an elder with white temple hair and copper spectacles.
    cam(270,455,1.36+.18*E(0,5,t))
    board(t,1,1)
    push(254,482+12*sin(.77*t),1.18,2-8*E(.2,3.7,t))
    path('M-220 572 L-174 170 Q-163 118 -49 97 L44 97 Q156 125 170 173 L205 578Z',grad(-139,137,176,375,'3b3132','25232b','101526'))
    path('M-54 86 L3 133 L37 91 L47 99 L-1 159 L-62 98Z','9d8456')
    for j in range(5):ln(-10,180+j*31,18,180+j*31,'b89963',.78,3);ov(15,179+j*31,3.6,4,'705339')
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M43 98 Q125 105 160 164 Q111 114 57 118Z','ffb35b',.32)
        path('M37 100 L43 125 L4 167 L0 284 M15 166 L21 368','b48b51',.62,1.92)
        path('M106 154 Q125 181 132 316 L140 185 L152 318 L130 516 L98 361Z','16121c',.54)
        pop()
    hair=grad(-117,-130,87,16,'a99778','514748','221e2a')
    ov(-3,-39,108,129,hair)
    for d in (-1,1):ov(d*93,17,17,31,'af6043')
    path('M-93 -82 Q-3 -147 88 -81 Q101 -33 90 27 Q71 112 0 119 Q-67 110 -89 41Z',grad(-85,-79,65,106,'b16649','eda770','b6603c','82412f'))
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M94 0 Q105 -7 106 17 Q105 32 97 33 Q98 21 91 10 Q102 9 100 0','743024',.66)
        path('M100 -7 Q117 2 104 36','ffc572',.74,1.6)
        pop()
    glow(-28,0,95,'ffc991',.36)
    path('M-91 -51 Q-46 -48 -18 -77 Q14 -65 55 -64 L79 -22 L90 -61 L64 -110 L-32 -122 L-93 -77Z','72251f',.32)
    path('M-99 9 Q-104 -123 7 -143 Q122 -129 92 5 L71 -57 L61 -74 Q14 -79 -14 -93 Q-35 -65 -76 -68Z',hair)
    path('M-97 3 Q-112 -89 -65 -102 Q-33 -120 -13 -94 Q-26 -69 -65 -68 L-76 -71 Q-89 -51 -88 20Z',hair)
    path('M-98 -56 Q-81 -150 26 -136 M71 -110 Q104 -65 97 -10','ffd18b',.84,1.72)
    for j in range(10):
        stroke(-25+2*j,-137+j,-30+2*j,-117+j,-41-3*j,-96-j*.5,-77-2*j,-78+3*j,'ebce89',.43,.73+.31*cos(2.75*j))
        stroke(-22+2*j,-125-j,9,-95-j*2,62+2*j,-93-2*j,76+2*j,-67+3*j,'d9bf99',.42,.77+.31*sin(j*3.39))
    for i in range(3):
        stroke(-47,-62+i*12,-32,-68+i*12,18,-64+i*12,39,-60+i*12,'91452c',.73,1)
    for d in (-1,1):
        push();c.scale(d,1)
        path('M9 -21 Q45 -51 75 -25 Q57 -32 19 -10Z','c2ab83')
        push(39,11,1);c.scale(1,max(.029,1-.98*flash(t,2.13,.157)))
        path('M-21 0 Q-4 -12 21 -2 Q2 9 -21 0','f1b678',.93)
        xx=-1+3*d*(1-E(1.81,2.55,t))
        ov(xx,1,6.4,6.91,'382027');ov(xx,2.41,4.96,4.31,'2a1619')
        ov(xx-2*d,-.15,1.5,1.65,'ffedba')
        pop()
        stroke(18,10,27,4,41,0,62,8,'421c1c',1,3.54)
        path('M11 -20 Q27 -28 58 -31 M27 -14 Q48 -29 71 -24','f5d891',.86,1.16)
        path('M16 -4 Q34 -15 62 -2 M12 47 Q31 52 32 69 M38 25 Q53 30 65 22','91412e',.72,1.24)
        glow(66,33,37,'942624',.29)
        path('M30 20 Q49 32 67 17 M74 10 L84 13 M65 19 L81 26 M34 50 Q59 61 61 84','8e3f28',.86,1.66)
        ov(40,17,32,28,'f1e5bd',.109);ov(40,16,33.4,29,'432322',1,3.83);ov(40,16,32.7,28.6,'f3c481',.87,1.43)
        ln(71,7,98,-6,'523027',1,3.12)
        dl=E(.1,3.2,t)*6
        ln(47+dl,3,55+dl,-4,'fff6be',.67,2.1)
        ln(47+dl,-1,52+dl,-5,'fff6be',.57,.76)
        path('M4 65 Q40 46 66 81 Q56 76 52 76 Q64 87 70 92 Q49 79 31 81 L37 84 Q20 83 7 76Z',hair)
        for j in range(9):stroke(9+3*j,65+cos(j)*3,26+1.6*j,64,35+j,70+sin(4*j),26+4.2*j,78+2*cos(.47*j),'dfc888',.48,.89)
        pop()
    path('M-8 12 Q0 4 8 12 M-2 17 L-9 44 Q-6 51 8 43 M-23 84 Q-1 76 21 83','5c2920',.97,2.65)
    path('M-39 95 Q-2 104 37 95 Q28 160 -3 183 Q3 169 0 157 L-7 174 Q-34 155 -39 95Z',hair)
    for i in range(14):
        v=-31+i*4.6
        stroke(v,99+3*sin(i),v*.71,110+i%3,v*.76,141+9*sin(i),v*.43,165-abs(v)*.85+7*sin(i*2.38),'ceb990',.65,.67+.49*sin(i*4.3))
    path('M7 36 L27 37 Q27 53 7 55 M-9 46 L-4 47 Q-3 54 9 48','7f3622',.38)
    ov(-8,36,2.1,4.3,'ffc784',.85)
    path('M-55 84 Q-73 78 -84 43 M-43 -26 Q-54 -37 -69 -29','ffc071',.85,1.31)
    pop()
    oldhand(t,345-69*E(.2,4.75,t),745+43*E(.3,5.43,t),.998,13+4*cos(.91*t))
    glow(98,576,287,'ff9934',.28+.05*cos(4.1*t));pop()
