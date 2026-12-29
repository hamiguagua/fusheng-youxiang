from report import *
from project import Basis
def run():
 f=Basis(180);cases=[];same=[];air={};codes={}
 for k in sorted(SHOW):
  if k<60 or k==310:continue
  f.bind(SHOW[k]);bs=f.ns.get('boards',['?']*10)[:];codes[k]=bs
  r=track(k);rows=r['rows'];cuts=r['cuts']
  for j in range(1,10):
   bt=bs[j].split('/')[-1];bf=bs[j-1].split('/')[-1]
   if not (bt.isnumeric() and bf.isnumeric() and int(bt)==int(bf)+1):continue
   end=int(np.ceil((cuts[j]-.00365)*15))
   q0=rows[end-1];q1=rows[end];assert (q0[0],q1[0])==(j-1,j)
   u={p[0]:p[1:] for p in q0[1] if p[0][0]=='s'};v={p[0]:p[1:]for p in q1[1]if p[0][0]=='s'}
   h={p[0]:p[1:] for p in q0[1] if p[0][0]=='h'};hh={p[0]:p[1:]for p in q1[1]if p[0][0]=='h'}
   if not u or u.keys()!=v.keys() or h.keys()!=hh.keys():continue
   fixed=[name for name in u if np.hypot(u[name][4]-v[name][4],u[name][5]-v[name][5])<35. and abs(u[name][6]-v[name][6])<.15]
   if not fixed or len(fixed)<len(u):continue
   delta=[max(abs(u[a][i]-v[a][i]) for a in fixed) for i in (7,8,9,10,11,13,14)]
   item=dict(k=k,title=SHOW[k]['title'],j=j,board=bt,actors=list(u),delta=[round(q,2) for q in delta],values=[[a,u[a][7:],v[a][7:]]for a in fixed])
   same.append(item)
   if max(delta[0],delta[1],delta[4],delta[3]/16,delta[2]/6,delta[-1])>.18:cases.append(item)
 storejson(WORK/'接戏.json',dict(cases=cases,same=same,boards=codes))
 print('same',len(same),len(set(i['k']for i in same)),'cases',len(cases),len(set(i['k']for i in cases)))
 print(' '.join(str(i['k'])+'-'+str(i['j'])for i in cases))
 for i in cases[:8]:print(i['k'],i['j'],i['actors'][:3],i['delta'])
if __name__=='__main__':run()
