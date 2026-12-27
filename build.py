import sys; sys.path.insert(0,sys.argv[1]); from geo import *; from spec import *
from PIL import Image,ImageDraw
g=Img(R+'models/gta3.img'); cm=carmods()
D={'bntl':'ug_bonnet_left','bnt_':'ug_bonnet','spl_':'ug_spoiler','wg_l':'ug_wing_left','lgt_':'ug_lights','rf_b':'ug_roof','nto_':'ug_nitro','exh_':'exhaust_ok'}
def add_frames(b,new):
    "append named frames to the frame list; new = [(name,parent,local 4x4,flags)]"
    # locate clump and frame list headers
    ct,cl,cv=struct.unpack_from('<III',b,0); assert ct==0x10
    o=12
    while True:
        t,l,ver=struct.unpack_from('<III',b,o)
        if t==0xE: break
        o+=12+l
    s=o+12; st,sl,sv=struct.unpack_from('<III',b,s); n=struct.unpack_from('<I',b,s+12)[0]; assert st==1 and sl==4+56*n
    ent=b''.join(struct.pack('<12fiI',*m[0,:3],*m[1,:3],*m[2,:3],*m[3,:3],p,f) for _,p,m,f in new)
    ext=b''
    for nm,_,_,_ in new:
        q=nm.encode(); ext+=struct.pack('<III',3,12+len(q),sv)+struct.pack('<III',0x253F2FE,len(q),sv)+q
    body_=struct.pack('<III',1,sl+len(ent),sv)+struct.pack('<I',n+len(new))+b[s+16:s+12+sl]+ent+b[s+12+sl:o+12+l]+ext
    r=b[:o]+struct.pack('<III',0xE,len(body_),ver)+body_+b[o+12+l:]
    return struct.pack('<III',0x10,cl+len(r)-len(b),cv)+r[12:]
def render(parts,part,cam,sz=(330,190)):
    W,H=sz; az,el=cam; a,e=np.radians(az),np.radians(el)
    f=-np.array([np.sin(a)*np.cos(e),np.cos(a)*np.cos(e),np.sin(e)]); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f)
    al=np.vstack([p[1] for p in parts]); c=(al.min(0)+al.max(0))/2; sc=min(W/6.4,H/3.4)
    z=np.full((H,W),1e9); im=np.full((H,W,3),235,np.uint8); L=np.array([.4,-.3,.85]); L/=np.linalg.norm(L)
    for ps,col in((parts,(120,140,165)),(part,(225,40,30))):
        for n,v,t in ps:
            q=v-c; X=W/2+q@r*sc; Y=H/2-q@u*sc; Z=q@f
            for i,j,k in t:
                x=X[[i,j,k]]; y=Y[[i,j,k]]; x0,x1=int(max(x.min(),0)),int(min(x.max()+1,W-1)); y0,y1=int(max(y.min(),0)),int(min(y.max()+1,H-1))
                d=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
                if x1<x0 or y1<y0 or abs(d)<1e-9: continue
                gy,gx=np.mgrid[y0:y1+1,x0:x1+1]; l=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/d; m=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/d; w=1-l-m
                ok=(l>=-.01)&(m>=-.01)&(w>=-.01); zz=l*Z[i]+m*Z[j]+w*Z[k]; s_=z[y0:y1+1,x0:x1+1]; ok&=zz<s_
                nn=np.cross(v[j]-v[i],v[k]-v[i]); nl=np.linalg.norm(nn); sh=.45+.55*abs(nn@L/nl) if nl>1e-12 else .5
                s_[ok]=zz[ok]; im[y0:y1+1,x0:x1+1][ok]=np.array(col)*sh
    return Image.fromarray(im)
