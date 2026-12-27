import struct,os,re,glob
# The folder of the game, from the environment variable SA_GAME.
R=os.environ['SA_GAME'].rstrip('/\\')+'/'
class Img:
    def __init__(s,p):
        s.f=open(p,'rb'); m,n=struct.unpack('<4sI',s.f.read(8)); assert m==b'VER2'
        s.d={}
        for i in range(n):
            o,a,b,nm=struct.unpack('<IHH24s',s.f.read(32)); s.d[nm.split(b'\0')[0].decode('latin1').lower()]=(o*2048,(a or b)*2048)
    def get(s,n):
        o,l=s.d[n.lower()]; s.f.seek(o); return s.f.read(l)
def chunks(b,o,e):
    while o+12<=e:
        t,l,v=struct.unpack_from('<III',b,o)
        if t==0 and l==0: return
        yield t,o+12,min(o+12+l,e); o+=12+l
def frames(b):
    "list of (name, parent index, position, rotation) for every frame of a clump"
    for t,o,e in chunks(b,0,len(b)):
        if t!=0x10: continue
        for t2,o2,e2 in chunks(b,o,e):
            if t2!=0x0E: continue
            it=list(chunks(b,o2,e2)); n=struct.unpack_from('<I',b,it[0][1])[0]; out=[]
            for i in range(n):
                v=struct.unpack_from('<12fiI',b,it[0][1]+4+56*i); out.append(['',v[12],v[9:12],v[:9]])
            for i,(t3,o3,e3) in enumerate(it[1:1+n]):
                for t4,o4,e4 in chunks(b,o3,e3):
                    if t4==0x253F2FE: out[i][0]=b[o4:e4].split(b'\0')[0].decode('latin1').lower()
            return out
def carmods(p=R+'data/carmods.dat'):
    sec=None; cars={}
    for l in open(p,encoding='latin1'):
        l=l.strip()
        if l in('link','mods','wheel'): sec=l; continue
        if l=='end': sec=None; continue
        if sec=='mods' and l and l[0]!='#':
            q=[x.strip() for x in l.split(',') if x.strip()]; cars[q[0].lower()]=q[1:]
    return cars
def ide():
    v={}; on=False
    for l in open(R+'data/vehicles.ide',encoding='latin1'):
        l=l.split('#')[0].strip()
        if l=='cars': on=True; continue
        if l=='end': on=False
        if on and l:
            q=[x.strip() for x in l.split(',')]; v[q[1].lower()]=q
    return v
