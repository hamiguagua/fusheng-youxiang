"""帧内角色动作数据。原始浮点数拆为高低两部，在颅面着色器内恢复。"""
import numpy as np,skia as s
class FaceBus:
 def __init__(self,f):
  self.t=f.g.texture((6,48),4,dtype='f2')
  self.bt=s.GrBackendTexture(6,48,s.GrMipmapped.kNo,s.GrGLTextureInfo(3553,self.t.glo,34842))
  self.tex=s.Image.MakeFromTexture(f.ctx,self.bt,s.GrSurfaceOrigin.kTopLeft_GrSurfaceOrigin,s.kRGBA_F16_ColorType,s.kUnpremul_AlphaType)
  self.child=self.tex.makeRawShader()
  self.pos=0;self.v={}
 def next(self):self.pos=0
 def send(self,values,infant=False):
  y=self.pos;self.pos+=1
  if y>=48:raise RuntimeError('actor allocation')
  a=np.array(values,dtype=np.float32);hi=a.astype(np.float16)
  lo=(a-hi.astype(np.float32)).astype(np.float16)
  self.t.write(hi.tobytes()+lo.tobytes(),viewport=(0,y,len(a)//2,1))
  if (y,infant) not in self.v:
   P=[(0,0),(941,0),(941,1672),(0,1672)] if infant else [(-22,0),(790,0),(790,989),(-22,989)]
   U=[(i,j+2048*y) for i,j in P]
   self.v[y,infant]=s.Vertices.MakeCopy(s.Vertices.kTriangles_VertexMode,P,U,[0xffffffff]*4,[0,1,2,0,2,3])
  return self.v[y,infant]