tiles=[]; report=[]
ONLY=sys.argv[2:]
for c,ad in ((c,a) for c,a in ADD.items() if not ONLY or c in ONLY):
    b=g.get(c+'.dff'); fr,parts=body(b); allv=np.vstack([p[1] for p in parts]); rear,front=allv[:,1].min(),allv[:,1].max()
    solid=[p for p in parts if not p[0].startswith('windscreen')]
    if c in POINTS:
        nm=[f[0] for f in fr]; raw=frames(b); nit=nm.index('ug_nitro'); new=[]
        for pt,d in POINTS[c].items():
            if pt=='ug_spoiler': y=rear+d
            elif pt=='ug_bonnet': y=front-d
            else:
                ys=np.arange(-1.2,1.2,.02); hs=[height(parts,.01,q) for q in ys]; top=max(h[0] for h in hs if h and h[1]=='chassis'); y=np.mean([q for q,h in zip(ys,hs) if h and h[1]=='chassis' and h[0]>top-.02])+.1
            h=height(parts,.01,y); s1=height(parts,.01,y+.08); s0=height(parts,.01,y-.08); th=np.arctan2(s1[0]-s0[0],.16)
            if pt=='ug_spoiler': par='boot_dummy' if h[1]=='boot_ok' else 'chassis'
            elif pt=='ug_bonnet': assert h[1]=='bonnet_ok',(c,h); par='bonnet_dummy'
            else: assert h[1]=='chassis',(c,h); par='chassis'
            w=np.eye(4); w[1,1:3]=np.cos(th),np.sin(th); w[2,1:3]=-np.sin(th),np.cos(th); w[3,:3]=0,y,h[0]-.006
            pi=nm.index(par); new.append((pt,pi,w@np.linalg.inv(fr[pi][3]),3))
            report.append(f'{c:9}{pt:11} parent={par} y={y:.2f} z={h[0]:.2f} tilt={np.degrees(th):.1f}')
        nb=add_frames(b,new); open(f'{sys.argv[1]}/out/{c}.dff','wb').write(nb); fr2,p2=body(nb)
        assert [f[0] for f in fr2]==nm+[x[0] for x in new] and len(p2)==len(parts) and all((x[1]==y_[1]).all() for x,y_ in zip(parts,p2)); fr=fr2
    W={f[0]:f[3] for f in fr}; seen={}
    for p in ad:
        if p.startswith('nto'): continue
        k=[d for q,d in D.items() if p.startswith(q)][0]; assert k in W,(c,p)
        pv=[(n,xf(v,W[k]),t) for n,v,t in body(g.get(p+'.dff'))[1]]; a=np.vstack([q[1] for q in pv]); gap=''
        if k in('ug_spoiler','ug_bonnet','ug_roof'):
            low=[]
            for v in a:
                h=height(solid,v[0]*.98,v[1]); low.append(v[2]-h[0] if h else 9)
            low=np.array(low); off=(low>8).mean(); gap=f'nearest={low.min():+.3f} under={np.mean(low<-.05):.2f} overhang={off:.2f}'
        report.append(f'{c:9}{p:13}{gap}')
        cam=(215,22) if k in('ug_spoiler','exhaust_ok') else (30,28) if k!='ug_wing_left' else (-60,10)
        img=[q for q in parts if not(k=='exhaust_ok' and q[0]=='exhaust_ok')]
        im=render(img,pv,cam); ImageDraw.Draw(im).text((4,3),f'{c} {p}',fill=(0,0,0)); tiles.append((c,k,im))
print('\n'.join(report))
def sheet(sel,fn,cols=6):
    if not sel: return
    w,h=sel[0].size; S=Image.new('RGB',(cols*w,-(-len(sel)//cols)*h),'white')
    for i,t in enumerate(sel): S.paste(t,(i%cols*w,i//cols*h))
    S.save(fn); print(fn,S.size)
sheet([t for c,k,t in tiles if k=='ug_spoiler'][:36],sys.argv[1]+'/img/spoil1.png'); sheet([t for c,k,t in tiles if k=='ug_spoiler'][36:],sys.argv[1]+'/img/spoil2.png')
u={}
for c,k,t in tiles:
    if k in('ug_bonnet','ug_roof','exhaust_ok','ug_wing_left','ug_bonnet_left','ug_lights'): u[(c,k)]=t
o=[t for (c,k),t in sorted(u.items(),key=lambda x:x[0][1])]; sheet(o[:36],sys.argv[1]+'/img/o1.png'); sheet(o[36:],sys.argv[1]+'/img/o2.png')
