"""放映页的单段回看点，单位为秒。每个点都落在已重拍的镜头，优先展示动作表演。"""
from visual_pass import *
from links import MATCH
import bisect
manual={
 10:(33.95,'婴儿的表情',37.86),11:(33.16,'举起画纸',36.93),20:(23.5,'窗上的人影',26.64),21:(12.04,'老人的神情',15.51),
 22:(20.65,'捧着红鸡蛋',23.73),31:(5.04,'父亲的神情',8.75),40:(5.05,'孩子的目光',8.73),41:(10.21,'脚下一绊',13.54),
 51:(20.65,'伸向门环',23.98),52:(21.3,'举起双手',24.62),71:(44.42,'追着木马跑',48.53),
 80:(11.98,'追蜻蜓',16.10),100:(4.99,'写人字',8.84),102:(5.75,'写人字',10.43),
 101:(47.4,'回头找父亲',51.10),111:(30.96,'奖状落下',35.52),
 190:(41.15,'看向镜子',44.70),222:(42.25,'一起走',46.33),310:(20.4,'观众回头',26.0),
 321:(33.95,'敬酒',37.90),331:(31.4,'放下手',34.4),341:(26.5,'指尖离开',30.47),
 352:(46.81,'举手抚胸',49.65),390:(40.53,'系上红花',43.4),402:(32.4,'院子里的双人舞',35.6),
 410:(47.08,'窗前抬手',50.93),421:(28.79,'拿着遥控器',32.98),450:(32.85,'镜中的手',38.63),451:(35.81,'提笔',41.45),452:(28.8,'抬笔再落笔',32.13),
 470:(39.8,'掌声',43.55),571:(19.7,'电话里的停顿',22.9),650:(32.07,'合上笔画',36.7),670:(44.08,'捧起欠条',47.95),672:(31.9,'一笔山水',35.82),
 700:(18.19,'灯里的回忆',22.25),710:(21.1,'收拾行李',25.85),720:(26.24,'阿照的目光',30.16),721:(28.42,'阿衡的目光',31.23),722:(13.25,'童年的路',16.05)}
manual.update({
 370:(45.25,'吹灭蜡烛',49.25),380:(49.9,'伞前的行人',54.43),
 520:(15.42,'屋檐落下',19.4),582:(17.15,'传送带停下',21.15),
 651:(20.51,'指针归位',25.42),711:(42.81,'秋千与落叶',47.96)
})
def build():
 reduced()
 out={};series=json.loads((WORK/'动作普查.json').read_text(encoding='utf8'))['movies']
 for k in sorted(SHOW):
  if k in manual:
   start,note,end=manual[k]
  else:
   t=find_time(k)
   notes=series[str(k)]
   cuts=notes['cuts'] if k>=60 else [0,SHOW[k]['length']]
   j=bisect.bisect_right(cuts,t)-1
   if not (0<=j<len(cuts)-1):raise ValueError((k,t))
   left=right=j
   while left in MATCH[k]:left-=1
   while right+1 in MATCH[k]:right+=1
   a=cuts[left]+.02;b=cuts[right+1]-.04
   if k>=60 and j>=10:raise ValueError((k,t))
   if k>=60 and not notes['scenes'].get(str(j)):print('复看',k,t,j,flush=True)
   length=min(3.9,b-a)
   start=round(max(a,min(t-.43*length,b-length))*60)/60
   end=round((start+length)*60)/60
   note='看这一段'
  if not (0<=start<end<=SHOW[k]['length']):raise ValueError((k,start,end))
  out[k]=[round(start,4),note,round(end,4)]
 assert len(out)==216
 names=json.loads((WORK/'片段名.json').read_text('utf8'))
 assert set(names)==set(map(str,out))
 for k,q in out.items():
  q[1]=names[str(k)]
  assert len(q[1])<=8
 storejson(WORK/'动作时间点.json',out)
 print('完成',len(out),'个片段')
if __name__=='__main__':build()
