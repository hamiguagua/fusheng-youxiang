# photography, titles and export
def cover(e):
    c.clear(col('07101b'))
    posterArt(e)
    rect(-12,-10,573,376,grad(0,0,0,366,('030b19',.94),('0b111d',.74),('071724',0)))
    label('浮生有相',270,84,24,'fbe7c2',1,9,'STKAITI')
    ln(128,76,179,76,'dfb776',.85,.91);ln(361,76,412,76,'dfb776',.85,.91)
    if e==2 and edition==2:
        title('一样的',270,142,48)
        title('红鸡蛋',270,235,93)
    else:title(titles[e],270,225,94 if e==2 else (125 if e==1 else 136))
    rect(-5,210,550,141,grad(0,211,0,349,('07101d',0),('051423',.67 if e==2 else .47),('051023',0)))
    label(epnames[e]+'  ·  第一季  /  第'+number+'集',270,285,20,'ffedc2',1,2,'STKAITI')
    rect(-15,708,570,263,grad(0,708,0,968,('060d1b',0),('050c16',.89)))
    label(blurb[e],270,855,21,'ffefc5',1,2,'STSONG')
    ln(240,890,261,890,'e7ae58',.87,.83);ln(279,890,300,890,'e7ae58',.87,.83)
    poly([(270,886),(274,890),(270,894),(266,890)],'e7ae58')
    dust(3,107,.62)
def master(e,mode,items=None):
    global c
    ts=dur[e];q=[visitA,visitB,visitC][e]
    stem=epnames[e]+f'-S01E0{edition}-'+titles[e]+'-精修版'
    out=releaseRoot/epnames[e]
    release=mode in ('render','cover')
    if release:out.mkdir(parents=True,exist_ok=True)
    w=1620 if release else (1080 if mode=='check' else 540 if mode=='look' else 270)
    h=w*16//9
    from grade import Finish
    finish=Finish(w,h);ctx=s.GrDirectContext.MakeGL()
    surf=s.Surface.MakeRenderTarget(ctx,s.Budgeted.kNo,s.ImageInfo.MakeN32Premul(w,h),4)
    c=m.c=M.c=surf.getCanvas()
    def draw(t,poster=False):
        c.clear(col('071423'));c.save();c.scale(w/540,w/540)
        if poster:cover(e)
        else:q(t)
        c.restore()
        assert c.getSaveCount()==1,(t,c.getSaveCount())
        alpha=1. if poster else E(-.07,.46,t)*E(ts-.033,ts-.68,t)
        data=finish.render(surf.toarray(),float(t),float(alpha))
        ctx.resetContext()
        return data
    if not release:
        checks=items or shots[e]
        for j,t in enumerate(checks):
            im=Image.frombytes('RGB',(w,h),draw(float(max(0,t)),t<0))
            im.save('e%d_%d_%07.3f.jpg'%(edition,e,t),quality=96,subsampling=0)
        return
    coverimg=Image.frombytes('RGB',(w,h),draw(0,True)).resize((1080,1920),Image.Resampling.LANCZOS)
    coverimg.save(out/(stem+'-封面.jpg'),quality=97,subsampling=0)
    coverimg.thumbnail((360,640));coverimg.save('cover'+str(edition)+str(e)+'.jpg',quality=96)
    if mode=='cover':return
    target=out/(stem+'.mp4')
    proc=subprocess.Popen([ff,'-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-i',str(mixBase/('mix%d.wav'%e)),'-map','0:v:0','-map','1:a:0','-vf','scale=1080:1920:flags=lanczos+accurate_rnd+full_chroma_int:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','9','-preset','veryfast','-crf','15.2','-maxrate','18200k','-bufsize','36M','-g','48','-c:a','aac','-b:a','256k','-ar','48000','-metadata','title='+epnames[e]+' · 第一季第'+number+'集《'+titles[e]+'》','-metadata','album=浮生有相','-movflags','+faststart',str(target)],stdin=subprocess.PIPE)
    st=time.monotonic()
    for j in range(ts*24):
        proc.stdin.write(draw(j/24))
        if j%384==0:print(stem,j,'/',ts*24,'frames',round(time.monotonic()-st,1),flush=True)
    proc.stdin.close();assert proc.wait()==0
    print('finished',target.name,round(time.monotonic()-st,1),flush=True)
