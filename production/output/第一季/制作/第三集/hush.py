# 《摇篮曲》两户人家：阿照与母亲，阿衡与父亲。一墙之隔，节拍由分到合。
def yard(t,night=0,warm=1,sleep=0,cast=True):
    board(t,2,.29+night*.49)
    # 晚风吹过花枝，下方窗台的家庭剪影可以在远景里辨认。
    if cast:
        for j in range(2):
            X=[117,466][j];Y=[503,516][j]
            c.save();c.clipRect(s.Rect.MakeLTRB(X-49,Y-105,X+48,Y))
            push(X,Y,.163,-2+3*j)
            c.translate(-270,-786)
            rect(-55,85,653,745,grad(-90,323,91,801,'965528','ffda7c','ce833f'))
            family(t,2-j,201+131*j,329+37*sleep,1.13,(-1 if j else 1)*(7+17*sleep),.58*(1-sleep),bool(j),sleep)
            boxcradle(t,270,805,.94,bool(j),0,0,1-.87*sleep,sleep,0,1.8*j*(1-E(25,36,t)))
            pop();pop()
            ln(X-47,Y+1,X+50,Y+1,'c1905c',.98,2)
            ln(X-47,Y+3,X+50,Y+3,'4a2831',1,3)
            glow(X-4,Y-53,92,'ffcc6a',(.21+.026*cos(t*2+j))*warm)
    for j in range(11):
        x=4+(j*148+t*22+54*cos(j+t*.85))%588-35;y=(j*79+t*(19+j%4*8))%891+203
        tiltPetal(x,y,.32+.29*cos(j)**2,54*j+t*52,.85*(1-.45*night))
    airkin(t,28,.92)
    if night:tint('0c1d3a',.22*night)
def moth(t,x,y,k,halo=1,theta=0):
    # 一只萤火虫，在两扇窗之间来回，只有起飞时能看清翅脉。
    push(x,y,k,theta)
    a=(.66+.28*cos(t*4.21)) *halo
    glow(0,-1,62,'ffc73a',.71*a)
    glow(0,-2,24,'fff382',.88*a)
    for side in (-1,1):
        push(-4,0,1,(24+26*sin(t*25))*side)
        c.scale(1,side)
        path('M0 0 Q1 -12 16 -14 Q25 -17 21 -10 Q12 -4 0 0','e6ffdc',.49)
        path('M1 -1 Q3 -9 17 -12 M8 -6 L15 -7','fff8ca',.84,.68);pop()
    ov(-6,0,4.2,3.8,'5b3d20')
    ov(1,0,6.6,4.2,'e99b30');ov(3,0,5.1,3.82,'fff699');ov(2,-1,3,2.24,'ffffdd')
    pop()
def bridgeLight(t,z):
    v=E(.03,5.7,z)
    floatcam(z,.05,5.62,140,466,1.96,401,454,1.98)
    yard(t,.2,.76,0)
    x=123+318*v
    y=445-152*sin(pi*v)+12*sin(z*2.83)
    for i in range(1,18):
        v0=E(.03,5.7,z-.045*i)
        px=123+318*v0;py=445-152*sin(pi*v0)+12*sin((z-.045*i)*2.83)
        glow(px,py,7,'ffeb75',.48*(1-i/18))
    moth(t,x,y,.84,1,179+41*cos(pi*v));pop()
def within(t,j,night=.33):
    if j:
        board(t,1,.57+night*.43)
        glow(35,325,261,'ffb576',.217-.044*night)
    else:
        freshwood(t,0)
        tint('122142',.42+.34*night)
        glow(489,442,164,'ff9c43',.53+.07*sin(4*t))
        glow(246,332,171,'ffe096',.26-.147*night)
    tint('341728',.07)
    airkin(t,13,.63)
def singing(t,j,close=0,doze=0,child=0,croon=0,listen=0,eye=0,cry=0):
    d=1 if not j else -1
    lock=E(25.6,36.84,t)
    phase=2.67*j*(1-lock)
    a=sin(2.49*t+phase)
    b=cos(2.49*t+.32+phase)
    within(t,j,.2+.67*doze)
    # 人物靠向内侧，左右镜头在眼神和摇篮摆幅上衔接。
    bow=(7+9*doze+2.33*b+6*listen)*d
    x=270-d*(52+11*doze)+a*4.7
    y=298+51*doze+6*cos(.64*t)
    family(t,2-j,x,y,1.21+.26*close,bow,croon*(.62+.2*sin(t*2.81)),bool(j),doze,3.61*d*listen)
    rock=(1-.93*doze)*(.69+.47*croon)
    # 横木的视差处在衣襟和孩子中间。
    boxcradle(t,270+6*d,841,.929,bool(j),eye,L(-3.35*d+3.3*cos(t*.8),5.59*d,E(49.5,51.68,t)),rock,child,cry,phase)
    glow(270-d*164,487,191,'ffdd84',.142+.057*sin(1.44*t))
    if doze:tint('0c1938',.16*doze)
def twoHomes(t,dozeA,dozeB,asleep,girl,boy,listen=0):
    # 双窗平行剪辑。画幅向内收紧，保留中间的窗框。
    for j in (0,1):
        side=-1 if j==0 else 1
        c.save()
        c.clipRect(s.Rect.MakeLTRB(270+min(0,side*281),-10,270+max(0,side*281),983))
        push(270+side*134,469,.848)
        c.translate(-270,-475)
        rect(-143,-190,880,1380,'211622')
        singing(t,j,.02,[dozeA,dozeB][j],asleep,[girl,boy][j],listen,0)
        pop();pop()
    for j in (-1,1):
        push(270,0);c.scale(j,1)
        rect(0,0,7,969,grad(0,0,7,0,'301821','89502c','241622'))
        ln(6,92,6,814,'e8a961',.58,.93)
        pop()
    for y in (74,863):
        rect(-21,y,581,25,grad(0,y,0,y+26,'130f1c','74442a','392123','151522'))
        for j in range(8):
            x=-11+83*j
            ln(x,y+3,x+69,y+3,'f7d688',.41,1.14)
    vignette(.81)
    moth(t,269+15*sin(.69*t),418+71*cos(.7*t),.41,1,81)
