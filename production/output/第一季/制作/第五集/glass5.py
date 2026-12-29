# 水位线在世界坐标中保持水平；瓶沿、流光、液面和指尖分层。
def wave5(t,x1,x2,h,amp=3,seed=0,rate=2.2,long=41):
    return [(L(x1,x2,i/54),h+amp*(.72*sin(L(x1,x2,i/54)/long+t*rate+seed)+.33*sin(L(x1,x2,i/54)/long*2.21-t*rate*.73+seed))) for i in range(55)]
def rim5(t,X,Y,r,k=1,opacity=1):
    ov(X,Y,r,k,'c9faff',.45*opacity,.93)
    stroke(X-r,Y,X-r*.66,Y-k*1.42,X+r*.44,Y-k*1.3,X+r,Y,'cdf6ff',.88*opacity,1.2)
    stroke(X-r,Y,X-r*.66,Y+k*1.4,X+r*.45,Y+k*1.21,X+r*.88,Y+.32*k,'ace8ec',.6*opacity,.88)
def jar5(t,x,y,k,water=.07,rot=0,light=.5,shake=0,glint=0,label5=1):
    push(x,y,k,rot)
    st='M-27 -94 L-27 -69 C-27 -53 -57 -57 -61 -27 Q-65 -2 -61 57 Q-62 72 -47 78 Q0 91 47 78 Q62 72 61 54 Q66 3 61 -27 C59 -52 27 -55 27 -69 L27 -94Z'
    c.save();c.clipPath(shape(st),doAntiAlias=True)
    path(st,grad(-65,0,66,0,('36576b',.77),('c9ffff',.24),('20495b',.38),('1b3a55',.27),('acd5e2',.26),('142f49',.84)))
    path('M-49 -45 C-67 -8 -55 58 -48 68 Q-35 20 -37 -31Z M29 -44 Q53 -27 37 31 L50 65 L61 -22Z','c7faff',.13)
    ov(0,69,56,12,'aef0f2',.3)
    if water>0:
        push(0,0,1,-rot)
        h=72-171*water
        a=.52+shake*3.05
        contour=wave5(t,-82,83,h,a,.13,4.8,14.4)
        poly(contour+[(87,132),(-86,132)],grad(3,h,3,99,('49b8c9',.62),('157897',.75),('104867',.91),('99dfd2',.9)))
        poly(contour,'d1fcff',.84,1.09)
        for j in range(6):
            u=t*1.3+j
            xx=44*cos(13.3*j)+2*sin(u);y0=h+4+2.3*j+2*sin(u)
            ln(xx-13,y0,xx+9+6*cos(1.83*u),y0,'ddffff',.39+.29*sin(u),.83)
        for j in range(12):
            x0=48*sin(12+j*16);y0=h+2+(130-17*j-12*t)%126
            ov(x0,y0,.68+j%3*.36,.73+j%3*.37,'c3f5f0',.48,.59)
        if water>.14:glow(-32,h+7,31,'d2ffff',.37+.17*sin(3.3*t))
        pop()
    path('M-55 63 Q10 80 56 60 L58 72 Q0 96 -58 74Z','cdf6f0',.31)
    pop()
    path(st,'123346',.72,3.03);path(st,'a6d0d8',.93,1.54)
    path('M-59 -14 C-59 -54 -31 -43 -24 -64 M-58 -6 Q-60 18 -56 44 M39 -50 Q62 -42 58 -14 M58 -7 L58 23 M-54 71 Q-42 79 -21 78','f4fffb',.88,1.53)
    path('M-51 -22 Q-48 -38 -36 -38 Q-47 -22 -44 -4 L-52 2Z M-51 11 L-46 9 L-46 38 L-49 47Z M37 -42 L47 -34 L51 -21Z','fffbcc',.72)
    ln(-53,14,-53,24,'fffcd4',.68,1.34)
    ov(44,35,2.23,7.87,'c7f7eb',.68)
    ov(0,72,52,8,'e3ffff',.45,1.08)
    path('M-25 -80 Q-3 -75 26 -80','264453',.88,2.1)
    if label5:
        path('M-26 -78 Q0 -71 27 -78 L27 -72 Q0 -66 -26 -72Z',grad(-26,-75,27,-73,'6a1b21','f0471e','ae201a','632127'))
        path('M-26 -77 Q-9 -71 19 -76','ff9754',.76,1.11)
        push(16,-73,1,6.3*sin(t*1.62)+14*shake)
        path('M0 0 Q11 2 16 27 M1 0 Q34 -12 21 2 Q16 7 1 0Z','ad3021',1,2.17)
        starpaper(16,29,11.91,11,.31);pop()
    path('M-32 -97 L-32 -89 Q0 -77 32 -89 L32 -97Z',grad(-32,-94,32,-89,'527c85','e1f5e2','6caaaa','e7ffff','447184'))
    ov(0,-97,32.44,6.6,'d4f4e4')
    ov(0,-97,28.67,4.99,grad(0,-102,1,-91,'28465e','0e2d44','92d3d5'))
    rim5(t,0,-97,31.8,6.01)
    ln(-19,-91,3,-90,'f8fff2',.84,1.19)
    glow(-42,-20,42,'9af8f8',.19*light)
    star(-24,-98,2.38,glint)
    pop()
