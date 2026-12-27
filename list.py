import sys; sys.path.insert(0,sys.argv[1]); from geo import *; from spec import *; import os
g=Img(R+'models/gta3.img'); src=R+'data/carmods.dat'; old=carmods(); add=dict(ADD); L=open(src,encoding='latin1',newline='').read(); nl='\r\n' if '\r\n' in L else '\n'
out=[]; sec=None
for l in L.replace('\r\n','\n').split('\n'):
    s=l.strip()
    if s in('mods','link','wheel'): sec=s
    k=s.split(',')[0].strip().lower()
    if sec=='mods' and k in add: out.append(', '.join([k]+old[k]+[p for p in add.pop(k) if p not in old[k]])); continue
    if s=='end' and sec=='mods':
        for k,a in add.items(): out.append(', '.join([k]+a)); 
        add={}; sec=None
    out.append(l)
open(sys.argv[1]+'/out/carmods.dat','w',encoding='latin1',newline='').write(nl.join(out))
new=carmods(sys.argv[1]+'/out/carmods.dat')
D={'bntl':'ug_bonnet_left','bnt_':'ug_bonnet','spl_':'ug_spoiler','wg_l':'ug_wing_left','lgt_':'ug_lights','rf_':'ug_roof','nto_':'ug_nitro','exh_':'exhaust_ok'}
shop=set(re.findall(r'item\s+(\S+)',open(R+'data/shopping.dat',encoding='latin1').read().split('section carmod1')[1].split('section carmod2')[0]))
bad=[]; np_=0
for c,ps in new.items():
    f=f'{sys.argv[1]}/out/{c}.dff'; b=open(f,'rb').read() if os.path.exists(f) else g.get(c+'.dff'); n=[x[0] for x in frames(b)]
    if len(ps)>16: bad.append((c,len(ps)))
    for p in ps:
        if p not in old.get(c,[]):
            np_+=1
            if p not in shop: bad.append((c,p,'not sold'))
            if ps.count(p)>1: bad.append((c,p,'twice'))
        for k,d in D.items():
            if p.startswith(k) and d not in n: bad.append((c,p,d))
    if not set(old.get(c,[]))<=set(ps): bad.append((c,'lost a part'))
print('problems:',bad); print('cars with new parts:',sum(new[c]!=old.get(c) for c in new),'new pairings:',np_,'largest list:',max(map(len,new.values())),'unchanged cars identical:',all(new[c]==old[c] for c in old if c not in ADD))
# the bytes of an added point have the same layout as Rockstar's
def ext(b,name):
    i=b.index(name.encode()); return b[i-24:i+len(name)]
a=ext(g.get('euros.dff'),'ug_roof' if b'ug_roof' in g.get('euros.dff') else 'ug_spoiler'); m=ext(open(sys.argv[1]+'/out/sabre.dff','rb').read(),'ug_spoiler'); print(a.hex(' ')); print(m.hex(' '))
