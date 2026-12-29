from patch import *
DIFF=OUT/'光·21至26秒·上下对比.mp4'
REEL=OUT/'光·转脸前后7秒.mp4'
MOBILE=OUT/'光·转脸修订版·手机预览.mp4'
def publish_video(cmd,tmp,output):
 path=D/tmp
 run(cmd+['-movflags','+faststart','-metadata','title='+output.stem,path])
 path.replace(output)
 print(output.name,output.stat().st_size,flush=True)
def comparison():
 # Play both new and old frames on the same PTS, top and bottom. Keep the original direction.
 # Reframe only at the cut between the two groups of seats.
 font=r"fontfile='C\:/Windows/Fonts/msyhbd.ttc'"
 def view(i,txt,col,caption):
  return (f"[{i}:v]trim=start_frame=0:end_frame=300,settb=1/60,setpts=N,"
          "crop=1080:980:0:'if(lt(n,158),658,826)',scale=980:890:flags=lanczos,setsar=1,pad=1080:960:50:70:color=0x130f0c,"
          f"drawbox=x=51:y=22:w=4:h=27:color={col}:t=fill,"
          f"drawtext={font}:text='{txt}':x=72:y=20:fontsize=30:fontcolor={col},"
          f"drawtext={font}:text='{caption}':x=w-tw-52:y=24:fontsize=23:fontcolor=0xcbb291[s{i}];")
 graph=view(0,'终剪原版','0xf6ead4','21–26 秒')+view(1,'转脸修订版','0xffcd76','原速同步')+'[s0][s1]vstack=inputs=2:shortest=1,format=yuv420p[v]'
 cmd=['-ss','21','-t','5','-i',MOV,'-i',PATCH,'-filter_complex_threads','3','-filter_complex',graph,'-map','[v]','-map','0:a:0','-t','5','-c:a','aac','-b:a','224k','-c:v','libx264','-preset','fast','-threads','6','-crf','15','-g','60','-r','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
 publish_video(cmd,'diff.tmp.mp4',DIFF)
def preview():
 cmd=['-ss','20','-t','7','-i',FINAL,'-map','0:v','-map','0:a','-c:v','libx264','-preset','fast','-threads','6','-crf','15','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k']
 publish_video(cmd,'reel.tmp.mp4',REEL)
def mobile():
 cmd=['-i',FINAL,'-map','0:v','-map','0:a','-vf','scale=720:1280:flags=lanczos,setsar=1','-c:v','libx264','-threads','8','-preset','veryfast','-b:v','5700k','-maxrate','8100k','-bufsize','11400k','-g','120','-pix_fmt','yuv420p','-c:a','copy']
 publish_video(cmd,'mobile.tmp.mp4',MOBILE)
if __name__=='__main__':
 if 'diff' in sys.argv or len(sys.argv)==1:comparison()
 if 'reel' in sys.argv or len(sys.argv)==1:preview()
 if 'mobile' in sys.argv or len(sys.argv)==1:mobile()
