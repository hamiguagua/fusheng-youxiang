# 第五集 · 一瓶水，一盏灯，两声叩门
titles=['不许哭','胆小鬼','今天不亲']
dur=[68,68,64]
blurb=['那一晚，只有枕头听见了。','天已经亮了。灯还亮着。','今天，换个法子问好。']
shots=[
 [2,6.46,10.15,13.3,16.48,19.3,22.09,25.2,27.54,30.73,33.1,37.34,40.67,44.66,47.26,50.19,53.81,58.14,62.87,66],
 [2,5.54,8.22,11.54,15.26,18.43,22.11,24.97,28.03,31.73,34.23,38.43,42.18,45.07,49.09,52.16,55.97,60.33,63.12,66.23],
 [2,5.89,8.26,11.86,14.47,17.42,21.31,24.29,27.21,30.67,33.33,36.31,38.53,42.17,45.23,48.22,51.73,55,58.91,62]]
bg=[s.Image.open(str(here/(k+'.png'))) for k in ('枕边月','长廊','花下门')]
assert all(bg)
def board(t,e,zone=0):
    raw(e)
    if e==0:
        glow(412,225,184,'c3f6fa',.11+.04*sin(1.22*t))
        glow(48,506,133,'ffa644',.26+.08*sin(2.18*t)+.025*cos(5*t))
    elif e==1:
        glow(270,459,84,'feaf52',.21+.034*cos(3.04*t))
    elif e==2:
        glow(260,396,316,'ffea99',.14+.045*cos(1.23*t))
    if zone:tint('0a1126',.52*zone)
def bloomwind(t,n=12,z=0):
    for j in range(n):
        u=j*28.41+t*(1+.14*(j%4))
        x=(j*146-t*38+30*sin(1.03*u))%691-52
        y=(j*265.73+t*(39+8*(j%5))+11*cos(3*u))%1094-61
        if z and 109<x<434 and 294<y<644:continue
        petal4(t,x,y,.32+.21*(j%4),u*65)
def silk(t,x,y,k=1,theta=0,tone=0):
    push(x,y,k,theta)
    q=['bb2925','1d4652','f0bf6a'][tone]
    for i in [-1,1]:
        push();c.scale(i,1);path('M-1 1 Q-3 -12 23 -14 Q27 2 1 5Z',q)
        path('M1 1 Q11 -6 22 -11','ffbf59',.82,1.3)
        push(1,2,1,8*sin(t*1.93+i))
        path('M0 0 Q14 13 9 33 L17 29 L26 37 Q15 12 5 0Z',q)
        path('M2 0 Q17 15 13 26','ffd47e',.69,.85)
        pop();pop()
    ov(0,0,5,6,grad(-5,-3,3,4,'621820','e8572d','831718'))
    pop()
def end5(t,i):
    if t<dur[i]-4:dust(t,[68,83,82][i],.39)
    vignette([.254,.32,.14][i]);frameEnd(t,i)
def posterArt(e):
    [posterA,posterB,posterC][e]()
    vignette(.56)
def showTitle(t,e,y=798):
    p=E(.44,1.39,t)*E(4.83,4.0,t)
    if p<.006:return
    rect(-20,y-259,600,550,grad(0,y-257,0,y+143,('020916',0),('061323',.66),('040e1b',.84)),p)
    label(epnames[e]+'  ·  第一季',270,y-95,16,'edd7a9',p,4,'STSONG')
    title(titles[e],270,y+7-9*p,81,p)
    label('第五集',270,y+47,15,'fbd5a1',p,7,'STKAITI')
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
    title(titles[e],270,477,(84 if e==2 else 98),a)
    ln(204,539,259,539,'eac293',.68*a,.76);ln(281,539,336,539,'eac293',.68*a,.76)
    poly([(270,535),(274,539),(270,543),(266,539)],'f8c77f',a)
    label(epnames[e]+'  ·  第一季',270,595,22,'fbe8c3',a,2)
    label(season[e]+'   第五集',270,638,17,'ecd8ac',a,3,'STSONG')