def cradleDetail(t,j,z,rest=0):
    u=E(.2,3.62,z)
    cam(271+7*cos(.45*z),404-29*u,1.16+.13*u)
    clothtop(t,1)
    baby(t,271,367,1.58,.12+.09*u,0,(1-rest)*(1-.98*flash(z,1.42,.115)),(1-j*2)*(4.6*u-2.1),(-1+j*2)*(3+3*u),bool(j))
    tint('161533',.14+.14*rest)
    glow(151+220*j,437,234,'ffe78e',.26+.09*cos(2.38*t))
    moth(t,167+173*j+54*cos(t*1.27),575+37*sin(t*1.36),.84,.99,-14+77*cos(t));pop()
def lanternMoon(t,z):
    v=E(.02,4.31,z)
    cam(342-36*v,149+92*v,3.5-1.17*v)
    yard(t,.26,1,.03,False)
    glow(358,58,72,'ffdc84',.32)
    pop()
    moth(t,472-365*v,556-177*sin(v*pi),1.09,1,-22+43*cos(z*.92))
    for i in range(4):tiltPetal((93+i*132+z*32)%601-23,733+74*cos(z+i)+30*z,.88+i*.24,i*76+87*z,.73)
def posterC():
    # 海报以中间院墙作分界，两个孩子的摇篮处在同一条水平线上。
    yard(1.86,.2,1,.76,False)
    rect(-10,507,560,488,grad(0,510,0,863,('0a1623',0),('0d1b27',.67),('201326',.97)))
    for j in (0,1):
        x=133+j*273
        boxcradle(4.2+j*.89,x,774,.548,bool(j),.11,(-1 if j else 1)*4,.73,.04)
    for j in range(6):
        glow(182+34*j,548-22*sin(j*.63),2.34+j*.37,'ffdf71',.89)
    moth(4,267,509,1.11,1,159)
    glow(261,574,187,'ffbd5b',.16)
    vignette(.66)
def visitC(t):
    if t<5:
        floatcam(t,0,5,270,480,1,261,454,1.16)
        yard(t,.12,.94,0)
        moth(t,267-126*E(.09,5,t),315+83*sin(.47*t),.68,.88,-42)
        pop();showTitle(t,2)
    elif t<9.76:
        z=t-5;u=E(.4,3,z)
        floatcam(z,0,4.76,267,443,1.15,244,411,1.31)
        singing(t,0,.31,0,.068*u,.87*E(.17,.66,z),0,0,.53*(1-u))
        pop();call('“月亮走过小石桥……”',z,.65,3.94)
    elif t<13.6:
        z=t-9.76
        cradleDetail(t,0,z)
    elif t<18.68:
        z=t-13.6;u=E(.1,1.23,z)
        floatcam(z,0,5.08,284,464,1.12,301,416,1.24)
        singing(t,1,.16,0,0,.82*u,1-u,.11,.51*(1-u));pop()
        call('“谁把灯笼挂树梢？”',z,.81,3.93)
    elif t<22.56:
        z=t-18.68;u=E(.01,2.04,z)
        cam(218+5*u,351,1.66+.084*u)
        singing(t,0,.71,0,0,.08,u,0)
        pop()
    elif t<28.48:
        z=t-22.56;bridgeLight(t,z)
    elif t<32.36:
        z=t-28.48;u=E(.12,2.64,z)
        cam(293,341,1.67-.2*u)
        singing(t,1,.62,0,.1,.93*E(.11,.61,z)*E(3.1,2.62,z),1-u,.06)
        pop();call('“我娘也唱这支。”',z,.27,3.32,698)
    elif t<36.63:
        z=t-32.36;lanternMoon(t,z)
    elif t<42.78:
        z=t-36.63;u=E(.21,4.33,z)
        floatcam(z,0,6.15,270,484,1,270,448,1.173)
        twoHomes(t,0,0,.17,.77,.76,.6-.6*u);pop()
        call('“月亮走过小石桥……”',z,.43,3.26)
        call('“谁把灯笼……”',z,3.77,2.35)
    elif t<46.51:
        z=t-42.78;u=E(.11,3.21,z)
        cam(233,379,1.54+.12*u)
        singing(t,0,.42,u,.17,(1-u)*.79,0);pop()
    elif t<50.52:
        z=t-46.51;u=E(.52,3.28,z)
        cam(308,383,1.51+.16*u)
        singing(t,1,.42,u,.18,(1-u)*.63,0);pop()
    elif t<55.54:
        z=t-50.52;u=E(2.31,4.74,z)
        floatcam(z,0,5.03,270,486,1.087,270,480,1)
        twoHomes(t,1,1,u,0,0)
        pop()
    elif t<60:
        z=t-55.54;u=E(.1,4.41,z)
        floatcam(z,0,4.46,265,451,1.31,270,480,1)
        yard(t,.47+.53*u,1-.39*u,1)
        moth(t,433-307*u,476-258*sin(pi*u),.65,.92-.48*u,-32*sin(z));pop()
    else:endcard(t-60,2);airkin(t,14,.53)
    end3(t,2)
