"""只剪用本项目的总主题和原有拟音。"""
from library import *
import soundfile as sf
from scipy import signal as sig
sys.path.insert(0,str(base.parent/'先导片/制作'))
import foley as F
R=48000
src=base.parent/'音乐/浮生有相/浮生有相-总主题曲·纯音乐版.wav'
song,rate=sf.read(src,dtype='float32',always_2d=True)
assert rate==R and song.shape==(R*240,2)
n=60*R
F.N=n;F.r=np.random.default_rng(24060);F.t=t=np.arange(n,dtype='float64')/R
F.a=np.zeros((n,2),dtype='float64')
score=np.zeros_like(F.a)
smooth=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
def take(place,seek,dur,gain,head,tail):
 p=int(R*place+.5);j=int(R*seek+.5);h=int(R*dur+.5)
 x=t[:h];sg= gain*smooth(x/head)*smooth((x[-1]-x)/tail)
 score[p:p+h]+=song[j:j+h]*sg[:,None]
take(0,0,8.49,1.64,.11,.74)
take(7.48,111.48,48.45,.99,.52,1.6)
take(51.78,231.78,8.22,2.58,2.74,1.36)
musicRide=F.env((0,1),(7,.9),(8.3,.68),(10.5,1.04),(12,1.24),(26,1.21),(27,1.34),(30,1.26),(31.7,.89),(33.1,.61),(34.9,.64),(37,.96),(41.77,.91),(42.77,.73),(43.09,.46),(43.245,.036),(43.75,.015),(44.23,.78),(45.82,.74),(49.1,.94),(51.92,1.18),(55,1.18),(56,1.14),(60,1))
score*=musicRide[:,None]
# 物件的音色有意跨镜延续。齿轮响到愿签，翻纸声延续到红绸，掌声在回头时让出空白。
F.gust(.08,2.7,.019,-.32);F.creak(.51,1.53,.32,.022)
for i in range(4):
 F.wood(.78+i,.043 if i<2 else .057,.15*(-1)**i,1.82-.38*(i%2))
 F.pin(.805+i,.009,-.12,1.18)
for i,(at,pan) in enumerate([(3.93,-.21),(5.49,.4),(6.31,-.39),(6.96,.44),(7.22,-.55),(7.48,.1)]):
 F.crumple(at,.47,pan,.043+i*.003,21+i)
F.gust(7.21,2.5,.023);F.thud(8.06,.109)
# 保留产房本来的风声
room,sr=sf.read(base.parent/'第一季/制作/mix0.wav',start=round(33.78*R),frames=round(1.45*R))
z=t[:len(room)];F.a[int(7.68*R):int(7.68*R)+len(room)]+=room*(.97*smooth(z/.28)*smooth((1.45-z)/.38))[:,None]
def brush(at,d,pan,g):
 z=F.clock(d);y=F.noise(len(z),830,6270)*np.sin(z*np.pi/d)**1.25*(1+.21*np.sin(71*z))
 F.put(at,y*g,pan)
for a,b,p in [(10.77,.46,-.2),(11.29,.36,.22),(11.85,.34,.06),(14.68,.41,-.06),(16.36,.66,.18),(17.23,.58,-.27),(18.29,.58,.13),(19.13,.62,-.1)]:
 brush(a,b,p,.017)
F.crumple(12.19,.72,.2,.043,22);F.wood(17.92,.064,.19,.82)
F.gust(19.96,3.8,.009,.28)
F.pin(21.81,.026,-.07,1.01);F.gust(23.12,2.11,.019,-.12)
F.wood(25.66,.06,-.45,.73);F.pin(26.63,.073,.18,.8);F.pin(26.67,.037,-.1,.88)
for j in range(6):
 F.crumple(27.13+.22*j,.45,.36*math.sin(j*3),.052,16)
F.wood(28.67,.043,-.2,1.43);F.wood(29.05,.051,.35,1.7);F.wood(29.45,.073,.1,1.4)
F.gust(29.09,2.06,.026,.12)
F.gong(30.65,.016,.17,.92);F.thud(31.98,.086)
F.gust(33.43,2.4,.028,-.3);F.pin(34.86,.048,.2,.86)
F.crumple(36.67,1.74,.05,.075,43)
for j in range(3):
 p=38.83+.701*j
 F.wood(p,.072,.2*(-1)**j,1.52)
 z=F.clock(.19);F.put(p,F.noise(len(z),780,4640)*np.exp(-z*28)*.11,.12)
F.gust(39.76,3.33,.041,-.1);F.crumple(40.56,1.52,-.35,.046,43);F.crumple(42.13,1.15,.26,.079,46)
F.thud(43.22,.094)
F.gust(43.64,4.21,.029,.1);F.wood(45.44,.068,.28,1.78);F.gust(47.36,4.63,.016,-.32)
for at,p,v in [(50.7,-.3,.055),(51.24,.15,.033),(51.64,-.45,.063),(52.02,.13,.044),(52.56,-.38,.061),(52.97,.32,.061)]:
 F.step(at,p,v)
F.crumple(53.41,1.03,.21,.059,32);F.gong(54.14,.021,.12,.96)
F.gust(53.6,5.5,.018,-.03)
for j in range(4):F.crumple(54.83+.73*j,.36,-.67+.38*j,.019,11)
F.wood(58.53,.051,-.1,1.65)
# 少量同空间混响，留出回头时的静默。
fo=F.a.copy()
for j in range(2):fo[:,j]+=F.echoes(F.a[:,1-j],.16)
ride=F.env((0,1),(42.98,1),(43.45,.04),(43.74,.04),(44.18,1),(60,1))
mix=(fo*ride[:,None]+score)*smooth(t/.058)[:,None]*smooth((60.-t)/.66)[:,None]
mix=sig.sosfilt(sig.butter(2,29,btype='highpass',fs=R,output='sos'),mix,axis=0)
mix=.87*np.tanh(mix*1.52/.87)
peak=np.max(abs(mix))
print(20*np.log10(peak),20*np.log10(np.mean(mix*mix)**.5))
sf.write(base/'记录/先导母线.wav',mix,R,'PCM_24')
