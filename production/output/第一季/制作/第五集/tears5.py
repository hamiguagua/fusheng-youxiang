# 纸上身 · 不许哭
def closeJar(t,z,setting=False):
    quietMoon(t);tint('0b1835',.29)
    if setting:
        arm=E(.21,1.73,z)
        space=E(2.08,3.74,z)
        h=.206;lift=1-arm;grasp=1-E(1.62,2.61,z)
    else:
        space=1-E(.1,1.99,z)
        lift=E(2.23,4.07,z)
        h=.014;grasp=E(1.25,2.35,z)
    sideTable(t,257,708,1.99)
    x=270+15*lift;y=520-138*lift+1.8*sin(4*t)*lift
    ov(269,676,112+28*lift,23+11*lift,'100f23',.62-.4*lift)
    both5(t,x,y,1.87,h,-2.45*lift,grasp,False,.27*flash(z,1.7 if setting else 2.82,.37),208*space)
    glow(103,636,155,'ffbd6c',.14)
def moonwall(t,z):
    c.drawImageRect(secondBG[0],s.Rect.MakeWH(540,960),s.SamplingOptions(s.FilterMode.kLinear))
    tint('162447',.64)
    glow(226,396,238,'f39747',.44)
    q=E(1.59,4.29,z)
    shad5(.69,'111628')
    older4(t,2,221-412*q,390-93*q-6*sin(z*5)*q,1.82+.25*q,7-14*q)
    pop()
    for x in [74,208,347,471]:
        rect(x,0,7,960,'0e192d',.72);rect(x-1,0,1,960,'d1a465',.48)
    for y in [132,290,550,774]:
        rect(0,y,540,8,'0e192d',.75)
    tint('0a152d',.23)
    call('“嘘，隔壁都听见了。”',z,.31,3.48)
def falling5(t,z):
    board(t,0,.58)
    h=E(.2,1.56,z);p=E(1.83,2.76,z);r=E(2.8,4.49,z)
    k=2.71+.39*p;yy=495-53*p;xx=267+5*cos(2*t)
    push(xx,yy,k)
    both5(t,0,0,1,.014+.068*p+.124*r,0,.96,False,.84*flash(z,1.71,.39)+.72*flash(z,3.11,.4))
    for u,l in [(z-.23,69),(z-2.16,58)]:
        if 0<=u<1.54:
            f=u/1.54;drop4(-1.4,-120+(l+120)*f*f,5.88,10.21,E(-.08,.21,u)*E(1.56,1.5,u))
        elif 1.54<=u<2.62:
            f=(u-1.54)/1.08
            rim5(t,-1,72-171*(.014+.068*p+.124*r),4+40*f,1+6*f,(1-f)**.74)
            for j in (-1,1):
                v=E(0,.49,f)
                drop4(j*(2+14*v),l-17*sin(v*3.14)-8*v,1.8,3.8,1-v)
    pop()
    tint('0b2144',.115)
def posterA():
    t=4.51
    quietMoon(t);tint('06152b',.19)
    glow(72,487,281,'d5623f',.47)
    glow(405,388,265,'98e4ff',.67)
    push(274,487,1.486)
    gather(t,.87,.53,.3,1,.99,1)
    drop4(-34,92,4.6,8,.96);pop()
    current5(t,765,1,1)
    glow(200,705,112,'53d6e8',.29)
    star(225,650,3.7,.98)
def visitA(t):
    if t<5:
        floatcam(t,0,5,311,389,1.49,264,461,1.09)
        quietMoon(t);sideTable(t,212,713,1.51)
        jar5(t,205,563,1.51,.014,0,.92,.04,flash(t,2.89,.22))
        pop();showTitle(t,0)
    elif t<9.35:
        z=t-5;v=E(.33,3.91,z)
        board(t,0,.61)
        sleevePortrait(t,264,444+23*v,2.09+.3*v,0,dx=1.2-2.2*v,dy=.6+3.8*v,hurt=.32+.52*v,tear=.16+v*.84,bl=blip(z,1.23,1.76,3.67),op=.08+.22*flash(z,2.23,.52)+.064*sin(10*z),angle=-2+4*v,shut=.48*flash(z,3.46,.4),nod=v)
        tint('0d2140',.109);glow(410,579,123,'fe9950',.17)
    elif t<13.54:
        z=t-9.35;cam(269,429,1.15+.04*z);moonwall(t,z);pop()
    elif t<17.65:
        z=t-13.54;a=E(.86,2.56,z);b=E(2.56,3.76,z)
        board(t,0,.41)
        sleevePortrait(t,285-13*b,398+30*a,1.75+.21*b,0,angle=4.6-9.2*a,dx=2.7-6.2*a,dy=-3+7.41*a,hurt=.71-.18*a,tear=.94,flow=.14*b,op=.02,nod=a,bl=blip(z,.68,2.13))
        glow(58,763,155,'63cfe7',.35)
        jar5(t,62,922,1.72,.014,0,.95,.1,flash(z,2.94,.4))
    elif t<21.86:
        closeJar(t,t-17.65)
    elif t<26.17:
        z=t-21.86;u=E(.16,2.81,z);v=E(1.36,3.85,z)
        board(t,0,.58)
        push(293,334+40*v,1.47+.41*v)
        gather(t,u,.014,.07,blip(z,1.48,2.65),.26+.74*v,-6+6*u,.96)
        f=E(3.78,4.34,z)
        drop4(-36,70+38*f*f,4.7,8.3,E(3.51,3.96,z));pop()
        tint('121937',.12)
    elif t<31.25:falling5(t,t-26.17)
    elif t<35.18:
        z=t-31.25;u=E(.11,1.82,z);v=E(1.93,3.87,z)
        board(t,0,.53);push(282,384-18*u,1.65+.14*u)
        gather(t,.95-.94*v,.206,0,blip(z,.81,2.83),.77-.73*u,-2.4+1.98*u)
        pop();tint('132646',.2)
        call('“这下听不见了。”',z,.23,3.12)
    elif t<39.38:closeJar(t,t-35.18,True)
    elif t<44.4:
        z=t-39.38;v=.58*flash(z,.89,.35)+E(1.5,3.46,z)
        floatcam(z,0,5.02,321,520,1.7,270,480,1.03)
        roomA(t,.206,v);pop()
    elif t<51.45:
        z=t-44.4;f=E(.3,6.99,z)
        floatcam(z,0,7.05,132,594,2.1,103,511,2.83)
        roomA(t,.206+.794*f,1,0,1100);pop()
    elif t<56.0:
        z=t-51.45;v=E(.03,2.35,z)
        floatcam(z,0,4.55,93,506,3.04,147,656,1.92)
        roomA(t,1,1,v,1090-263*E(1.63,4.55,z));pop()
    elif t<64:
        z=t-56;a=E(.02,6.61,z)
        floatcam(z,0,8,270,493,1.08,282,473,1.047)
        roomA(t,1,1,1,827-222*a)
        pop();tint('081934',.08*E(4,7.7,z))
    else:endcard(t-64,0)
    end5(t,0)
