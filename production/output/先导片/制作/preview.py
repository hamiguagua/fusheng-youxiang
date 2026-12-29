# coding: utf-8
import story as M
from story import *
from rivergl import Finish
for name in ['objects','balance','spring']:
    exec((ROOT/(name+'.py')).read_text('utf8'),M.__dict__)
fps=24;duration=60
def scene(t):
    c=M.c
    if t<5.5:M.opening(t)
    elif t<8.75:M.paper(t-5.5)
    elif t<12.5:
        a=(t-8.75)*1.35
        M.portrait(a)
        M.glow(480,324,106,'ffc65c',.32*E(1.8,3.8,a))
        if a>1.75:
            m.c.save(); m.c.clipRect(s.Rect.MakeLTRB(386,80,550,845))
            M.bird(a,610-86*(a-1.75),559-(a-1.75)*128,.54,-19,1,-1,.63*E(1.75,2.41,a));m.c.restore()
    elif t<16:M.toys(t-12.5)
    elif t<19.75:M.clockshot(t-16)
    elif t<23.5:M.repair(t-19.75)
    elif t<25.25:m.hall(2.2+1.86*(t-23.5))
    elif t<27.75:
        v=1.13+(t-25.25)*1.73;m.hand(v);m.paperPalm(v)
    elif t<31.625:m.transformation(.27+(t-27.75)*1.829)
    elif t<34.5:M.repair(t-31.625,1)
    elif t<37.25:M.repair(t-34.5,2)
    elif t<39.2916:m.lookback(1.55+1.83*(t-37.25))
    elif t<40.708:M.clockshot(t-39.29166,True)
    elif t<42.083:
        c.clear(col('040a11'));m.glow(270,480,111,'ffa743',.168*E(41.17,40.698,t))
        m.star(270,480,3.2,E(41.34,40.7,t));m.dust(t,37,.28)
    elif t<45.5:M.paper(t-42.083,True)
    elif t<50.7083:M.summer(t-45.5)
    elif t<55.6666:M.shore(t-50.7083)
    else:M.ending(t-55.6666)
    if 23.16<t<23.71:m.rect(0,0,540,960,'070613',.7*exp(-((t-23.48)/.153)**2))
    if 37.1<t<37.5:m.rect(0,0,540,960,'610f0c',.31*exp(-((t-37.22)/.094)**2))
    if 45.46<t<46.03:m.rect(0,0,540,960,'fff4ce',.84*E(46.03,45.5,t))
    if 50.16<t<51.06:m.rect(0,0,540,960,'ffebbd',.975*exp(-((t-50.697)/.159)**2))
    if 55.18<t<56.0:m.rect(0,0,540,960,'040b16',.87*exp(-((t-55.666)/.245)**2))
def render(w,times,dest=None):
    import time
    start=time.monotonic()
    h=int(w*16/9)
    gpu=Finish(w,h);ctx=s.GrDirectContext.MakeGL()
    surf=s.Surface.MakeRenderTarget(ctx,s.Budgeted.kNo,s.ImageInfo.MakeN32Premul(w,h),4)
    c=m.c=M.c=surf.getCanvas()
    if dest:
        proc=subprocess.Popen([ff,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','7','-preset','veryfast','-crf','17','-maxrate','19M','-bufsize','36M','-g','48','-movflags','+faststart',str(dest)],stdin=subprocess.PIPE)
    frames=[]
    for i,t in enumerate(times):
        t=float(t)
        c.clear(col('080e19'));c.save();c.scale(w/540,w/540);scene(t)
        c.restore();assert c.getSaveCount()==1,(t,c.getSaveCount())
        fade=E(-.15,.52,t)*E(59.94,59.4,t)
        if 42<t<42.25:fade*=E(42.045,42.245,t)
        data=gpu.render(surf.toarray(),t,float(fade));ctx.resetContext()
        if dest:
            proc.stdin.write(data)
            if i%96==0:print('frame',i,'seconds',round(time.monotonic()-start,1),flush=True)
        else:
            pic=Image.frombytes('RGB',(w,h),data)
            if w>=540:pic.save('review%07.3f.jpg'%t,quality=96,subsampling=0)
            frames.append(pic)
    if dest:proc.stdin.close();assert proc.wait()==0;return
    if w<540:
        for a in range(0,len(frames),12):
            group=frames[a:a+12];n=4
            sheet=Image.new('RGB',(n*w,h*((len(group)+n-1)//n)))
            for j,img in enumerate(group):sheet.paste(img,((j%n)*w,(j//n)*h))
            sheet.save('board%d.jpg'%a,quality=94)
if __name__=='__main__':
    if sys.argv[1]=='cut':render(1080,np.arange(fps*duration)/fps,'画面.mp4')
    elif sys.argv[1]=='boards':
        render(261,[.76,3.64,5.04,6.21,7.43,8.4,9.13,11.83,12.8,14.63,16.74,18.83,20.12,22.75,24.32,25.97,27.4,28.3,29.72,30.92,31.84,33.54,34.6,36.86,38.77,39.4,40.2,42.52,43.69,44.44,45.89,47.17,48.81,50.35,51.39,53.36,54.56,55.88,56.56,58.1])
    else:render(int(sys.argv[1]),[float(q) for q in sys.argv[2:]])