def hold5(t,d,phase,front=False,carry=1):
    # 掌根放在瓶后；拇指在瓶前；另外四指绕向不可见的背面。
    push();c.scale(d,1)
    q=phase
    if not front:
        st='M112 25 L94 19 C82 9 78 0 66 -5 Q46 -15 35 0 L32 38 Q29 56 44 69 Q52 75 73 75 L105 83Z'
        strokeFill(st,grad(53,-2,81,81,'f9b470','eb9256','ae4b31'),'873425',1.48)
        for j in (3,2,1,0):
            push(53,3+j*15.9,.99-.054*j,-10+5*j)
            st='M-30 5 Q-36 -5 -23 -9 L0 -10 Q22 -11 21 2 Q21 11 1 10 L-18 9 Q-29 11 -30 5Z'
            strokeFill(st,grad(-9,-11,0,12,'ffdb91','ecab68','b25b39'),'813527',1.36)
            path('M9 -8 Q23 -3 17 2 M0 -5 L-3 5 M5 -3 L3 3','a24c33',.82,.93)
            pop()
    else:
        push(1.83*(1-q),3*(1-q),1,1.19*(1-q))
        # 背侧指关节只从瓶边露出。食指和拇指之间保留虎口。
        path('M65 11 Q80 14 84 28 L100 36 L94 76 Q76 75 64 64 Q53 55 53 37Z',grad(56,12,79,69,'f4bb73','f3ab64','cb673f'))
        st='M87 63 Q71 71 60 59 Q53 53 52 44 Q46 30 26 16 Q14 9 20 0 Q26 -10 40 -3 L63 12 Q76 16 79 29 L84 40Z'
        path('M62 67 Q50 58 47 44 L23 22 Q11 9 18 2 L73 29Z','391625',.29)
        path(st,grad(27,3,61,54,'ffe09a','ffbf78','e48f51','cf7041'))
        path('M87 68 Q73 71 60 59 Q53 53 52 44 Q46 30 26 16 Q14 9 20 0 Q26 -10 40 -3 L63 12 Q76 16 79 29','863027',.93,1.42)
        nail(31,6,13.33,16.95,-52,False,.92)
        path('M44 23 Q51 21 54 14 M49 26 L54 21 M65 49 Q71 42 78 42 M62 59 L70 63','ab5031',.8,1.17)
        path('M20 2 Q27 -7 37 -2 M40 1 L58 14 M66 19 Q74 24 74 29','ffedaf',.9,1.79)
        pop()
        flowerCuff(t,91,55,.73,-61,0,not carry)
    pop()
def both5(t,x,y,k,level,theta=0,brace=1,carry=True,drop=0,apart=0):
    push(x,y,k,theta)
    for d in [-1,1]:
        push(apart*d,apart*.36,1,d*min(16,apart*.41));hold5(t,d,brace,False,carry);pop()
    jar5(t,0,0,1,level,0,.75,.37*(1-brace)+.81*drop,.2+.5*drop)
    for d in [-1,1]:
        push(apart*d,apart*.36,1,d*min(16,apart*.41));hold5(t,d,brace,True,carry);pop()
    pop()
def gather(t,up,level,drop=0,blink=1,flow=.47,angle=0,grip=1):
    # 脸颊和瓶口的投影接近同一竖线；手腕与瓶子使用相同位移。
    x=-2-36*up;y=264-100*up;scale=.642
    path('M-76 212 L-86 500 L-3 500 L0 306 L7 499 L86 499 L79 215Z',grad(-78,272,77,273,'121826','29364a','151c2b','314054','181928'))
    for d in (-1,1):
        shoulder=(67*d,119)
        elbow=(113*d-7*up,228+43*(1-up)+3*cos(t*3.32+d))
        ribbon4(shoulder,(94*d,131),elbow,27,22,kidCloth(0),'44222a')
    torso(t,0,.06)
    cherub(t,0,-1.27,4.32,.01,.68,0,.06+.044*cos(8*t),.95,flow,angle,up,0,blink)
    for d in [-1,1]:
        elbow=(113*d-7*up,228+43*(1-up)+3*cos(t*3.32+d))
        wrist=(x+d*91*scale,y+55*scale)
        ribbon4(elbow,((elbow[0]+wrist[0])/2+15*d,(elbow[1]+wrist[1])/2+9),wrist,22,17.4,kidCloth(0),'301b29')
        stitch(elbow[0],elbow[1],.4,-9,'beceaf',.72)
    both5(t,x,y,scale,level,0,grip,True,drop)
