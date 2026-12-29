# 二集发行修订。窗光、笔锋与蛋壳投影同各自的物件联动。
standardGrip=grip
def grip(t,idx,x,y,k,lift=0,close=0,angle=0,show=''):
    # 小臂移动时，指腹对纸边略微施压。卡片被另一条手臂压住时留一道投影。
    press0=.18*flash(t,10.56+4.16*idx,.32)+.21*flash(t,29.06+.4*idx,.52)
    if 26.88<t<31:
        push(x+6,y-lift+11,k,angle)
        rect(-58,-151,119,302,'351e25',.16,7)
        pop()
    standardGrip(t,idx,x,y,k,lift,close+press0,angle,show)
baseBabyLight=babyLight
def babyLight(t,bright=1):
    baseBabyLight(t,bright)
    z=windClock(t)
    c.save();c.clipRect(s.Rect.MakeLTRB(0,143,540,885))
    for i in range(5):
        X=81+123*i+21*sin(z*1.7+i)
        Y=601-112*cos(1.43*z+i*4.3)
        ginkgoShadow(z+i,X,Y,.62+.17*sin(i),71+44*sin(z*.96+i),.13*bright,'422023')
    pop()
    glow(336+109*sin(z*.71),462+46*sin(z*1.19),147,'ffe992',.11*bright)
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
        # 湿墨在笔锋离纸后留下细小的高光，下一笔开始时渐暗。
        if progress>0 and progress<1:
            j=min(15,int(progress*16));h=progress*16-j
            ex,ey=pointOn(j,min(1,max(0,(h-.08)/.63)))
            ov(221+ex*.65-.35,581+ey*.65-.54,1.06,.47,'bf9b6a',.47*E(.03,.29,h)*E(1,.69,h))
        ang+=.37*force-.36*lift
        push(x+3.7+lift*6,y+4.5+lift*14,.76,ang+5)
        for n in (.5,1,1.6):
            ln(0,-4,0,-174,'5c231d',.06*strength,n*13)
            ov(56,-174,80+n*6,51+n*9,'54201a',.049*strength)
        pop()
        ov(x+2+lift*3,yy,2.1+5*lift,1.4+1.1*lift,'4c2018',.44*strength)
        oldhand(t,x,y,.76,ang,True,force*(1-fall))
    if gather:
        r=3.6+1.2*sin(t*2.9)
        ov(xx+2,yy-1,r*gather,r*gather,'211820')
        ln(254,657,254,657+169*gather,'26181e',.91,.72)
        for n in range(9):
            h=sat(gather*10-n)
            if h:
                push(254,667+n*19,.041*h,-5*sin(t+n));shadePerson(t,n,0,.99);pop()
    rect(54,733,396,137,grad(0,731,0,875,('6b4331',0),('3f1617',.27)))
    glow(146,183,226,'ffb459',.1)
def dining(t,phase,mode=0):
    # A low reverse angle, with the bowls kept in the same screen positions on the cut.
    cam(270,428,1.18);board(t,2);pop()
    glow(87,374,284,'fff5cb',.32)
    rect(-5,553,561,427,grad(0,552,0,981,'e39a4f','b66c31','834022','361d22'))
    for j in range(9):
        y=557+34*j+2.7*j*j
        ln(-8,y,550,y+7,'65231e',.61,1.31);ln(-8,y+1,549,y+8,'ffcf7b',.71,.83)
        for i in range(4):stroke(-10,y+8+5*i,132,y+12+6*i,334,y+4+4*i,557,y+18+4*i,'682b1a',.28,.85)
    glow(340,552,197,'ffce66',.47)
    y=590
    for i,bx in enumerate((141,399)):
        ceramic(t,bx,y,.98,1-i);bowlInside(bx,y,.98)
    if mode==0:
        for n in (0,1):
            v=phase-2.29*n
            if v<-.17:continue
            p=E(-.18,1.21,v)
            reach=1-E(1.32,2.12,v)
            x=399+(-1 if n==1 else 1)*43+(1-p)*(-84-66*n)
            yy=563-655*(1-p)+3.3*flash(v,1.24,.12)-1.6*flash(v,1.39,.13)
            eggCarrier(t,x,yy,14*(-1 if n else 1)+12*(1-p),reach,0,1 if not n else -1)
    else:
        if mode==1:
            p=E(1.82,5.24,phase)
            u=E(1.26,2.57,phase);v=E(4.27,5.68,phase)
            reach=E(.13,1.31,phase)*(1-E(6.03,7.28,phase))
        elif mode==2:p=0;u=v=reach=0
        else:p=1;u=v=1;reach=0
        ov(441-44*E(.04,.56,p),580,30,9,'672824',.36)
        redEgg(443-44*E(.04,.56,p),563,.78,14-14*E(.04,.56,p)+7*sin(21*p)*sin(p*pi))
        x=356-215*p
        yy=563-175*(u-v)-26*sin(pi*p)+5*flash(phase,5.61,.115)
        eggCarrier(t,x,yy,-12*(1-p)+5*sin(3.4*phase)*sin(pi*p),reach,1,1)
    for i,bx in enumerate((141,399)):bowlFront(t,bx,y,.98,1-i)
    c.save()
    c.clipRect(s.Rect.MakeLTRB(75,365,478,672),s.ClipOp.kDifference)
    drifting(t,6,.73);pop()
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
    if 362<y<586:
        ov(x+9+19*E(567,400,y),584,27+16*E(567,400,y),7+5*E(567,400,y),'74251d',.195*E(362,424,y))
    redEgg(x,y,.78,eggAng)
    # 只在壳面和手指接触时落下掌影。
    if reach>.72:
        push(x,y,1,eggAng)
        c.save();c.clipPath(s.Path().addOval(s.Rect.MakeLTRB(-39,-48,39,48)),doAntiAlias=True)
        ov(4,-34,46,28,'610f1e',.34*hand);pop();pop()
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
