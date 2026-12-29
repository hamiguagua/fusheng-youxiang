def posterB():
    t=5.9
    cam(270,462,1.1)
    deep5(t,.02);pop()
    glow(158,519,248,'eb873a',.47)
    glow(384,376,185,'7298d4',.58)
    clutch(t,275,491,1.382,-3.61,3.4,.17)
    tint('16283f',.14)
    glow(163,628,218,'ffaf3b',.26)
    glow(395,557,138,'7fa7f8',.15)
def visitB(t):
    if t<5:
        ballPath(t);showTitle(t,1)
    elif t<9.6:
        goad(t,t-5)
    elif t<13.5:
        z=t-9.6;u=E(.16,.91,z);v=E(1.73,2.49,z)
        deep5(t,.74)
        sleevePortrait(t,271+9*sin(t*2.1),421+13*v,1.81+.37*u,1,angle=-4+9*u-7*v,dx=-3.7+7.1*u-4.1*v,dy=-1.3+5.5*v,op=.22-.184*v,hurt=.29+.34*v,bl=blip(z,.72,1.83,2.43))
        tint('0d2544',.21+.084*v)
        call('“胆小鬼——”',z,.27,2.71)
    elif t<18:
        walking5(t,t-13.5,1.32,.767,0,4,1.14)
    elif t<22.34:
        touchWall5(t,t-18)
    elif t<28.25:
        z=t-22.34;u=E(0,5.81,z)
        cam(252-23*u,505+12*u,1.13+.72*u)
        walking5(t,z,.749,.365,4,6)
        pop()
    elif t<33.73:
        retrieve(t,t-28.25)
    elif t<39.4:
        z=t-33.73;a=E(.4,3.26,z);b=E(3.39,5.5,z)
        floatcam(z,0,5.66,265,496,1.2,270,484,1.021)
        deep5(t,.46)
        clutch(t,272-14*a+9*b,442-64*a+5*sin(z*6.2)*a+.62*sin(z*3),1.36+.21*a+.27*b,-1.8+5.4*a-6.22*b,5-6*a-3*b,.37*a,blip(z,.72,2.23,2.62,4.85))
        tint('0d1e3a',.26);pop()
        if z>3.69:tint('080e1c',.62*E(3.69,5.66,z))
    elif t<44.88:
        switch5(t,t-39.4);tint('080e1c',.58*E(.59,0,t-39.4))
    elif t<51.6:
        z=t-44.88
        floatcam(z,0,6.72,321,529,1.51,347,542,1.79)
        homeBoy(t,.07+.55*flash(z,1.09,.21)+.94*flash(z,2.67,.14)+.54*flash(z,5.61,.34),0)
        pop()
        call('“灯忘关啦。”',z,.35,2.54)
        call('“我还没睡。”',z,3.11,2.91)
    elif t<64:
        z=t-51.6
        a=E(.17,2.18,z);q=E(3.01,10.85,z)
        floatcam(z,.3,11.84,288,492,1.283,270,480,1.022)
        homeBoy(t,.13+.87*a,q);pop()
        if q>.25:dust(t,37,.32*q)
    else:endcard(t-64,1)
    end5(t,1)
