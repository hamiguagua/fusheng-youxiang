# 同系列四幅主海报的片名字形、左侧题签及银杏朱印。
def goldMarkD(x,y,k):
 push(x,y,k,-3.1)
 rect(-18,-18,36,36,'aa211a',1,3)
 rect(-16,-16,32,32,'ffd98c',.93,3)
 rect(-14.7,-14.7,29.4,29.4,'c6321f',1,2.3)
 crest(0,1,.51,-6,'fff5cb','a3221a')
 pop()
def openingID(e):return epnames[e]+'  ·  第一季  第'+number+'集'
def cover(e):
 if setId==10:
  board(2.3,0)
  baby(3.3,294,436,1.02,.1,.36,.93,0,-3.4)
  push(10,233,.971);holderSet(6,1,0);pop()
  vignette(.47)
 else:posterArt(e)
 base=['09182e','10172b','153630'][e]
 rect(-1,-2,545,422,grad(0,0,0,418,(base,.89),(base,.22),(base,0)))
 rect(0,0,243,463,grad(0,0,183,197,(base,.99),(base,.67),(base,0)))
 # 题签背面一抹青墨，长标题适当向下延伸
 q=titles[e];n=len(q)
 z={1:112,2:96,3:83,4:71,5:60,6:54}[n]
 y0=77+.63*z
 end=y0+(n-1)*z*.938
 rect(0,0,173,end+87,grad(12,11,164,12,(base,.67),(base,.47),(base,0)))
 # 首尾用同一笔卷云收束
 scrollD(54,31,.48,'f6cb7a',.88,False)
 ln(323,48,373,48,'efc776',.83,1.1)
 label('浮生有相',448,56,23,'ffdda0',1,6,'STKAITI')
 for j,ch in enumerate(q):
  x=77+6*sin(4.3*j);y=y0+j*z*.938
  push(x,y,1,-3+4.7*sin(5.1*j))
  label(ch,2.3,3,z,'54261c',1,0,'STXINGKA')
  label(ch,0,0,z,'ffdf93',1,0,'STXINGKA',False)
  pop()
 goldMarkD(78,end+47,.9)
 rect(-1,691,545,276,grad(0,691,0,917,(base,0),(base,.64),(base,.96)))
 rect(0,848,543,113,base,.84)
 for d in [-1,1]:
  push(270,849);c.scale(d,1)
  ln(31,0,244,0,'f2bf6a',.84,1.22)
  ln(193,6,244,6,'f2bf6a',.71,1)
  poly([(235,0),(242,-6),(249,0),(242,6)],'f5c474')
  pop()
 crest(270,848,.72,0,'ffd882','a93b24')
 label(openingID(e),270,893,22,'ffdb8f',1,3,'STKAITI')
 label(blurb[e],270,931,17,'ffefcf',1,2,'STSONG')
def showTitle(t,e,y=798):
 p=E(.44,1.39,t)*E(4.83,4,t)
 if p<.006:return
 q=titles[e];base='09172b' if e<2 else '123329'
 rect(-20,y-259,600,550,grad(0,y-257,0,y+142,(base,0),(base,.71),(base,.9)),p)
 label(openingID(e),270,y-99,17,'ffe1a0',p,3,'STKAITI')
 title(q,270,y+6-9*p,min(86,452/len(q)),p)
 scrollD(185,y+44,.42,'f9db8d',.8*p)
 scrollD(355,y+44,.42,'f9db8d',.8*p,True)
 if p>.09:
  push(270,y+43,p*.59);crest(0,0,1,7);pop()
def endcard(t,e):
 board(t,e)
 tint('040d1f' if e<2 else '122e2a',.86 if e<2 else .84)
 dust(t,87,.62)
 a=E(.03,.66,t)
 label('浮生有相',270,316,23,'ffdf9c',a,9,'STKAITI')
 title(titles[e],270,468,min(103,456/len(titles[e])),a)
 for side in (-1,1):scrollD(270+side*(108+9*a),536,.71,'f5cc7d',a*.79,side==1)
 if a>.03:goldMarkD(270,534,a)
 label(openingID(e),270,610,21,'fbe5bd',a,3,'STKAITI')
 label(season[e],270,655,16,'ecd8ad',a,5,'STSONG')
