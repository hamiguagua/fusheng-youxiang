# 《浮生有相》第一季九支母版。建立单独的创作目录，初版和二集首轮精修保持原样。
from pathlib import Path
import os,sys
here=Path(__file__).resolve().parent
core=here.parent
ep2=core/'第二集'
fine=ep2/'精修'
sys.path[:0]=list(map(str,[here,fine,ep2,core]))
import studio as S
ns=S.__dict__
def take(folder,names):
 for name in names.split():
    p=folder/(name+'.py')
    if name in ('uniform','hush') and not p.exists():continue
    exec(compile(p.read_text('utf-8'),str(p),'exec'),ns)
edition=int(sys.argv[1])
number='一二三'[edition-1]
os.chdir(here)
ns.update({'core':core,'here':here,'edition':edition,'number':number,'releaseRoot':core.parent/'前三集发布版','firstBG':S.bg})
take(core,'paperwish report nickname')
if edition>1:
 S.base=ep2
 take(ep2,'stage westwindow clan twoeggs')
 S.secondBG=S.bg
take(fine,'texture paper brush bowl')
take(here,'continuity hands')
if edition==1:take(here,'earlier handcels writing')
elif edition==2:take(here,'retouch handcels writing')
else:
 take(here,'handcels third present uniform hush')
S.sceneId=int(sys.argv[2])
S.mixBase=[core,ep2,here][edition-1]
take(here,'master')
if __name__=='__main__':
 S.master(int(sys.argv[2]),sys.argv[3],list(map(float,sys.argv[4:])))
