# -*- coding: utf-8 -*-
from pathlib import Path
from reportlab import rl_config
rl_config.useA85=0
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from PIL import Image
import os,sys,math,re,json
from functools import lru_cache
folder=Path(__file__).resolve().parent
root=folder.parent
src=root/'电影海报_首轮'
work=root/'tmp'/'pdfs';output=root/'output'/'pdf'
output.mkdir(parents=True,exist_ok=True);work.mkdir(parents=True,exist_ok=True)
target=output/'浮生有相-系列创作总纲.pdf'
posters=[next(src.glob(f'{i:02}-*.png')) for i in range(1,5)]
def still(n):return work/('still%02d.jpg'%([4,10,20.85,24.3,26.4,29.5,32.8,34.4,45.9,54.28].index(n)+1))
W,H=552,828
L,R=43,509
ink='172B2D'; sub='485855';gray='68726B';rule='CFC6B3';muted='D9D1BF'
ivory='F8F4E9';cream='FBF9F2';white='FFFCF4';night='10242A';navy='172D3B'
red='9E3526';blue='28526B';green='286050';honey='E5B26B';gold='89602D'
mist='C8D6CF';lrule='465959'; accents=[red,blue,green]
lines=['纸上身','一身轻重','恰逢春'];roles=['阿照','阿衡','平行世界']
cn=list('一二三四五六七八九十');ages=['0 至 6 岁','7 至 12 岁','13 至 18 岁','19 至 25 岁','26 至 35 岁','36 至 45 岁','46 至 60 岁','61 岁至生命终点']
ft={'song':'STSONG.TTF','kai':'STKAITI.TTF','brush':'STXINGKA.TTF','text':'msyh.ttc','bold':'msyhbd.ttc','num':'georgia.ttf','it':'georgiai.ttf'}
for key,file in ft.items():pm.registerFont(TTFont(key,str(Path(r'C:\Windows\Fonts')/file),subfontIndex=0))
C=canvas.Canvas(str(target),pagesize=(W,H),pageCompression=1,pdfVersion=(1,5))
C.setCreator('浮生有相 · 系列创作总纲 第一版')
C.setTitle('浮生有相｜系列创作总纲')
C.setAuthor('浮生有相')
C.setSubject('阿照与阿衡的两条现实人生、平行世界、四首同名主题曲与原创配乐规划')
C.setKeywords('浮生有相 纸上身 一身轻重 恰逢春 余照 梁衡 人间交错 动画 电影海报 主题曲 纯音乐')
@lru_cache(None)
def color(a):return HexColor('#'+a)
def box(x,y,w,h,fill):
    C.setFillColor(color(fill));C.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,u,v,clr=rule,sw=.55):
    C.setStrokeColor(color(clr));C.setLineWidth(sw);C.line(x,H-y,u,H-v)
def dot(x,y,r,clr,fill=1,sw=.7):
    C.setStrokeColor(color(clr));C.setFillColor(color(clr));C.setLineWidth(sw);C.circle(x,H-y,r,stroke=1-fill,fill=fill)
def poly(arr,clr,sw=.72,fill=False,closed=False):
    p=C.beginPath();p.moveTo(arr[0][0],H-arr[0][1])
    for x,y in arr[1:]:p.lineTo(x,H-y)
    if closed:p.close()
    C.setStrokeColor(color(clr));C.setFillColor(color(clr));C.setLineWidth(sw);C.drawPath(p,fill=int(fill),stroke=int(not fill))
def bez(pts,clr,sw=.8):
    p=C.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
    for j in range(1,len(pts),3):p.curveTo(*[q for x,y in pts[j:j+3] for q in (x,H-y)])
    C.setLineWidth(sw);C.setStrokeColor(color(clr));C.drawPath(p)
