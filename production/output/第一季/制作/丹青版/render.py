# 丹青版使用独立的渲染入口及输出目录。只读往集的原始作画、录音和动作。
from pathlib import Path
import sys,os
sys.dont_write_bytecode=True
folio=Path(__file__).resolve().parent
core=folio.parent
ep,idx=divmod(int(sys.argv[1]),10)
mode=sys.argv[2];times=list(map(float,sys.argv[3:]))
assert ep in range(1,6) and idx in range(3)
old=core/('第'+'一二三四五'[max(ep,3)-1]+'集')/('run.py' if ep<4 else 'four.py' if ep==4 else 'five.py')
sys.argv=['source.py',str(ep),str(idx)] if ep<4 else ['source.py',str(idx)]
g={'__name__':'dq','__file__':str(old)}
txt=old.read_text('utf8').split("if __name__==")[0].split('\nS.master(')[0]
os.chdir(old.parent);exec(compile(txt,str(old),'exec'),g)
ns=g['ns']; take=g['take']
trial=core/'第五集'/'美术试镜·丹青'
ns.update(folio=folio,trial=trial,releaseRoot=core.parent/'丹青版·前五集',setId=10*ep+idx)
if ep<4:
 take(core/'第四集','children gestures')
if ep!=5:
 take(core/'第五集','touch5 glass5')
reed_before=ns.get('reed')
take(trial,'actors drawing')
if callable(reed_before):ns['reed']=reed_before
ns.update(stagedActors=ns['face61'],originalRibbon=ns['ribbon4'],originalCuff=ns['cuff4'])
os.chdir(folio)
for f in ['style','young','adults','scene','montage','design','export']:
 if (folio/(f+'.py')).exists():take(folio,f)
ns['master'](idx,mode,times)
