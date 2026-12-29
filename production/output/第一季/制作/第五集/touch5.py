# 局部坐标从腕心起，拳尖为 (95, -8)。两拳接触时只允许软组织的微小回弹。
def flowerCuff(t,x,y,k,theta,who,extend=False):
    push(x,y,k,theta)
    cloth=[kidCloth(0),kidCloth(1),('321b26','612b2b','925037','744032','391f2b'),('482127','934733','be5534','a13c2c','521e25')][who]
    if extend:
        st='M-41 9 L-52 48 Q-66 143 -72 510 L81 510 Q77 205 45 17Z'
        strokeFill(st,grad(-58,39,61,52,*cloth),'2f1620',1.87)
        path('M-50 41 Q-25 60 41 47 Q11 64 -37 55 L-55 107Z M38 43 Q21 94 35 142 Q5 111 38 43Z','200e1c',.24)
        path('M-41 53 Q-47 79 -48 118 M-33 53 Q-21 57 -8 56 M46 45 Q52 70 54 111','ffd090',.67,1.5)
        if who!=1:
            for j in range(9):
                stitch(-29+55*((j+1)%2)+sin(j*73)*7,75+31*j,.49 if who==0 else .7,22*j,'e9c791' if who>0 else 'a9c7aa',.78)
    if who!=2:cuff4(0,0,1,0,who,0)
    else:
        st='M-42 -4 Q0 5 42 -5 L46 33 Q1 45 -47 31Z'
        strokeFill(st,grad(-47,14,45,15,*cloth),'46232a',1.47)
        path('M-42 -2 Q0 9 41 -3 L41 4 Q2 15 -42 5Z',grad(-41,1,42,5,'8e482f','f8cc7b','ae5d32'))
        path('M-42 7 Q0 18 42 7 M-43 25 Q0 38 43 26 M-45 30 Q0 42 44 31','ffd389',.85,1.43)
        for j in range(-2,3):stitch(16*j,22-j*j*.71,.47,12*j,'ffc572',.88)
    pop()
def bumpFist(t,x,y,k,rot,side,old=False,press=0,extend=True,relax=0):
    # 背侧三分之二视角。指甲转向掌心，只有拇指甲朝向镜头。
    push(x,y,k,rot);c.scale(side,1)
    dark='7e3328' if not old else '723126'
    tone=['d27648','ffce89','ffdba1','eda368','cf6b44'] if not old else ['ac533a','e69c64','edb67c','d88853','b65b3f']
    c.save();c.scale(1-.037*press,1+.023*press)
    skin=grad(38,-42,48,44,*tone)
    st='M-21 -24 L8 -27 Q28 -39 44 -39 Q53 -46 70 -42 Q87 -40 89 -28 Q91 -23 87 -19 Q99 -13 93 1 L89 6 Q94 16 81 24 Q84 35 70 39 Q48 46 23 32 Q12 26 -17 27Z'
    strokeFill(st,skin,dark,1.38)
    c.save();c.clipPath(shape(st),doAntiAlias=True)
    path('M-21 14 Q-2 20 29 19 Q49 37 95 22 L99 51 L-21 49Z','a94731',.24)
    path('M-9 -25 Q26 -25 41 -41 L48 -36 Q32 -22 -14 -17Z','fff0bb',.48)
    path('M27 4 Q51 -4 68 -1 Q42 3 27 10 M33 16 Q55 14 70 21 Q47 18 33 22','b9653d',.25)
    # 每指独立成弧，前缘留一圈暖色反光。
    for j,(ax,ay,w,h) in enumerate([(83,-28,12,11),(88,-9,12,12),(84,12,12,9.1),(73,29,14,9)]):
        glow(ax-6,ay-2,18,'ffdb8c',.4)
        stroke(ax-16,ay-h*.55,ax-7,ay-h-3,ax-.4,ay-h*.56,ax+1.7,ay-1,'ffe7a8',.74,1.35)
        stroke(ax-10,ay-6,ax-6,ay-4,ax-7,ay-2,ax-8,ay+1,'aa482d',.49,.95)
        if old:ln(ax-6,ay-4,ax-6.5,ay-.37,'99442a',.56,.72)
    pop()
    path('M87 -19 Q81 -21 69 -17 M89 6 Q80 3 67 5 M81 24 Q73 20 61 22','843427',.93,1.27)
    path('M59 29 Q63 34 62 37 M77 9 Q79 14 75 16 M84 -13 Q85 -9 83 -6 M19 24 Q23 26 27 27','ad5132',.64,.86)
    if old:
        path('M10 -3 Q30 -8 43 -2 M11 3 Q25 1 44 6 M13 17 L33 22 M49 28 L55 31 M29 13 L35 11','98402d',.43,1.05)
        for x0,y0 in [(35,2),(29,17),(16,4),(45,28),(9,16)]:ov(x0,y0,1.1,.78,'99472e',.61)
    # 拇指沿食指近节外侧合拢，握紧时略转向内。
    push(7,-10,1,3*press-6*relax)
    p='M5 -14 Q18 -29 39 -37 L58 -38 Q68 -38 70 -30 Q72 -22 58 -18 L43 -16 Q38 -4 21 2Z'
    path('M12 -4 Q24 -33 56 -23 L70 -14 Q60 -10 46 -10 Q36 3 18 5Z','913623',.24)
    path(p,grad(38,-37,37,4,*tone[:4]))
    path('M5 -14 Q18 -29 39 -37 L58 -38 Q68 -38 70 -30 Q72 -22 58 -18 L43 -16 Q38 -4 21 2',dark,.93,1.31)
    nail(59,-28,11.67,14.2,85,old,.95)
    path('M41 -34 Q38 -31 42 -26 M38 -33 L38 -28 M30 -9 L24 -6 M6 -7 L16 -15','aa5033',.75,.93)
    path('M12 -17 Q34 -35 48 -35 M65 -33 L67 -31','ffe5a1',.91,1.42)
    pop();pop()
    flowerCuff(t,-2,0,.87,90,2 if old else 0,extend)
    pop()
def bumpClose(t,z,near=0):
    # 同步计算两拳前缘，靠近、轻触、离开。第一个动作由孩子发起。
    board(t,2,.16)
    push(270,454,1.49)
    c.translate(-270,-454)
    a=E(.0,1.13,z);b=E(.73,2.33,z)
    c0=flash(z,2.38,.16)+flash(z,3.53,.16)
    space=(1-b)*143+26*gl(z,2.45,3.53,.38)+E(3.83,5.16,z)*96
    X=267-104*(1-a)-space*.31
    R=266.31+space*.69
    y=474+1.72*sin(t*2.01)
    v=.93
    bumpFist(t,X-94*v+2.5*c0,y+6-5*c0+7*(1-a),v,2.07,1,True,c0,True,.2)
    bumpFist(t,R+94*.69-2.1*c0,y+7+54*(1-b)-1.69*c0,.69,-1.87,-1,False,c0,True,.31)
    pop()
def shad5(a=1,colr='101327'):
    p=s.Paint(Alphaf=a);p.setColorFilter(s.ColorFilters.Blend(col(colr),s.BlendMode.kSrcIn))
    c.saveLayer(None,p)
def fingertouch(t,x,y,k,angle,side=1,p=0,who=1):
    # 输入的是食指指腹的接触点，手腕由此反算。
    push(x,y,k,angle);c.scale(side,1)
    push(36.7,129-2.1*p)
    hand4(t,0,0,1,0,1,.036+.04*p,.01,.92-.08*p,who>1)
    flowerCuff(t,0,0,1,0,who,True)
    pop();pop()
