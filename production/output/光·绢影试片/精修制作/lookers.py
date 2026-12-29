# 观众的回身发生在背光里。每个座位独立计算角度，所有人留在同一机位中。
# 以原画第720行为局部零点，标定脸部中点、半宽、半高、头肩倾角。
audience=[
(9,37,9,12,5),(41,31,10,12,3),(66,26,8,11,0),(142,24,9,12,0),(164,33,10,12,4),(200,28,11,13,0),
(248,35,9,12,0),(305,34,11,13,-5),(376,31,10,12,1),(425,34,11,12,-2),(492,37,10,13,-2),(521,34,10,12,0),
(598,30,11,12,3),(640,34,10,12,-1),(662,34,9,12,4),(715,27,12,14,-4),(775,36,11,14,-5),(889,28,11,13,1),
(145,48,11,15,12),(229,48,14,18,9),(272,54,15,18,-10),(344,47,13,17,6),(399,44,12,15,12),
(501,46,13,18,4),(542,43,12,16,0),(609,44,11,14,-3),(680,51,13,15,-9),(917,51,16,20,-3),
(101,55,22,28,13),(41,90,22,29,16),(183,82,30,38,11),(321,79,25,31,16),
(578,63,21,28,-8),(721,69,24,29,-11),(764,72,16,23,-7),(935,96,15,24,-6),(778,133,23,32,-12),
(253,131,33,43,10),(637,103,31,36,-13),
(837,106,47,53,-14),(690,179,47,53,-15),(120,183,46,62,20),
(217,241,47,55,17),(732,343,48,55,-19),(827,317,61,79,-22),(164,414,50,53,12)]
# 侧脸的颏部略收紧，颞部由帽檐或花钿压住。
@cache(2)
def audienceForm():
 rows=21;cols=19
 th=np.linspace(-pi/2,pi/2,cols)[None,:]
 v=np.linspace(-pi/2,pi/2,rows)[:,None]
 y=np.sin(v)
 r=np.cos(v)*(1-.116*y)
 return rows,cols,th,y,r
def glanceStart(i,x,y):
 return 46.905+.00305*y+.244*sin(i*1.98)+.092*cos(x*.097)
def theatreLook(t,i,pt):
 x,y,w,h,th0=pt
 t0=glanceStart(i,x,y)
 u=E(t0,t0+.91+.24*h/55,t)
 if u>=.9999:return
 a=(1-u)*pi
 d=1 if x<470 else -1
 rad0=th0*pi/180.
 co0=cos(rad0);si0=sin(rad0)
 # 发髻的衬底固定在观众的颈部而非银幕。
 U(x,y+720,1,th0)
 n,m,theta,V0,R=audienceForm()
 outline=s.Path.Polygon([(float(r*w),float(v*h)) for v,r in zip(V0[:,0],R[:,0])]+[(-float(r*w),float(v*h)) for v,r in zip(V0[::-1,0],R[::-1,0])],True)
 clip(outline)
 src=s.Rect.MakeLTRB(312+29*u+3*(i%3),853,518+42*u,1199)
 dst=s.Rect.MakeLTRB(-w-1,-h-1,w+1,h+1)
 c.drawImageRect(still('面向戏台.png'),src,dst,linearSample,paint('ffffff'))
 rect(-w-2,-h-1,2*w+4,2*h+2,lin(-w,0,w,0,'693918','2b1a10','110d0b','2a130b'),.32)
 for j in range(7):
  v=(j-3)*.28
  bez(.4*w*v,-h,w*(v-.06),-.58*h,w*(v+.22*sin(a)),h*.31,w*v*.42,h,'cf893b',.155+.066*cos(j*33),.64)
 if u>.004:
  q=d*w*R*np.sin(np.minimum(pi/2,theta+a))
  sy=V0*h+theta*0
  dy=sy+h*.061*sin(a)*(1-.51*V0)+.013*h*sin(2*a)*np.cos(theta)
  uvx=d*R*w*np.sin(theta)
  uv=np.stack([x+uvx*co0-sy*si0,720+y+uvx*si0+sy*co0],axis=-1).reshape(-1,2)
  pos=np.stack([q,dy],axis=-1).reshape(-1,2)
  lum=1-.36*min(1,a)*np.sin(np.minimum(pi/2,theta+a))**2-.084*sin(a)
  colors=(0xff000000+65793*np.uint32(255*(lum+0*V0))).flatten().tolist()
  mesh(list(map(tuple,pos.tolist())),list(map(tuple,uv.tolist())),colors,triangles(n,m),handMaterial('回首'))
 V()
 p(outline,'321d0e',.72*(1-u),.83)
 V()
def audienceTurn(t):
 if t<49.94:
  for i,pt in enumerate(audience):theatreLook(t,i,pt)
