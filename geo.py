from lib import *
import numpy as np
def model(b):
    "frames (name,parent,local 4x4,world 4x4) and atomics (frame, verts, tris)"
    fr=frames(b); L=[];W=[]
    for n,p,pos,rot in fr:
        m=np.eye(4); m[0,:3]=rot[0:3]; m[1,:3]=rot[3:6]; m[2,:3]=rot[6:9]; m[3,:3]=pos  # row vectors
        L.append(m); W.append(m if p<0 or p>=len(fr) else m@W[p])
    geos=[];ats=[]
    for t,o,e in chunks(b,0,len(b)):
        if t!=0x10: continue
        for t2,o2,e2 in chunks(b,o,e):
            if t2==0x1A:
                for t3,o3,e3 in chunks(b,o2,e2):
                    if t3!=0xF: continue
                    s=next(chunks(b,o3,e3))[1]; fl,nt,nv,nm=struct.unpack_from('<4I',b,s); q=s+16
                    assert not fl&0x01000000
                    if fl&8: q+=4*nv
                    k=(fl>>16)&255 or (2 if fl&0x80 else 1 if fl&4 else 0); q+=8*nv*k
                    tr=np.frombuffer(b,'<u2',nt*4,q).reshape(-1,4)[:,[1,0,3]].astype(int); q+=8*nt+16
                    hv,hn=struct.unpack_from('<II',b,q); q+=8
                    geos.append((np.frombuffer(b,'<f4',nv*3,q).reshape(-1,3).astype(float),tr))
            if t2==0x14:
                s=next(chunks(b,o2,e2))[1]; f,g=struct.unpack_from('<II',b,s); ats.append((f,g))
    return [(f[0],f[1],l,w) for f,l,w in zip(fr,L,W)],[(f,)+geos[g] for f,g in ats]
def xf(v,w): return v@w[:3,:3]+w[3,:3]
SKIP=('_dam','_vlo','wheel')
def body(b,want=None):
    fr,at=model(b); out=[]
    for f,v,t in at:
        n=fr[f][0]
        if any(s in n for s in SKIP): continue
        if want and n not in want: continue
        out.append((n,xf(v,fr[f][3]),t))
    return fr,out
def height(parts,x,y):
    "highest body surface at x,y"
    best=None
    for n,v,t in parts:
        a,b_,c=v[t[:,0]],v[t[:,1]],v[t[:,2]]
        d=(b_[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b_[:,0])*(a[:,1]-c[:,1]); ok=abs(d)>1e-9; d=np.where(ok,d,1)
        l=((b_[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b_[:,0])*(y-c[:,1]))/d; m=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/d; k=1-l-m
        i=ok&(l>=-1e-6)&(m>=-1e-6)&(k>=-1e-6)
        if i.any():
            z=(l*a[:,2]+m*b_[:,2]+k*c[:,2])[i].max()
            if best is None or z>best[0]: best=(z,n)
    return best
