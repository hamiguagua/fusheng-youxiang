def master(e,mode,items=None):
    global c
    ts=dur[e];q=[visitA,visitB,visitC][e]
    stem=epnames[e]+f'-S01E0{edition}-'+titles[e]+'-丹青版'
    out=releaseRoot/epnames[e]
    release=mode in ('render','cover')
    if release:out.mkdir(parents=True,exist_ok=True)
    w=1620 if release else (1080 if mode=='check' else 540 if mode in ['look','compare'] else 270)
    h=w*16//9
    from grade import Finish
    finish=Finish(w,h);ctx=s.GrDirectContext.MakeGL()
    surf=s.Surface.MakeRenderTarget(ctx,s.Budgeted.kNo,s.ImageInfo.MakeN32Premul(w,h),4)
    c=m.c=M.c=surf.getCanvas()
    if "makeStages" in globals():makeStages(e)
    def draw(t,poster=False):
        c.clear(col('071423'));c.save();c.scale(w/540,w/540)
        if poster:cover(e)
        else:
            q(t)
            if "sealEnd" in globals():sealEnd(t,e)
        c.restore()
        assert c.getSaveCount()==1,(t,c.getSaveCount())
        alpha=1. if poster else E(-.07,.46,t)*E(ts-.033,ts-.68,t)
        data=finish.render(surf.toarray(),float(t),float(alpha))
        ctx.resetContext()
        return data
    if not release:
        checks=items or shots[e]
        if mode=='proof' or mode=='compare':
            checklist=[-1]+list(checks)
            columns=5;cw=162 if mode=='proof' else 268;ch=cw*16//9
            page=Image.new('RGB',(cw*columns, ch*((len(checklist)+columns-1)//columns)),'#10141e')
            for j,t in enumerate(checklist):
                pic=Image.frombytes('RGB',(w,h),draw(max(t,0),t<0))
                page.paste(pic.resize((cw,ch),Image.Resampling.LANCZOS),(j%columns*cw,j//columns*ch))
            page.save('场次%d.jpg'%setId,quality=94)
            return
        for j,t in enumerate(checks):
            im=Image.frombytes('RGB',(w,h),draw(float(max(0,t)),t<0))
            im.save('e%d_%d_%07.3f.jpg'%(edition,e,t),quality=96,subsampling=0)
        return
    coverimg=Image.frombytes('RGB',(w,h),draw(0,True)).resize((1080,1920),Image.Resampling.LANCZOS)
    coverimg.save(out/(stem+'-封面.jpg'),quality=97,subsampling=0)
    coverimg.thumbnail((360,640));coverimg.save('cover'+str(edition)+str(e)+'.jpg',quality=96)
    if mode=='cover':return
    target=out/(stem+'.mp4')
    proc=subprocess.Popen([ff,'-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-i',str(mixBase/('mix%d.wav'%e)),'-map','0:v:0','-map','1:a:0','-vf','scale=1080:1920:flags=lanczos+accurate_rnd+full_chroma_int:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','9','-preset','veryfast','-crf','15.35','-maxrate','18200k','-bufsize','36M','-g','48','-c:a','aac','-b:a','256k','-ar','48000','-metadata','title='+epnames[e]+' · 第一季第'+number+'集《'+titles[e]+'》','-metadata','album=浮生有相','-movflags','+faststart',str(target)],stdin=subprocess.PIPE)
    st=time.monotonic()
    for j in range(ts*24):
        proc.stdin.write(draw(j/24))
        if j%800==0:print(stem,j,'/',ts*24,'frames',round(time.monotonic()-st,1),flush=True)
    proc.stdin.close();assert proc.wait()==0
    print('finished',target.name,round(time.monotonic()-st,1),flush=True)
