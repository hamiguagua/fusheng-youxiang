# 浮生有相 · 第一季第四集。前作只读，新的镜头、封面与发布文件分别落在独立目录。
from pathlib import Path
import os, sys
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
core=here.parent
ep2=core/'第二集'; fine=ep2/'精修'; prev3=core/'第三集'
sys.path[:0]=list(map(str,[here,fine,ep2,core]))
import studio as S
ns=S.__dict__
def take(folder,names):
 for name in names.split():
    p=folder/(name+'.py')
    exec(compile(p.read_text('utf-8'),str(p),'exec'),ns)
os.chdir(here)
ns.update({'core':core,'here':here,'edition':4,'number':'四','releaseRoot':core.parent/'第四集发布版','firstBG':S.bg})
take(core,'paperwish report nickname')
S.base=ep2
take(ep2,'stage westwindow clan twoeggs')
S.secondBG=S.bg
take(fine,'texture paper brush bowl')
take(prev3,'continuity hands handcels')
S.sceneId=int(sys.argv[1])
S.mixBase=here
take(here,'camera4 children gestures toys starlet yardprops tumble courtyard meeting export4')
S.master(S.sceneId,sys.argv[2],list(map(float,sys.argv[3:])))
