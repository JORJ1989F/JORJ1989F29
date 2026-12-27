# Produced by Jack Orville Rose Jr. Sound making tools.
import numpy as np, ctypes as C, scipy.signal as S
SR=32000
_l=C.CDLL('/home/claude/work/snd/dsp.so'); D=np.ctypeslib.ndpointer(dtype=np.float64,flags='C'); U=np.ctypeslib.ndpointer(dtype=np.uint8,flags='C')
_l.enc.argtypes=[D,C.c_int,U,D]; _l.enc.restype=C.c_int; _l.svf.argtypes=[D,D,C.c_double,C.c_int,C.c_int,C.c_double,D]
def enc(x):
    x=np.ascontiguousarray(x,dtype=np.float64); o=np.zeros(len(x),np.uint8); r=np.zeros(len(x)); i=_l.enc(x,len(x),o,r); return i,o,r
def svf(x,fc,q=.7,mode=0):
    x=np.ascontiguousarray(x,dtype=np.float64); fc=np.ascontiguousarray(np.broadcast_to(fc,x.shape),dtype=np.float64).copy(); y=np.zeros(len(x)); _l.svf(x,fc,q,len(x),mode,SR,y); return y
R=np.random.default_rng(1974)
def seed(n):
    global R; R=np.random.default_rng(n)
def T(d): return np.arange(int(d*SR))/SR
def nz(d): return R.standard_normal(int(d*SR))*.35
def hz(m): return 440*2**((m-69)/12)
def lp(x,f,o=2): return S.sosfilt(S.butter(o,min(f,SR*.48),'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return S.sosfilt(S.butter(o,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b,o=2): return S.sosfilt(S.butter(o,[a,min(b,SR*.48)],'band',fs=SR,output='sos'),x)
def pk(x,f,g,q=1.5):
    A=10**(g/40); w=2*np.pi*f/SR; al=np.sin(w)/(2*q); c=np.cos(w)
    return S.lfilter([(1+al*A),-2*c,(1-al*A)],[(1+al/A),-2*c,(1-al/A)],x)
def env(n,a=.002,t60=.3):
    t=np.arange(n)/SR; return np.minimum(1,t/a if a>0 else 1)*10**(-3*np.maximum(0,t-a)/t60)
def fade(x,a=.0005,r=.01):
    x=x.copy(); n=int(a*SR); m=int(r*SR)
    if n: x[:n]*=np.linspace(0,1,n)
    if m: x[-m:]*=np.linspace(1,0,m)**1.5
    return x
def pad(x,n): return x[:n] if len(x)>=n else np.concatenate([x,np.zeros(n-len(x))])
def mix(*a):
    """mix (signal, start seconds, gain)"""
    a=[(q if isinstance(q,tuple) else (q,)) for q in a]; a=[(q[0],int((q[1] if len(q)>1 else 0)*SR),q[2] if len(q)>2 else 1) for q in a]
    n=max(len(x)+s for x,s,g in a); y=np.zeros(n)
    for x,s,g in a: y[s:s+len(x)]+=x*g
    return y
def norm(x,p=.89): m=np.max(np.abs(x)); return x*(p/m) if m>0 else x
def modal(fs,am,t60,d,a=.0007,ph=None):
    t=T(d); y=np.zeros(len(t))
    for i,f in enumerate(fs):
        if f<SR*.47: y+=am[i]*np.sin(2*np.pi*f*t+(R.uniform(0,6.28) if ph is None else ph))*10**(-3*t/t60[i])
    return y*np.minimum(1,t/a)
def chirp(f,d,ph=0): # f array or (a,b) exp glide
    n=int(d*SR)
    if isinstance(f,tuple): f=f[0]*(f[1]/f[0])**(np.arange(n)/n)
    return np.sin(ph+2*np.pi*np.cumsum(f)/SR)
def saw(f,n,br=1.,mx=14000):
    """band limited rich wave from moving pitch f(array)"""
    ph=2*np.pi*np.cumsum(f)/SR; y=np.zeros(n); fm=np.max(f)
    k=1
    while k*fm<mx: y+=np.sin(k*ph)/k**br; k+=1
    return y
def ns(d,f,q=1.,mode=1): # noise with moving filter, f tuple glide or array
    n=int(d*SR)
    if isinstance(f,tuple):
        f=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(f)),np.log(np.array(f,float))); f=np.exp(f)
    return svf(nz(d)[:n],f,q,mode)
def vowel(y,F,B=(70,90,130,200)):
    o=np.zeros(len(y))
    for i,f in enumerate(F): 
        r=np.exp(-np.pi*B[i]/SR); w=2*np.pi*f/SR; o+=S.lfilter([(1-r)],[1,-2*r*np.cos(w),r*r],y)*(1,.7,.4,.2)[i]
    return o
def pern(L,lo,hi,tilt=0.): # noise that repeats exactly every L samples
    f=np.fft.rfftfreq(L,1/SR); a=np.where((f>lo)&(f<hi),1.,0.)*np.where(f>0,(np.maximum(f,1)/1000)**tilt,0)
    y=np.fft.irfft(a*np.exp(1j*R.uniform(0,6.283,len(f)))*np.sqrt(L),L); return y/(np.std(y)+1e-9)
def kw(x): # loudness weighting
    f0,G,Q=1681.974,3.99984,.70717; K=np.tan(np.pi*f0/SR); Vh=10**(G/20); Vb=Vh**.4996667; a0=1+K/Q+K*K
    x=S.lfilter([(Vh+Vb*K/Q+K*K)/a0,2*(K*K-Vh)/a0,(Vh-Vb*K/Q+K*K)/a0],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],x)
    f0,Q=38.135,.50033; K=np.tan(np.pi*f0/SR); a0=1+K/Q+K*K
    return S.lfilter([1,-2,1],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],x)
def loud(x,w=.3):
    y=kw(np.concatenate([x,np.zeros(200)])); n=int(w*SR); 
    if len(y)<=n: e=np.sum(y*y)/n
    else: c=np.concatenate([[0],np.cumsum(y*y)]); e=np.max(c[n:]-c[:-n])/n
    return -.691+10*np.log10(e+1e-12)
