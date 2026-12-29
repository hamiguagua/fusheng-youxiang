import numpy as np, soundfile as sf
from scipy import signal as s
R=48000
D=60
N=D*R
r=np.random.default_rng(3452)
a=np.zeros((N,2))
t=np.arange(N)/R
def env(*v):return np.interp(t,*zip(*v))
def noise(n,low,hi,o=2):
 x=s.sosfilt(s.butter(o,[low,hi],fs=R,btype='bandpass',output='sos'),r.normal(size=n))
 return x/x.std()
def clock(d):return np.arange(round(R*d))/R
def put(u,y,pan=0,tail=True):
 i=round(u*R)
 if i>=N:return
 end=min(i+len(y),N)
 a[i:end,:]+=y[:end-i,None]*np.sqrt([1-pan,1+pan])
def echoes(q,amp=.24):
 ir=noise(int(1.83*R),160,4800)*np.exp(-clock(1.83)*3.52)
 ir[:1500]=0;ir=ir/np.linalg.norm(ir)*amp
 return s.fftconvolve(q,ir)[:N]
def gong(u,level,pan,k=1):
 w=clock(9);y=0*w
 for f,g,d in [(85,1,2.31),(87.4,.43,2.2),(147,.32,2.4),(183,.45,1.34),(229,.38,2.4),(234,.23,2.03),(358,.19,1.89),(402,.14,2.6),(542,.17,1.51),(724,.119,1.2),(972,.04,.72),(1243,.075,.83),(1752,.042,.7),(2513,.022,.39)]:
  phase=f*k*(w-.012*(1-np.exp(-w*4)))+.005*np.sin(w*22)
  y+=np.sin(np.pi*2*phase)*g*np.exp(-w/d)*(1-np.exp(-w*(24+f*.03)))
 y+=noise(len(w),380,3300)*np.exp(-w*21)*.22
 put(u,level*y,pan)
def pin(u,level,pan,k):
 w=clock(2.4);q=noise(len(w),1660,8600)*np.exp(-w*450)*.5
 for f,g,d in [(1760,.68,.29),(2231,.58,.21),(3122,.23,.15),(4410,.23,.06),(5207,.09,.04)]:
  q+=np.sin(6.283*w*f*k)*np.exp(-w/d)*g
 put(u,q*level*(1-np.exp(-w*5300)),pan)
def wood(u,level,pan,k):
 w=clock(.8);y=noise(len(w),120,3400)*np.exp(-w*145)*.42
 for f,d in [(183,.093),(389,.079),(704,.048),(1320,.013)]:
  y+=np.sin(w*6.283*f*k)*np.exp(-w/d)
 put(u,level*y*(1-np.exp(-w*2200)),pan)
def creak(u,d,pan,level):
 w=clock(d)
 speed=r.uniform(19,31)
 y=np.zeros(len(w))
 f=r.uniform(267,451)*(1+.16*np.sin(w*14)+.04*np.sin(w*26)+w*.17)
 for i in [1,2,3,5]:
  y+=np.sin(6.283*np.cumsum(f)/R*i)*np.exp(-i*.51)
 y+=.48*noise(len(w),740,2690)
 y*=np.sin(np.pi*w/d)**1.25*(.15+.85*np.maximum(0,np.sin(w*speed+np.sin(w*16)))**4)
 put(u,level*y,pan)
def thud(u,level):
 w=clock(1.45);y=np.sin(6.283*(49*w+2.32*(1-np.exp(-w*21))))*np.exp(-5.9*w)+.19*noise(len(w),75,160)*np.exp(-11*w)
 put(u,level*y*(1-np.exp(-w*140)))
def gust(u,d,level,pan=0):
 w=clock(d);y=noise(len(w),90,480)+.24*noise(len(w),599,1470)+.12*noise(len(w),2560,4810)
 put(u,y*level*(np.sin(w*np.pi/d)**2),pan)


# No music or voice. Original foley matched to the new stages of the turn.
def crumple(at,length,pan,gain,count):
    w=clock(length);y=0*w
    for _ in range(count):
        ii=int(len(w)*r.uniform(.01,.95))
        span=round(r.uniform(.006,.057)*R)
        z=clock(span/R);f=r.uniform(760,2400)
        one=noise(span,f,f+r.uniform(1220,5380),1)*np.exp(-z*4.32/z[-1])
        one+=np.sin(2*np.pi*z*f*.58)*np.exp(-z*225)*.43
        n=min(len(one),len(w)-ii);y[ii:ii+n]+=one[:n]*r.uniform(.14,.83)
    y+=.112*noise(len(w),750,7290)
    put(at,y*np.sin(w*np.pi/length)**.72*gain,pan)
def step(at,pan,gain):
    thud(at+.02,gain*.58);wood(at,.32*gain,pan,.59)
    w=clock(.32)
    spl=noise(len(w),1450,6100)*np.exp(-w*20)
    put(at,spl*gain*.38,pan)
    for j in range(7):
        w=clock(.055)
        put(at+r.uniform(.018,.19),gain*.12*(np.sin(w*r.uniform(3480,9910))+noise(len(w),1740,6330))*np.exp(-w*119),pan)
