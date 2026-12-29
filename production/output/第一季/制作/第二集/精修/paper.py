# 名字。指尖从纸的另一面包进来，拇指从掌侧压住纸面。先定卡片局部坐标再附着手腕。
def foldedDigit(j,tight,old,side=1):
    pts=[(-56,62,.95,-17),(-57,84,1.04,-11),(-56,106,.96,-6),(-52,126,.79,-1)]
    x,y,k,a=pts[j]
    push(x,y,k*(.975 if old else 1),a+3.8*tight)
    c.scale((.93 if old else 1)*(1+.084*tight),1)
    q=['M-11 11 Q-16 8 -14 0 C-13 -10 -3 -11 5 -11 L17 -10 C31 -10 33 5 24 9 Q20 11 8 11Z',
       'M-13 11 Q-18 5 -14 -3 Q-11 -10 -4 -11 L14 -11 Q26 -11 29 -6 C35 2 28 10 22 10 L7 11Z',
       'M-15 6 Q-17 -4 -11 -9 L8 -11 Q22 -12 26 -6 C33 4 24 11 18 11 L2 11 Q-9 12 -15 6Z',
       'M-10 8 Q-17 2 -12 -6 Q-8 -12 9 -11 C26 -11 32 2 20 9 Q6 14 -10 8Z'][j]
    edgeShade(q,1.2,3.31,.33)
    strokeFill(q,grad(-13,-7,16,16,*[('c77648','ffbf83','e79256','994535'),('b46942','efae77','d68a56','97432c')][int(old)]),'823624',1.14)
    # Finger pads flatten where they meet the paper. Profile of the nail just catches the light.
    path('M-11 -4 Q-4 -12 14 -9 L20 -8 Q5 -9 -11 -2Z','ffdf9a',.8)
    nail(18 if j<3 else 15,-1.3,12.4,13,87,old,.79)
    path('M5 -7 Q1 -1 5 6 M2 -5 Q-1 0 1 3','a14b2c',.65,.91)
    if old:path('M-4 -4 Q-7 -1 -6 6 M-6 -3 L-8 1','91462e',.5,.97)
    pop()
def grip(t,idx,x,y,k,lift=0,close=0,angle=0,show=''):
    d=1 if x>270 else -1
    old=idx==0
    h=close+.094*sin(t*2.33+idx)
    tilt=angle+.94*sin(t*1.6+idx)+h*1.24
    push(x,y-lift,k,tilt)
    def palm():
        push();c.scale(d,1)
    palm()
    cuff='804835' if old else '305363'
    palmOutline='M-62 70 Q-43 46 4 43 Q51 35 65 75 Q90 105 81 141 Q75 165 59 180 Q55 190 66 223 L-4 234 Q-7 205 -15 185 Q-48 161 -56 140 Q-72 110 -62 70Z'
    strokeFill(palmOutline,grad(-19,98,55,209,'873522','d58350','d78752','a15a35'))
    # Card thickness and a graduated contact shadow behind its lower edge.
    path('M-53 104 L54 94 L55 154 Q30 168 -34 152Z','5a1c1b',.39)
    path('M8 176 Q31 181 54 169 M21 186 Q47 184 58 176','873e2a',.68,1.03)
    push(24,198,1,(13 if k<1.19 else -8)+h*3)
    sleeve='M-53 -5 Q-7 -15 50 -19 L65 7 Q62 29 75 48 L84 143 Q88 159 107 205 L226 611 L-82 645 L-53 73 Q-60 58 -55 28Z'
    strokeFill(sleeve,grad(-65,37,78,22,'150f1a',cuff,'32202a' if old else '162735','111725'),'22131e',1.76)
    path('M-52 25 Q-16 48 51 29 Q16 48 -36 45 Q-39 53 -14 65 Q-49 61 -52 25Z','0e111f',.46)
    path('M59 29 Q66 91 32 126 Q59 73 48 49Z','121322',.46)
    path('M-54 8 Q-12 1 56 -3 L51 -24 Q-25 -22 -47 -14Z',grad(-54,-12,58,-13,'aa8050','f7d794','ab7445'))
    path('M-53 11 Q-8 5 56 -1 M-54 16 Q-8 9 59 3','f9ce83',.76,1.36)
    path('M-52 24 Q-8 20 59 12','e1b367',.74,.87)
    path('M-52 25 Q-58 52 -48 66 L-54 140','ecaa6d',.47,1.53)
    if old:
        for j in range(9):stitch(-34+j%3*35+(j//3)*4,53+34*(j//3)+8*sin(j),.46,40*j,'eebb6e',.59)
    else:
        path('M17 31 L35 35 L39 98 L21 95Z','102333',.54)
        for y1 in (47,77):ov(30,y1,4,4,'1c1926');ov(29,y1-1,2.41,2.26,'775634')
    pop();pop()
    placard(show or wish[idx],0,0,1,0,0,0,idx)
    palm()
    # The position of the hypothenar edge changes very little during the pinch.
    for j in [3,2,1,0]:foldedDigit(j,h,old)
    push(55,125,1,-2.7*h)
    if old:c.scale(.952,.969)
    thumb='M-4 44 Q-11 38 -10 22 C-10 6 -18 -4 -21 -14 Q-23 -21 -34 -38 C-44 -56 -34 -68 -20 -63 Q-13 -60 -5 -49 L9 -30 C23 -15 34 -2 29 17 Q24 36 7 48Z'
    c.save();c.clipRect(s.Rect.MakeLTRB(-120,-84,0,19))
    edgeShade(thumb,1.8,4.34,.37);pop()
    path(thumb,grad(-25,-62,20,39,*[('ffc583','f3a266','e78753','bd693b'),('ecb276','e49a61','ce7147','b9663d')][int(old)]))
    path('M-10 28 Q-7 10 -19 -11 Q-22 -20 -34 -38 C-44 -56 -34 -68 -20 -63 Q-13 -60 -5 -49 L9 -30 C23 -15 34 -2 29 17 Q24 36 7 48','833925',.94,1.32)
    path('M-8 26 Q-7 7 -12 -4 Q1 13 4 23 Q6 34 0 38Z','9c442d',.32)
    path('M-34 -42 Q-43 -58 -29 -62 Q-36 -57 -32 -46Z','fff1b5',.88)
    nail(-24,-49,17.2,21.1,-35,old)
    path('M-21 -24 Q-12 -22 -3 -31 M-16 -21 L-6 -25 M6 -13 Q20 -1 21 14','923e2b',.65,1.17)
    if old:
        path('M-18 -29 L-8 -32 M-15 -19 Q-7 -21 -1 -27 M-1 14 Q11 29 5 36','9a462d',.73,.83)
        for u,v in [(4,2),(7,-1),(16,11)]:ov(u,v,1.02,1.29,'96432b',.56)
    pop();pop();pop()