def width(t,f,n,k=0):return pm.stringWidth(t,f,n)+max(0,len(t)-1)*k
audit=[];missing=set();texts=[];nav=[]
def T(x,y,t,n=12,f='text',cl=ink,align='left',k=0,maxw=None):
    s=str(t);w=width(s,f,n,k)
    if maxw and w>maxw+.2:audit.append((page,'width',round(w-maxw,1),s,maxw))
    if align=='right':x-=w
    if align=='center':x-=w/2
    if x<-.25 or x+w>W+.25 or y>H+.1 or y-n<-2:audit.append((page,'bbox',x,y,s,w))
    for ch in set(s):
        if ord(ch) not in pm.getFont(f).face.charToGlyph:missing.add((page,f,ch))
    C.setFillColor(color(cl));b=C.beginText(x,H-y);b.setFont(f,n);b.setCharSpace(k);b.textOut(s);b.setCharSpace(0);C.drawText(b)
    texts.append((page,s,round(x,1),round(y,1),f,n,round(w,1)))
    return x+w
def right(x,y,t,n=12,f='text',cl=ink,**kw):return T(x,y,t,n,f,cl,'right',**kw)
def mid(x,y,t,n=12,f='text',cl=ink,**kw):return T(x,y,t,n,f,cl,'center',**kw)
def wraptext(t,w,n=12,f='text',k=0):
    bad='、，。？！；：”’」》）】…,.?!%）％』」'
    result=[]
    for part in t.split('\n'):
        chars=re.findall(r'[A-Za-z0-9]+(?:[.×/][0-9]+)*|.',part)
        i=0
        while i<len(chars):
            j=i+1
            while j<=len(chars) and width(''.join(chars[i:j]),f,n,k)<=w+.001:j+=1
            j=max(i+1,j-1)
            while j>i+1 and ((j<len(chars) and chars[j][:1] in bad) or chars[j-1] in '（《“「【‘『'):j-=1
            result.append(''.join(chars[i:j]).strip());i=j
            while i<len(chars) and chars[i]==' ':i+=1
    # Avoid a dangling word or punctuation mark on the last line.
    if len(result)>1 and len(result[-1])<=6:
        both=result[-2]+result[-1];a=len(result[-2]);cuts=[]
        for j in range(max(5,len(both)//2-3),min(a+1,len(both)-6)):
            l=both[:j].strip();r=both[j:].strip()
            if not r or r[0] in bad or l[-1] in '《（“「‘' or len(l)<4:continue
            if re.search('[A-Za-z0-9]$',l) and re.match('[A-Za-z0-9]',r):continue
            if width(l,f,n,k)>w or width(r,f,n,k)>w:continue
            weight=(0 if l[-1] in '。？！' else 1 if l[-1]=='，' else 10)
            cuts.append((weight+abs(.57*len(both)-j)*.3,j,l,r))
        if cuts:
            _,_,l,r=min(cuts);result[-2:]=[l,r]
    return result
def P(x,y,t,w=466,n=12.1,lead=21,f='text',cl=ink,limit=0,k=0):
    rows=wraptext(t,w,n,f,k)
    if limit and len(rows)>limit:audit.append((page,'lines',len(rows),limit,t,rows))
    for j,q in enumerate(rows):T(x,y+lead*j,q,n,f,cl,k=k,maxw=w+.12)
    return y+len(rows)*lead
@lru_cache(None)
def px(pic):
    with Image.open(pic) as im:return im.size
def pic(im,x,y,w,h=None,crop=None):
    im=str(im);iw,ih=px(im)
    if h==None:h=w/iw*ih
    if not crop:crop=(0,0,iw,ih)
    a,b,ww,hh=crop
    k=max(w/ww,h/hh)
    dx=x-a*k+(w-ww*k)/2;dy=y-b*k+(h-hh*k)/2
    if dx>x+.1 or dy>y+.1 or dx+iw*k<x+w-.1 or dy+ih*k<y+h-.1:audit.append((page,'crop',im,x,y,w,h,dx,dy,k))
    C.saveState();p=C.beginPath();p.rect(x,H-y-h,w,h);C.clipPath(p,stroke=0,fill=0)
    C.drawImage(im,dx,H-dy-ih*k,width=iw*k,height=ih*k,preserveAspectRatio=False)
    C.restoreState()
def shrink(t,w,n,f='text',k=0):return min(n,n*(w-.3)/max(1,width(t,f,n,k)))
def jump(x,y,w,h,target):
    assert 1<=target<=52
    C.linkRect('转至第%d页'%target,'p%d'%target,(x,H-y-h,x+w,H-y),relative=0,thickness=0)
    nav.append((page,target))
def leaf(x,y,size,angle,clr,sw=.59):
    a=math.radians(angle);co,si=math.cos(a),math.sin(a)
    def trans(h,v):return (x+size*(h*co-v*si),y+size*(h*si+v*co))
    def b(z,r=1):bez([trans(*t) for t in z],clr,r*sw)
    b([(-.29,.72),(-.19,.55),(-.05,.27),(0,0)],1.7)
    for side in [1,-1]:
        def edge(t):
            ang=t*1.24
            r=.79+.15*math.sin(t*math.pi)**.7+.024*math.sin(t*32)+.017*math.cos(48*t)-.16*math.exp(-t*31)
            return r*side*math.sin(ang),-r*math.cos(ang)
        poly([trans(*edge(i/60)) for i in range(61)],clr,sw*1.4)
        for j in range(12):
            t=(j+1)/12;xx,yy=edge(t)
            b([(0,0),(.16*xx,-.22+.08*t),(.82*xx,yy*.72),(xx,yy)],.63 if j!=11 else 1.35)
    b([(0,0),(0,-.21),(-.02,-.5),(0,-.695)],.7)
def bird(x,y,sc,clr):
    for seq in [[(-51,-28),(-20,-15),(-2,5),(25,-22),(15,7),(-4,23),(-25,20),(-51,-28)],[(-51,-28),(-9,10),(15,7)],[(-25,20),(-20,-15)],[(-4,23),(-2,5)],[(-2,5),(15,7),(35,-12),(51,-7),(37,-5),(16,15),(-4,23)],[(-9,10),(-25,20)]]:
        poly([(x+a*sc,y+b*sc) for a,b in seq],clr,.95*sc)
def watch(x,y,sc,clr):
    def tr(a,b):return (x+a*sc,y+b*sc)
    for r in (33,30,26,2):dot(x,y,sc*r,clr,0,sc*(1.05 if r>30 else .57))
    for j in range(60):
        a=j*math.pi/30;u=math.sin(a);v=math.cos(a)
        r=20 if j%5==0 else 24;line(*tr(r*u,r*v),*tr(25*u,25*v),clr,(1 if j%5==0 else .45)*sc)
    for a,b in ((-12,-8),(16,-15),(1,22)):line(x,y,*tr(a,b),clr,(1.25 if b!=22 else .53)*sc)
    poly([tr(33,-3),tr(37,-3),tr(37,3),tr(33,3)],clr,.78)
    for side in [-1,1]:
        poly([tr(-14,side*30),tr(-12,side*46),tr(12,side*46),tr(14,side*30)],clr,.75*sc)
        line(*tr(-11,side*39),*tr(11,side*39),clr,.55*sc)
def begin(i,title,lev=0,bg=ivory):
    global page
    page=i;assert C.getPageNumber()==i,(i,C.getPageNumber())
    C.bookmarkPage('p%d'%i,fit='Fit')
    C.addOutlineEntry(title,'p%d'%i,level=lev,closed=lev==0 and i>=27)
    box(0,0,W,H,bg)
def band(label,accent=red,dark=False):
    T(L,38,'浮生有相',11.4,'bold',honey if dark else accent,k=2)
    T(L+77,38,'系列创作总纲',9.6,'text',mist if dark else sub,k=1.2)
    right(R,38,label,10.2,'text',mist if dark else sub,k=1.45)
    line(L,52,R,52,lrule if dark else rule)
def foot(dark=False,idx=False):
    cl=mist if dark else sub
    line(L,775,R,775,lrule if dark else rule)
    T(L,798,'总目录',9.6,'text',cl,k=.8);jump(L-2,783,41,22,3)
    line(90,789,90,799,lrule if dark else rule,.6)
    T(102,798,'分季索引',9.6,'text',cl,k=.8);jump(99,783,54,22,27)
    if idx:
        for m,t in enumerate(lines):
            xx=197+m*58;act=(page-28)%3==m
            mid(xx,798,t,9.6,'bold' if act else 'text',accents[m] if act else gray)
            jump(xx-27,784,54,21,page-(page-28)%3+m)
    right(R,798,f'{page:02d}   /   52',10.8,'num',cl)
def end():C.showPage()
def section(i,name,label,desc=None,ac=red,level=1,bg=ivory,size=32,dark=False):
    begin(i,name,level,bg);band(label,ac,dark)
    T(L,107,name,size,'song',white if dark else ink,k=1,maxw=R-L)
    if desc:P(L,139,desc,466,11.8,19.3,'text',mist if dark else sub,2)
def arrow(x,y,cl=red):
    line(x,y,x+14,y,cl,1);poly([(x+10,y-3),(x+14,y),(x+10,y+3)],cl,.96)
def poster(i,j,name,lev=0):
    begin(i,name,lev,night);pic(posters[j],0,0,W,H)
    if j==0:
        box(388,0,128,49,night);line(388,49,516,49,honey,1.25)
        mid(452,21,'系列创作总纲',11.35,'bold',white,k=1.7)
        mid(452,37,'第一版  /  设定与提案',8.5,'text',honey,k=.34)
    jump(0,0,W,H,i+1);end()
def loaddata():
    ss=[]
    for row in (folder/'分季故事.txt').read_text('utf-8-sig').splitlines():
        row=row.strip()
        if not row:continue
        if row.startswith('@'):
            title,lead,token,cue=row[1:].split('|')
            season=dict(title=title,lead=lead,token=token,cue=cue,chapters=[])
            ss.append(season)
        elif row.startswith('#'):
            ch={'name':row[1:],'episodes':[]};season['chapters'].append(ch)
        else:
            nm,shot=row.split('|');ch['episodes'].append((nm,shot))
    mood=[];cues={}
    for row in (folder/'声音设计.txt').read_text('utf-8-sig').splitlines():
        if not row.strip():continue
        if row.startswith('@'):
            name,code,lead,tail=row[1:].split('|');group=dict(name=name,code=code,lead=lead,tail=tail,cues=[]);mood.append(group)
        else:
            name,duration,rate,inst,shot,desc=row.split('|');n=code+str(len(group['cues'])+1);cue=dict(name=name,duration=duration,rate=rate,inst=inst,shot=shot,desc=desc,index=n)
            group['cues'].append(cue);cues[n]=cue
    assert len(ss)==24 and len(mood)==8 and len(cues)==24
    for season in ss:assert len(season['chapters'])==3 and all(len(q['episodes'])==3 for q in season['chapters']) and season['cue'] in cues
    return ss,mood,cues
seasons,moods,cues=loaddata()
def soundpage(n):return 20+(ord(n[0])-65)//2
for script in ['开卷','人物','视听','音乐','索引']:
    fil=folder/(script+'.py')
    if fil.exists():exec(compile(fil.read_text('utf-8-sig'),str(fil),'exec'))
if __name__=='__main__':
    prologue();architecture();people();interlude();camera();music();arcs();contents();seasons_all()
    assert C.getPageNumber()==53;C.save()
    print('Warnings:',len(audit),audit[:24],'missing',missing)
    (work/'audit.json').write_text(json.dumps(dict(audit=audit,missing=list(missing),nav=nav,texts=texts),ensure_ascii=False),encoding='utf8')
    print(len(nav),'links',target,target.stat().st_size)
