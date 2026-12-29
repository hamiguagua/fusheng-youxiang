# 双手握画。接触位置固定在纸边，前臂在纸的后面，指节在侧面，拇指在纸面上。
def sheetHand(t,x,y,k,d,layer,force=.7,adult=False,extend=False):
    push(x,y,k);c.scale(d,1)
    u=force
    if not layer:
        if extend:sleeve02(14,66,1.08,-11,adult)
        strokeFill('M-51 5 Q-50 -19 -27 -27 Q-10 -36 12 -34 Q31 -28 35 -7 Q43 20 30 37 L33 64 L-14 72 Q-21 47 -35 36Z',grad(-41,-25,37,52,'c36643','ecad6c','b15c40'),'6d2820',1.38)
        for i in (3,2,1,0):
            push(3+4*sin(i),-31+i*17,1-i*.043,6-i*5)
            st='M-36 0 Q-37 -9 -24 -10 L11 -9 Q21 -10 24 -3 Q28 7 17 9 Q6 11 -7 9 L-29 9Z'
            strokeFill(st,grad(-12,-9,0,10,'ffda94','f1a05d','b6603c'),'7f3625',1.08)
            path('M9 -6 Q6 -2 9 4 M13 -4 L12 1','ae4f28',.68,1.01)
            path('M4 -7 Q13 -9 19 -6','fff3ae',.83,.89)
            pop()
        if not extend:
            push(8,58,.92,-9)
            rect(-29,-10,58,32,'752521',1,3)
            for j in [0,9]:ln(-29,j,28,j,'ffc274',.97,2.6)
            for j in [-17,0,17]:stitch(j,15,.31,j,'ffdb85')
            pop()
    else:
        push(2+3*(1-u),6,1,5-9*u)
        st='M12 39 Q4 32 -7 29 Q-18 25 -21 12 Q-24 3 -39 -8 Q-52 -21 -39 -29 Q-30 -35 -18 -26 L1 -14 Q15 -6 20 8 Q27 24 12 39Z'
        c.save();c.clipRect(s.Rect.MakeLTRB(-65,-52,0,45));edgeShade(st,1.76,3.21,.36);pop()
        strokeFill(st,grad(-20,-26,11,39,'ffd58c','efa061','c66c40'),'793023',1.23)
        nail(-32,-17,14.26,16.37,-48,False,.94)
        path('M-20 0 Q-12 0 -8 -9 M-16 3 L-10 1 M-2 23 Q6 19 12 26','aa532e',.73,.99)
        path('M-43 -20 Q-41 -31 -31 -29 M-24 -27 L-5 -14','ffebad',.88,1.67)
        pop()
    pop()
def paperEdge(f):return -92-104*max(.0,cos(pi*f))
def flatFold(t,f=0,draw=1):
    a=paperEdge(f)
    rect(a+6,-149,197-a,307,'240e16',.41,3)
    rect(a+3,-152,196-a,308,'55181a',.18,2)
    c.save();c.clipRect(s.Rect.MakeLTRB(-92,-160,196,157));pictureArt(t,draw);pop()
    theta=f*pi
    if f<.5:
        push(-92,0)
        c.concat(s.Matrix.MakeAll(max(.001,cos(theta)),0,0,.065*sin(theta),1,0,-.00047*sin(theta),0,1))
        c.translate(92,0);c.clipRect(s.Rect.MakeLTRB(-197,-156,-92,155));pictureArt(t,draw)
        rect(-197,-157,106,315,grad(-194,0,-92,0,('623425',.11),('fffbe7',.17),('58221b',.56)),sin(theta));pop()
    rect(-92,-153,31,306,grad(-92,0,-61,0,('69201a',.49),('ffea9a',.12),('fbd783',0)),sin(theta))
    ln(-92,-153,-92,154,'692a22',.14+.5*f,1.04)
    ln(-90,-154,-90,154,'fff7c8',.41+.51*f,1.03)
    if f>.49:rect(-94,-153,2+1.55*f,306,'f3ce89',f*.93)
foldedPaper=flatFold
