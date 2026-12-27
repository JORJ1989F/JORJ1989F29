# Produced by Jack Orville Rose Jr. Packs all sounds into two small files the game can open on any phone.
from lib import *
import pickle, json, sys
from multiprocessing import Pool
OUTD='/home/claude/jorj1989f29/games/stuffing-showdown-beta/data/snd/'
import re
RAW=re.compile(r'whoopee|snore|bawk|a_parrot|warn|a_gull|siren|squeak|squawk')
def rs(x,up,n): return S.resample(np.concatenate([x,np.zeros(4096)]),int(round((len(x)+4096)*up)))[:n]
def hfr(x): X=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/SR); return 10*np.log10(np.sum(X[f>9800])/np.sum(X)+1e-12)
def job(a):
    kind,name,m,x,sr,ls,ll,lk=a
    if sr==SR and hfr(x)<(-38 if kind=='i' else -30): sr=22050
    if sr!=SR:
        if ll:
            nl=int(round(ll*sr/SR)); up=nl/ll; z=np.concatenate([x[:ls]]+[x[ls:]]*4); z=S.resample(np.concatenate([z,z[::-1][:0]]),int(round(len(z)*up))); ls2=int(round(ls*up)); x=z[:ls2+nl]; ls,ll=ls2,nl
        else: x=rs(x,sr/SR,int(len(x)*sr/SR))
    x=np.clip(x,-.98,.98)*32767
    if ll: 
        q=np.concatenate([x[:ls],x[ls:],x[ls:ls+64]]) # settle
    si,o,r=enc(x); err=10*np.log10(np.sum(x*x)/np.sum((x-r)**2)); 
    if RAW.match(name): # sharp voices keep 8 bits
        u=x/32768; o8=np.round((np.sign(u)*np.log1p(255*np.abs(u))/np.log(256)+1)*127.5).astype(np.uint8); return kind,name,m,len(x),sr,-1,ls,ll,lk,o8.tobytes(),40
    if len(o)%2: o=np.append(o,0)
    b=(o[0::2]|(o[1::2]<<4)).astype(np.uint8).tobytes(); return kind,name,m,len(x),sr,si,ls,ll,lk,b,err
if __name__=='__main__':
    OUT,K=pickle.load(open('inst.pkl','rb')); F,LO=pickle.load(open('sfx.pkl','rb')); J=[]
    drop=set(sys.argv[1:])
    for n,l in OUT.items(): 
        if n in drop: continue
        for s in l: J.append(('i',n,s['m'],s['x'],s['sr'],s['ls'],s['ll'],s['lk']))
    for n,(x,sr) in K.items(): J.append(('k',n,0,x,sr,0,0,loud(x,.06)))
    for n,(x,sr) in F.items(): J.append(('f',n,0,x,sr,0,len(x) if n in LO else 0,loud(x,.1)))
    with Pool(4) as p: Rz=p.map(job,J,chunksize=4)
    man={'v':1,'by':'Produced by Jack Orville Rose Jr','i':{},'k':{},'f':{}}; bins={'ins':bytearray(),'fx':bytearray()}; worst=[]
    for kind,n,m,N,sr,si,ls,ll,lk,b,err in Rz:
        w='fx' if kind=='f' else 'ins'; e=[len(bins[w]),N,sr,si,round(float(m),3),ls,ll,round(float(lk),1)]; bins[w]+=b; (man[kind].setdefault(n,[]).append(e) if kind=='i' else man[kind].__setitem__(n,e)); worst.append((round(float(err),1),n))
    for w,b in bins.items(): open(OUTD+w+'.bin','wb').write(b)
    json.dump(man,open(OUTD+'snd.json','w'),separators=(',',':'))
    import os; print({f:os.path.getsize(OUTD+f) for f in os.listdir(OUTD)},sum(os.path.getsize(OUTD+f) for f in os.listdir(OUTD))/1e6,'MB'); worst.sort(); print({k:min(e for e,n in worst if n==k) for k in dict.fromkeys(n for e,n in worst)}); print('22k:',sum(r[4]==22050 for r in Rz),len(Rz))
