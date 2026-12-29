titles=['乖','不疼','疼就哭吧']
dur=[64,64,68]
blurb=['她的第一颗星，离指尖差了一寸。','门还开着，他等了一会儿。','原来，爸爸也有一弯月亮。']
shots=[
 [2,5.94,9.5,13.3,16.42,18.25,20.68,23.02,26.34,28.74,32.38,36.9,40.35,43.8,47.84,51.4,55.98,58.42,62],
 [2,5.45,8.1,10.89,11.46,12.23,14.98,18.46,21.21,24.56,28.13,30.74,34.6,38.64,41.42,44.36,47.01,51.75,54.38,58.3,62],
 [2,5.45,8.1,11.46,12.23,14.98,18.46,21.21,24.56,27.46,30.72,33.55,36.49,39.8,42.4,45.47,48.2,51.45,54.72,58.8,62.66,66]]
bg=[s.Image.open(str(here/'木玩铺.png')),firstBG[1],s.Image.open(str(here/'春日梁家院.png'))]
assert all(bg)
def board(t,e,zone=0):
    raw(e)
    if not e:
        glow(434,203,161,'ffa343',.28+.041*sin(t*3.1))
        glow(77,337,247,'ffcb6f',.17+.058*cos(.7*t))
    elif e==1:
        for xx in [100,437]:glow(xx,269,109,'ff6429',.28+.067*sin(1.9*t+xx))
        glow(287,463,145,'ffa848',.27+.037*cos(t*3.5))
        glow(270,630,123,'ffb659',.15+.035*cos(t*2.6))
        for j in range(9):
            a=t*.65+j*218
            x=460+j*3.23
            ln(x,90+2.4*j,x+3.2*sin(a)+4,90+2.4*j,'ffc371',.45+.32*sin(a),.81)
    else:
        glow(120,228,288,'ffed96',.12+.053*sin(.48*t))
        glow(359,776,224,'ffca63',.11+.034*cos(t*.77))
        for j in range(17):
            push((j*113-28*t+11*cos(1.81*t+j))%625-42,(j*371.23+(33+8*(j%3))*t)%909-53,.36+.12*sin(j),t*62+j*12)
            c.scale(.77+.24*sin(t*2+j),1)
            path('M0 9 Q-12 1 -4 -7 L-1 -5 Q8 -12 7 0 L0 9Z','fff0bd',.88);pop()
    if zone>0:tint('0a1727',zone*.46)
def finish4(t,e):
    if t<dur[e]-4:dust(t,[112,72,74][e],.45)
    vignette([.232,.261,.137][e]);frameEnd(t,e)
def posterArt(e):
    [posterA,posterB,posterC][e]()
    vignette(.59)
def floatcam(t,start,end,x0,y0,scale,x1,y1,endk,a=0,b=0):
    q=E(start,end,t);cam(L(x0,x1,q),L(y0,y1,q),L(scale,endk,q),L(a,b,q))
def polishButton(x,y,r,q=0,ang=0):
    push(x,y,r,ang)
    ov(.13,.23,1.11,1.04,'110d1b',.53)
    ov(0,0,1,1,grad(-.85,-.8,.7,.79,'79401f','e9a74f','f9d984','7f4023'))
    ov(0,0,.76,.76,'64361f',.8,.13)
    ov(0,0,.63,.63,'f9c765',.95,.092)
    if q:
        for i in [-1,1]:ov(i*.28,0,.117,.169,'351e23')
        ln(-.29,0,.29,0,'ffeea1',.88,.092)
    else:
        path('M0 -0.55 L0.12 -0.13 L0.55 0 L0.12 0.13 L0 0.55 L-0.12 0.13 L-0.55 0 L-0.12 -0.13Z','71401c',.85)
    path('M-0.88 -0.21 Q-0.76 -0.87 -0.04 -0.92','ffefbf',.84,.13)
    pop()
def showTitle(t,e,y=798):
    p=E(.44,1.39,t)*E(4.83,4.0,t)
    if p<.006:return
    rect(-20,y-259,600,550,grad(0,y-257,0,y+143,('020916',0),('061323',.66),('040e1b',.84)),p)
    label(epnames[e]+'  ·  第一季',270,y-95,16,'edd7a9',p,4,'STSONG')
    title(titles[e],270,y+7-9*p,81,p)
    label('第四集',270,y+47,15,'fbd5a1',p,7,'STKAITI')
def title(q,x,y,size,a=1):
    for j,ch in enumerate(q):
        xx=x+(j-(len(q)-1)*.5)*(size*.96)
        push(xx,y+3*sin(3.4*j),1,2.6*sin(4*j)-2)
        label(ch,.5,1.9,size,'784323',a,0,'STXINGKA')
        label(ch,0,0,size,'ffe4ad',a,0,'STXINGKA',False);pop()
def endcard(t,e):
    board(t,e)
    tint('040d18',.85 if e<2 else .77)
    dust(t,118,.72)
    a=E(.01,.56,t)
    label('浮生有相',270,319,19,'ffdf9c',a,9,'STKAITI')
    title(titles[e],270,477,(87 if e==2 else 108),a)
    ln(204,539,259,539,'eac293',.68*a,.76);ln(281,539,336,539,'eac293',.68*a,.76)
    poly([(270,535),(274,539),(270,543),(266,539)],'f8c77f',a)
    label(epnames[e]+'  ·  第一季',270,595,22,'fbe8c3',a,2)
    label(season[e]+'   第四集',270,638,17,'ecd8ac',a,3,'STSONG')
