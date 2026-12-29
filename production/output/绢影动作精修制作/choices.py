"""保存成片复看判断和回看段的三个取样位置，便于从记录追到成片。"""
from passage import *
import csv
from collections import Counter
def review():
 z=collate()
 notes={
  10:'前段是走秒，后段连续切入四张心愿签',
  11:'鞭炮炸开的火星',
  40:'贴星星时的近景，画面上缘可以看到一次眨眼',
  262:'桥边与舞台的场景切换，前景人物接着上一个动作',
  282:'师傅让阿衡听十只钟，按各自的节拍跳格',
  310:'保留已经确认的《光》。转过脸后，镜头切回观众背面',
  320:'不同的窗口依次亮灯',
  341:'工资单从月薪字样翻到具体金额',
  351:'背景从书房切到另一间屋子，狼面具位置连续',
  360:'状态格逐个切换',
  370:'右上角的倒数牌换数字，烛火另按风的方向依次熄灭',
  410:'挂历换日期，下落的纸片各自保留脱落时的日期并从画外离开',
  451:'记录上多写了一夜',
  510:'楼里的灯一扇一扇熄灭',
  580:'数字随复制数量变化',
  620:'存折上的余额和日历日期切换',
  671:'修理铺的物件依次切换。钟、箱子、木马、自行车和手表共用同一背景',
  672:'从两位老同学切入纸面和握笔的手',
 }
 assert all(k in notes for k,i,p,s,x,y,j in z)
 assert all(590<=y<=715 for k,i,p,s,x,y,j in z if k==410)
 with (LOG/'保留切点及局部变化.csv').open('w',encoding='utf-8-sig',newline='') as fh:
  writer=csv.writer(fh)
  writer.writerow(['编号','片名','帧序号（从零开始）','时间（秒）','检测中心横坐标','检测中心纵坐标','保留依据'])
  for k,i,p,s,x,y,j in sorted(z):
   note=notes[k]
   if k==10:note='挂钟秒针按秒跳格' if i<600 else '按原节奏切换心愿签'
   writer.writerow([k,SHOW[k]['title'],i,round(i/60,4),x,y,note])
 shots=json.loads((WORK/'动作时间点.json').read_text('utf8'))
 partial=json.loads((LOG/'编码边界.json').read_text('utf8'))
 assert not partial['alerts']
 seams=json.loads((LOG/'动作局部差异.json').read_text('utf8'))
 assert len(seams)==sum(len(t)for t in MATCH.values())
 assert {i[0] for i in seams if i[3]>8 or i[4]>27}<={262,291,331,341,351,370,581,671,672}
 for k,q in shots.items():
  p=PROOF/'回看片段'/k
  assert q[1] and q[1]!='看这一段'
  assert p.with_suffix('.jpg').exists() and json.loads(p.with_suffix('.json').read_text('utf8'))==[movie(int(k)).stat().st_mtime_ns,q[0],q[2]]
 print('保留的节奏与剪辑',len(z),'涉及',len(Counter(q[0]for q in z)),'回看三格',3*len(shots),'接戏',len(seams),'编码边界',sum(len(t) for t in partial['candidates'].values()))
if __name__=='__main__':review()
