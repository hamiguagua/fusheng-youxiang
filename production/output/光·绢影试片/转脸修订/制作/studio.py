# -*- coding: utf-8 -*-
"""Render only the first reaction from the audience in '光'. All timecodes are absolute."""
from pathlib import Path
import sys, os, subprocess as sp, time, math
sys.dont_write_bytecode = True
D=Path(__file__).resolve().parent
BASE=D.parent.parent
SRC=BASE/'精修制作'
OUT=D.parent
MOV=BASE/'光·终剪版.mp4'
FF=Path(os.environ.get("FFMPEG","ffmpeg"))
sys.path.insert(0,str(SRC))
import film
import brush as b
from PIL import Image, ImageDraw, ImageFont
import av
import numpy as np
START=1260
END=1560
RATE=60
def camera(w=720,mode='new'):
    f=film.Frame(w)
    if mode=='new':
        exec(compile((D/'turn.py').read_text(encoding='utf8'),str(D/'turn.py'),'exec'),vars(b))
    if mode=='grid':
        def mark(t):
            b.layout('面向戏台',235 if t<23.63 else 705,920,1.93)
            b.source('面向戏台')
            for x in range(0,942,10):
                b.l(x,725,x,1170,'ffc236',.55 if x%50==0 else .16,.5)
                if x%50==0:
                    for y in [731,861,1002,1153]:b.text(str(x),x,y,7,'ffeeb7')
            for y in range(720,1180,10):
                b.l(0,y,942,y,'fff3ad',.63 if y%50==0 else .18,.46)
                for x in ([20,168,318,459] if t<23.63 else [486,640,789,925]):
                    if y%50==0:b.text(str(y),x,y,6.5,'76ffe4')
            b.V()
        b.drawfilm=mark
    return f
def sheet(times,cols,w,tag='test',renderw=720,area=None,mode='new'):
    f=camera(renderw,mode)
    points=[list(map(float,x)) for x in [area]] if area is not None else [[0.,0.,1.,1.]]
    cx,cy,ww,hh=points[0]
    h=int(w*16/9*hh/ww)
    out=Image.new('RGB',(w*cols,(h+22)*math.ceil(len(times)/cols)),'#12110f')
    pen=ImageDraw.Draw(out);font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',15)
    for i,t in enumerate(times):
        shot=f.draw(t+.00365)
        if area is not None:
            shot=shot.crop(tuple(round(v) for v in (cx*f.w,cy*f.h,(cx+ww)*f.w,(cy+hh)*f.h)))
        x,y=(i%cols)*w,(i//cols)*(h+22)
        out.paste(shot.resize((w,h),Image.Resampling.LANCZOS),(x,y))
        pen.text((x+9,y+h+2),f'{t:.3f} s',font=font,fill='#ffc178')
    out.save(D/(tag+'.jpg'),quality=97,subsampling=0)
if __name__=='__main__' and 'grid' in sys.argv:
    f=camera(1260,'grid')
    for t in (22,25):
        f.draw(t).crop((0,600,1260,1700)).save(D/f'positions{t}.jpg',quality=98,subsampling=0)
