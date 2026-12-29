# 同系列四幅主海报的片名字形、左侧题签及银杏朱印。
def goldMarkD(x,y,k):
 push(x,y,k,-3.1)
 rect(-18,-18,36,36,'aa211a',1,3)
 rect(-16,-16,32,32,'ffd98c',.93,3)
 rect(-14.7,-14.7,29.4,29.4,'c6321f',1,2.3)
 crest(0,1,.51,-6,'fff5cb','a3221a')
 pop()
def openingID(e):return epnames[e]+'  ·  '+Dct['cat']+'  第'+number+'集'
def cover(e):
 posterArt(e)
 base=['09182e','10172b','153630'][e]
 rect(-1,-2,545,422,grad(0,0,0,418,(base,.89),(base,.22),(base,0)))
 rect(0,0,243,463,grad(0,0,183,197,(base,.99),(base,.67),(base,0)))
 # 题签背面一抹青墨，长标题适当向下延伸
 q=titles[e];n=len(q)
 z={1:112,2:96,3:83,4:71,5:60,6:54,7:47,8:41}[n]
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
def setFilm(d):
 global N,U,Y,I,Dct,lead,setting,prooftimes,platesX,Tfilm,cueList,number,titles,season,blurb,shotClock,notes
 Dct=d;N=d['key'];U=d['total'];I=d['who'];Y=d['season'];number='〇一二三四五六七八九'[d['ep']]
 platesX={};titles=[d['title']]*3;season=[d['section']]*3
 if Y==1:a=FIRST[N]
 else:a=prepareStory(d)
 lead,setting,whisper,sound,notes=a
 blurb=[whisper]*3
 Tfilm=([60,58,60][(N+2)%3] if Y==1 else 52+2*((U*3+I*2)%5))
 if N==310:Tfilm=55
 import numpy as np
 w=np.array([4.9]+[4.86+.66*sin(2.41*j+N*.71)+.31*cos(j*2.78) for j in range(1,10)])
 shotClock=np.r_[0.,np.cumsum(w)*(Tfilm-4)/sum(w),Tfilm]
 if N==310:shotClock=np.array([0,5.5,11,15.5,21,26,34.5,38,41,46.5,51,55])
 cueList=[]
 for j,a in enumerate(sound.split()):
  if a=='-':continue
  for k in a.split('+'):
   tm=.31
   if ':' in k:k,u=k.split(':');tm=float(u)
   cueList.append((shotClock[j]+tm*(shotClock[j+1]-shotClock[j]),k))
 prooftimes=[(shotClock[j]*.41+shotClock[j+1]*.59) for j in range(10)]+[shotClock[2]+.49,shotClock[6]-.51,shotClock[9]-.64,Tfilm-2]
def portraitX(role='p',start=-.14,stop=.49,gaze=1,move='rest',toward=.4,x=270,y=417,zoom=1.87,age=None,tears=0,closed=0):
 p=E(.15,.83,V);q=E(.11,.69,V)
 starPlayer(T0,role,x+10*toward*sin(pi*V),y+(1-p)*5,zoom+.108*p,L(start,stop,p),toward*(.75-.25*cos(pi*V)),L(-gaze,gaze,p),-3.1*toward+4*sin(V*pi)*toward,move,q,voiceX(),age,tears*p,0,closed)
def voiceX():return (.28+.19*sin(T0*15))*gl(V,.19,.77,.082) if J in notes else 0
def doubleX(left='z',right='h',a=.17,b=.31,pose='rest',pose2='rest',size=.96):
 q=E(.13,.81,V)
 for h,role,em,p in [(-1,left,a,pose),(1,right,b,pose2)]:
  tall=role in ('f','m','a') or Y>=3 and role in 'phzo'
  k=size*(.88 if tall else 1.)
  y=450-(101 if tall else 0)
  starPlayer(T0,role,270+h*132,y,k,L(-.06,em,q),-.66*h,-1.74 if not tall else 2.5,6*(-h)*q,p,q,voiceX() if h<0 else 0)
def showFilm(t,still=False):
 global T0,J,V,Z,stillX
 T0=t;stillX=still
 if still:
  T0=5.57;J=0;V=.76;Z=3;cover(I);return
 J=min(10,max(0,int(np.searchsorted(shotClock,t,side='right')-1)))
 Z=t-shotClock[J];V=Z/(shotClock[J+1]-shotClock[J])
 if J==10:
  endcard(Z,I)
  return
 q=E(0,1,V);r=q if (N+J)%3 else 1-q
 k=1.017+(.045+.031*(J%3))*r
 cam(270+(r-.5)*17*sin(7*N+J),480+7*cos(N+J)*r,k)
 if Y==1:firstStory()
 else:makeShot()
 pop()
 vignette(.224 if I!=2 else .14)
 if J==0:showTitle(t*4.91/shotClock[1],I)
 elif J in notes:
  w=notes[J]
  a=gl(V,.14,.83,.105)
  rect(-4,648,548,261,rainbow(0,648,0,909,('091228',0),('08162a',.73),('081224',0)),a)
  label(w,270,786,min(25,449/(len(w)+.22)), 'fff1cc',a,1,'STKAITI')
def posterArt(e):
 if Y==1:firstPoster()
 else:scenePoster()
 vignette(.27)
