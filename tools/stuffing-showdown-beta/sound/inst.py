# Produced by Jack Orville Rose Jr. Every instrument is made here from maths, no recordings.
from lib import *
import pickle,sys
OUT={}   # name -> list of dict(m=midi, x=signal, ls, ll, sr)
def add(name,m,x,sr=SR,ls=0,ll=0): OUT.setdefault(name,[]).append(dict(m=m,x=x,sr=sr,ls=ls,ll=ll))
def pluck(m,d,beta=.18,tilt=1.1,t60=2.5,damp=.25,B=1e-4,det=(0,),nzg=.12,nzf=(200,3000),mx=12000,ex=0,glide=0):
    """a string: partials by where it is plucked, high ones die sooner"""
    f=hz(m); t=T(d); y=np.zeros(len(t)); n=1
    while n*f*(1+B*n*n)**.5<mx and n<90:
        fn=n*f*(1+B*n*n)**.5; a=abs(np.sin(np.pi*n*beta))/n**tilt+.02/n**tilt
        tt=t60/(1+damp*(n-1)+ (fn/6000)**2)
        for k,c in enumerate(det):
            g=glide*np.exp(-t/.03)/12 if glide else 0
            y+=a/len(det)*np.sin(2*np.pi*fn*2**(c/1200)*(t+ (np.cumsum(g)/SR*.693 if glide else 0))+R.uniform(0,2.6))*10**(-3*t/(tt*(1-.15*k)))
        n+=1
    y*=np.minimum(1,t/.0008)
    if ex: y=np.tanh(y*ex)/ex**.6
    b=bp(nz(.05),*nzf)*env(int(.05*SR),.0005,.03); y[:len(b)]+=b*nzg*np.max(np.abs(y))*3
    return y
def body(x,modes): 
    for f,g,q in modes: x=pk(x,f,g,q)
    return x
def put(name,ms,fn,d,sr=SR,r=.12):
    for m in ms: seed(1000+m+len(name)*97); x=fn(m); x=x-np.mean(x)*0; add(name,m,fade(norm(x[:int(d*SR)]),0,min(r,d*.4)),sr)
# ---- plucked and struck -------------------------------------------------
UB=[(95,5,2),(190,3,2),(700,-4,1),(1500,-6,1)]
put('ubass',[28,34,40,46,52],lambda m:body(pluck(m,1.5,.22,1.25,2.2,.35,5e-5,nzg=.10,nzf=(80,900),mx=4000,glide=.25),UB),1.5,22050,.3)
put('ebass',[28,34,40,46],lambda m:body(pluck(m,1.4,.13,.95,3.,.22,3e-5,nzg=.08,nzf=(300,2500),mx=5000,ex=1.2),[(120,3,1),(800,3,1.5)]),1.4,22050,.3)
def sbass(m):
    d=1.0; f=np.full(int(d*SR),hz(m)); n=len(f); y=saw(f,n,1.)+.6*saw(f*1.004,n,1.)+.7*np.sin(np.pi*np.cumsum(f)*2/SR)
    return np.tanh(svf(y,220+2600*np.exp(-np.arange(n)/SR/.13),1.6,0)*.9)*env(n,.003,2.2)
put('sbass',[28,34,40,46],sbass,1.0,22050,.25)
def pizz(m):
    y=sum(np.roll(pluck(m+R.normal(0,.05),.75,.25,1.25,.75-.004*(m-43),.5,1e-4,nzg=.10,nzf=(250,1800),mx=7000),int(R.uniform(0,.007)*SR)) for _ in range(3)); return body(y,[(280,4,2),(470,3,2),(1100,2,1),(3000,-4,.8)])
put('pizz',[43,49,55,61,67,73,79,85],pizz,.6,SR,.15)
NY=[(105,3,2),(215,4,2.5),(420,2,2),(2500,-3,.8)]
put('nylon',[40,46,52,58,64,70,76],lambda m:body(pluck(m,1.4,.2,1.15,2.8,.3,4e-5,(0,),.08,(300,3500),8000),NY),1.3,SR,.35)
put('twang',[40,46,52,58,64,70,76],lambda m:body(pluck(m,1.3,.09,.85,2.6,.16,6e-5,(0,3),.05,(900,5000),9000,1.3),[(400,-2,1),(2300,5,1.2),(3800,3,1.5)]),1.2,SR,.3)
put('mando',[55,61,67,73,79,85],lambda m:body(pluck(m,.9,.12,.8,1.3,.16,9e-5,(-4,5),.10,(1200,6000),11000),[(500,4,2),(1400,3,2)]),.8,SR,.25)
put('koto',[50,56,62,68,74,80],lambda m:body(pluck(m,1.3,.06,.95,1.8,.13,3e-5,(0,),.16,(1500,7000),10000,glide=.35),[(350,4,2),(900,3,2),(2600,3,1.5)]),1.1,SR,.3)
def sitar(m):
    y=pluck(m,1.4,.07,.7,2.4,.05,1e-5,(0,2),.05,(1500,6000),8500); y=.6*y/np.max(np.abs(y)); z=np.tanh(2.6*y+.35)-np.tanh(.35); z=hp(z,90)
    s=sum(.045*pluck(m+k,1.4,.1,1.,2.6,.2,1e-5,nzg=0,mx=6000) for k in (7,12,19)); return body(z,[(600,3,2),(1900,4,1.5)])+s*np.minimum(1,T(1.4)/.12)
put('sitar',[48,54,60,66,72],sitar,1.25,SR,.35)
put('banjo',[50,56,62,68,74],lambda m:body(pluck(m,.6,.08,.75,.8,.13,5e-5,(0,),.2,(800,5000),9500),[(330,5,2.5),(750,5,2),(2700,2,1)]),.55,SR,.15)
put('harp',[41,48,55,62,69,76,83],lambda m:body(pluck(m,1.6,.33,1.45,3.2,.3,3e-5,(0,),.05,(400,3000),8000),[(200,2,1.5),(900,-2,1)]),1.4,SR,.4)
def piano(m):
    f=hz(m); y=pluck(m,1.6,.125,1.0+max(0,(60-m))*-.006+.012*max(0,m-60),4.5-.045*(m-36),.22,2.2e-4*2**((m-60)/14),(-1.2,.3,1.4),.0,mx=9000)
    th=modal([98,176,265,410],[1,.7,.4,.2],[.12,.1,.07,.05],.15); k=bp(nz(.03),900,5000)*env(int(.03*SR),.0005,.012); return mix((y/np.max(np.abs(y)),0,1),(th,0,.09),(k,0,.10))
put('piano',[36,43,50,57,64,71,78,85],piano,1.5,SR,.45)
def ep(m):
    t=T(1.6); f=hz(m); i=1.5*np.exp(-t/.35)*2**((60-m)/40); y=np.sin(2*np.pi*f*t+i*np.sin(2*np.pi*f*t)); y+=.35*np.sin(2*np.pi*f*t+.9*np.exp(-t/.06)*np.sin(2*np.pi*f*14.02*t)*min(1,900/f))
    return y*env(len(t),.002,3.2-.02*(m-40))
put('epiano',[43,50,57,64,71,78],ep,1.4,SR,.4)
def bar(rat,am,t6,d,hard,nf,ng):
    def f(m):
        h=hz(m); s=2**((60-m)/28); y=modal([h*r for r in rat],am,[q*s for q in t6],d); k=bp(nz(.03),*nf)*env(int(.03*SR),.0004,.012); return mix((y,0,1),(k,0,ng))
    return f
put('marimba',[45,51,57,63,69,75,81],bar([1,3.93,9.2],[1,.28,.07],[.75,.22,.07],.7,.3,(200,2500),.35),.65,SR,.15)
def vibes(m): return bar([1,3.98,10.1],[1,.22,.05],[4,1.2,.3],1.6,0,(500,4000),.12)(m)*(1+.22*np.sin(2*np.pi*5.2*T(1.6)))
put('vibes',[53,60,67,74,81],vibes,1.5,SR,.4)
put('celesta',[60,66,72,78,84,90],bar([1,2.0,3.0,4.07,6.9],[1,.30,.12,.12,.04],[2.2,1.2,.7,.4,.2],1.3,0,(1500,7000),.13),1.2,SR,.35)
def mbox(m): return bar([1,2.003,5.6,6.3,12.2],[1,.12,.16,.10,.04],[2.6,1.6,.7,.5,.12],1.4,0,(2500,9000),.22)(m)
put('musicbox',[66,73,80,87],mbox,1.3,SR,.35)
put('glock',[72,79,86],bar([1,2.76,5.40,8.93],[1,.25,.18,.06],[2.4,1.1,.5,.2],1.2,0,(3000,11000),.15),1.1,SR,.35)
def pan(m):
    t=T(1.1); f=hz(m)*2**(.18*np.exp(-t/.02)/12); p=2*np.pi*np.cumsum(f)/SR; y=0
    for n,a,q,b in ((1,1,1.5,.0),(2.003,.75,1.1,.045),(3.01,.28,.7,.07),(4.02,.22,.5,.03),(5.1,.08,.25,.01),(6.2,.06,.2,.01)): y=y+a*np.sin(p*n+b*40*np.sin(2*np.pi*3.7*t))*10**(-3*t/q)*np.minimum(1,t/(.0015+.004*(n>1.5)))
    return mix((y,0,1),(bp(nz(.03),700,4000)*env(960,.0004,.015),0,.35))
put('steelpan',[55,61,67,73,79,85],pan,1.0,SR,.3)
put('kalimba',[57,64,71,78],bar([1,5.8,9.6],[1,.13,.06],[1.3,.25,.1],1.1,0,(600,4500),.3),1.0,SR,.3)
def timp(m): 
    h=hz(m); y=modal([h*r for r in (1,1.504,1.99,2.44,2.9,.62)],[1,.55,.3,.16,.1,.35],[1.6,1.2,.8,.5,.4,.25],1.3); return mix((y,0,1),(lp(nz(.12),700)*env(3840,.001,.09),0,.9))
put('timpani',[38,44,50],timp,1.2,22050,.35)
def tub(m): return bar([1,2.0,2.99,4.2,5.43,6.8],[.6,1,.7,.4,.25,.12],[3,3,2.2,1.4,.8,.4],1.8,0,(800,5000),.1)(m)
put('bells',[55,62,69,76],tub,1.6,SR,.5)
# ---- held notes with seamless loops --------------------------------------
def held(name,ms,am,L=.8,at=.10,vib=5.2,cents=8,trem=.03,det=(0,),br=0.,brf=(500,6000,-.3),tau=.02,sr=SR,mx=11000,post=None,vdel=0,chiff=0,gl=0):
    """am(n,f,m)->strength of partial n. Every wave fits the loop a whole number of times so there is no seam."""
    N=int(L*SR); A=int(at*SR); 
    for m in ms:
        seed(500+m+len(name)*31); f0=hz(m); t=np.arange(A+N)/SR; y=np.zeros(A+N); fv=max(1,round(vib*L))/L; fr=[]
        for j,c in enumerate(det):
            f=round(f0*2**(c/1200)*L)/L; fr.append(f); pv=R.uniform(0,6.28); b=f*cents/1731/fv; n=1; ph0=R.uniform(0,6.28)*(j>0)
            while n*f<mx and n<=70:
                a=am(n,n*f,m)
                if abs(a)>1e-4:
                    e=np.clip(t/max(.001,min(at*.96,.004+tau*(1+.35*(n-1)**.7))),0,1); e=e*e*(3-2*e)
                    y+=a*e*np.sin(n*(2*np.pi*f*t+b*np.sin(2*np.pi*fv*t+pv)+ph0)+n*n*.37*(1 if len(det)>1 else 1.9))*(1+trem*np.sin(2*np.pi*fv*t+pv+.6))
                n+=1
        s=np.std(y[A:])
        if br: w=pern(N,*brf); w=np.tile(w,3)[:A+N][::1]; w=np.roll(np.tile(pern(N,*brf),2),A)[:A+N]*np.clip(t/.02,0,1); y+=w*s*br
        if chiff: y[:A]+=bp(nz(at),f0*1.5,min(9000,f0*8))[:A]*np.hanning(A)*s*chiff*3
        if post: # filters need the loop to be settled: run it on a long tiled copy
            z=np.concatenate([y,np.tile(y[A:],2)]); z=post(z); h=z[A+2*N:A+3*N]; w=np.clip((t[:A]/at),0,1); y=np.concatenate([z[:A],h]); k=min(A,int(.03*SR)); f_=np.linspace(0,1,k); y[A-k:A]=y[A-k:A]*(1-f_)+np.tile(h,2)[N-k%N:N-k%N+k][:k]*f_ if k<=N else y[A-k:A]
        mr=69+12*np.log2(np.mean(fr)/440); g=.89/np.max(np.abs(y)); add(name,mr,y*g,sr,A,N)
E_=lambda f,c,w:np.exp(-((f-c)/w)**2)
held('clarinet',[50,56,62,68,74,80,86],lambda n,f,m:(1 if n%2 else (.06+.05*min(n,8)/2*(m>66)))/n**(1.05+.012*max(0,m-60))*(1+.7*E_(f,1500,500)),.75,.09,4.9,5,.02,br=.018,mx=9000,tau=.03)
held('bassoon',[34,40,46,52,58,64],lambda n,f,m:(.35+1.5*E_(f,480,190)+.6*E_(f,1150,280)+.15*E_(f,2100,500))/(1+(f/2600)**3)*(.6 if n==1 else 1),.8,.08,4.8,6,.03,br=.03,mx=6000,sr=22050)
held('tenor',[46,52,58,64,70],lambda n,f,m:(.5+1.1*E_(f,650,300)+.6*E_(f,1500,400)+.35*E_(f,2800,700))/n**.45/(1+(f/4500)**3),.75,.08,5.4,11,.05,br=.07,mx=9000,tau=.012)
held('flute',[60,66,72,78,84,90],lambda n,f,m:[0,1,.42,.22,.07,.03,.015][n]*(1-.004*(m-60)*n) if n<7 else 0,.75,.10,5.2,9,.08,br=.10,brf=(700,7000,-.5),chiff=.10,tau=.04)
held('whistle',[72,79,86],lambda n,f,m:[0,1,.12,.04][n] if n<4 else 0,.75,.08,5.4,14,.05,br=.14,brf=(1000,8000,-.2),tau=.03)
held('mute',[54,60,66,72,78],lambda n,f,m:(.12+1.4*E_(f,1700,650)+.8*E_(f,3100,900)+.25*E_(f,500,250))/(1+(f/6000)**4),.75,.07,5.4,9,.04,br=.02,mx=11000,tau=.012)
held('brass',[41,47,53,59,65,71],lambda n,f,m:(1/(1+(f/1100)**2.2)+.25*E_(f,1300,500)),.9,.10,4.9,5,.03,(-5,4),br=.012,mx=7500,tau=.045)
held('tuba',[28,34,40,46],lambda n,f,m:1/(1+(f/330)**2.1),.8,.08,4.5,3,.02,br=.02,brf=(100,1200,-.5),mx=3500,tau=.03,sr=22050)
held('accordion',[48,54,60,66,72,78,84],lambda n,f,m:(1/n**.75)*(1+.6*E_(f,1700,900))/(1+(f/5200)**3),.96,.07,1.05,0,.0,(-9,2,11),br=.012,mx=10000,tau=.02)
held('organ',[36,43,50,57,64,71,78],lambda n,f,m:{1:1,2:.75,3:.28,4:.5,5:.08,6:.18,8:.3,12:.08,16:.10}.get(n,0)*(1/(1+(f/6500)**2)),.96,.06,1.05,0,.0,(-3,3),br=.03,brf=(300,5000,-.6),tau=.02,chiff=.03)
held('theremin',[55,62,69,76,83],lambda n,f,m:[0,1,.28,.12,.05,.02][n] if n<6 else 0,.76,.12,5.3,28,.10,br=.004,tau=.06)
held('strings',[36,43,50,57,64,71,78,85],lambda n,f,m:(1/n**.95)*(1+.8*E_(f,500,250)+.6*E_(f,2600,900))/(1+(f/6500)**3),1.2,.22,5.0,9,.03,(-9,-3,4,10),br=.03,brf=(800,9000,.1),mx=9000,tau=.10)
held('fiddle',[55,61,67,73,79,85],lambda n,f,m:(1/n**.8)*(1+1.*E_(f,480,150)+.8*E_(f,1100,300)+1.2*E_(f,2700,800))/(1+(f/7000)**3)*(1+.35*np.sin(n*2.1)),.75,.08,5.6,15,.06,br=.045,brf=(1500,10000,.2),mx=11000,tau=.015)
held('choir',[48,54,60,66,72,78],lambda n,f,m:(1.2*E_(f,430,190)+.75*E_(f,900,260)+.16*E_(f,2700,500)+.12/n)*1.0,1.2,.22,5.1,16,.03,(-11,-4,5,12),br=.05,brf=(400,5000,-.8),mx=6000,tau=.10)
held('pad',[48,55,62,69,76],lambda n,f,m:(1/n**1.1)/(1+(f/1500)**2),1.6,.30,.7,6,.10,(-8,0,9),mx=5000,tau=.18)
held('glass',[60,67,74,81],lambda n,f,m:{1:1,2:.10,3:.05}.get(n,0),1.0,.25,4.0,3,.18,(-2,3),br=.015,brf=(2000,9000,0),tau=.2)
held('squeeze',[60,66,72,78],lambda n,f,m:(1/n**.6)*(.5+1.2*E_(f,2000,900))/(1+(f/6000)**3),.75,.06,5.5,7,.10,(0,),br=.03,mx=10000,tau=.012) # harmonica
# ---- kits (each a single hit). m is just a number to pick them -------------
K={}
def hit(n,x,sr=SR,r=None): K[n]=(fade(norm(x),0,r if r else min(.05,len(x)/SR*.4)),sr)
seed(7)
def kick(f0,f1,tau,d,click,cf): 
    t=T(d); f=f1+(f0-f1)*np.exp(-t/tau); return mix((chirp(f,d)*env(len(t),.001,d*.9),0,1),(bp(nz(.02),*cf)*env(640,.0003,.012),0,click))
hit('kick',lp(kick(120,52,.03,.34,.9,(200,2500)),3500),22050); hit('kickr',kick(170,50,.022,.30,1.6,(1200,6000))); hit('kicke',np.tanh(1.8*kick(230,46,.03,.42,.5,(2000,8000))))
def snare(d,tone,nf,ng): 
    n=int(d*SR); return mix((modal([185,287,342,412],[1,.7,.4,.3],[.13,.1,.08,.06],d),0,tone),(bp(nz(d),*nf)*env(n,.0008,d*.8),0,ng))
hit('snare',snare(.26,.8,(900,11000),2.2)); hit('snare2',snare(.22,.6,(1300,12000),2.4)); hit('rim',mix((modal([480,1150,1720,2600],[.6,1,.6,.3],[.06,.05,.04,.03],.09),0,1),(hp(nz(.02),2000)*env(640,.0003,.008),0,.8)))
hit('esnare',mix((snare(.24,.9,(1500,12000),2.6),0,1),(hp(nz(.12),4000)*env(3840,.02,.1),.01,1)))
for i in (1,2): hit('brush%d'%i,ns(.24,(2500,5200,3200),.8,1)*np.hanning(int(.24*SR))**.7*(1+.25*R.standard_normal(int(.24*SR))))
for i in (1,2): hit('tap%d'%i,mix((bp(nz(.16),1300,8500)*env(5120,.002,.12),0,1),(modal([190,300],[1,.5],[.08,.06],.12),0,.35)))
def metal(d,t60,lo,fs=(263,400,421,474,587,845,1230,1790)): 
    t=T(d); y=sum(np.sign(np.sin(2*np.pi*f*R.uniform(.99,1.01)*k*t+R.uniform(0,6))) for f in fs for k in (2.6,)); y=hp(y*.12+nz(d)*1.3,lo,4); return y*env(len(t),.0006,t60)
for i in (1,2): hit('hat%d'%i,metal(.07,.055,6500))
hit('hato',metal(.34,.36,6000)); hit('ride',mix((modal([3120,4170,5230,6380,7410,8200,9350,1020],[.5,.5,.45,.4,.35,.3,.2,.3],[.9,.8,.8,.7,.6,.6,.5,.35],.9),0,.35),(metal(.9,.8,5000),0,.5),(hp(nz(.01),5000),0,.5)),SR,.25)
hit('crash',mix((metal(1.3,1.5,3200,(311,447,523,689,811,1033,1511,2011)),0,1),(modal(list(R.uniform(900,9000,28)),[.12]*28,list(R.uniform(.5,1.4,28)),1.3),0,.6)),SR,.5)
hit('splash',mix((metal(.6,.6,4200),0,1),(modal(list(R.uniform(1500,9000,18)),[.12]*18,list(R.uniform(.2,.6,18)),.6),0,.6)),SR,.2)
for n,f in (('tomh',165),('tomm',118),('toml',82)): hit(n,mix((chirp(f+f*.5*np.exp(-T(.42)/.03),.42)*env(int(.42*SR),.001,.4),0,1),(modal([f*1.6,f*2.2],[.4,.2],[.2,.12],.3),0,1),(bp(nz(.04),300,3500)*env(1280,.0005,.03),0,.8)),22050)
def jing(d,k,a): return sum(np.roll(modal(list(R.uniform(4200,11500,7)),[.3]*7,list(R.uniform(.05,.14,7)),d),int(R.uniform(0,a)*SR)) for _ in range(k))
hit('tamb',mix((jing(.2,6,.02),0,1),(bp(nz(.05),800,5000)*env(1600,.001,.03),0,.5))); hit('jingle',jing(.4,10,.12)*env(int(.4*SR),.02,.5))
for i in (1,2): hit('whisk%d'%i,mix((bp(nz(.11),3500,12000)*np.hanning(int(.11*SR)),0,1),(jing(.1,4,.05),0,.4)))
hit('shaker',bp(nz(.09),4500,13000)*np.hanning(int(.09*SR))**1.3); hit('clap',sum(np.roll(pad(bp(nz(.16),900,6000)*env(5120,.0008,.10 if k==3 else .012),5600),int(k*.010*SR)) for k in range(4)))
hit('snap',mix((modal([1500,2350,3100],[.6,1,.4],[.03,.03,.02],.08),0,1),(bp(nz(.08),1500,7000)*env(2560,.0005,.03),0,1.2)))
def pot(f,d,t60,am=1): rr=(1,1.52,2.31,2.77,3.61,4.43,5.6,7.1); return mix((modal([f*r*R.uniform(.985,1.015) for r in rr],[1,.8,.75,.5,.5,.35,.25,.15],[t60/(1+.35*i) for i in range(8)],d),0,1),(hp(nz(.015),1500)*env(480,.0003,.008),0,.7*am))
hit('potl',pot(235,.55,.7)); hit('potm',pot(372,.45,.55)); hit('poth',pot(610,.4,.45)); hit('lid',mix((pot(890,.7,.9),0,1),(pot(1210,.6,.6),0,.5))); hit('anvil',pot(1380,.6,.8,2)); hit('tin',pot(720,.12,.10,2))
for i,f in ((1,2300),(2,2750)): hit('spoon%d'%i,mix((modal([f,f*1.63,f*2.41,f*3.2],[1,.6,.4,.2],[.06,.05,.04,.03],.1),0,1),(modal([f*1.04,f*1.7],[1,.5],[.05,.04],.08),.018,.7)))
hit('glass1',modal([2093,4720,7900],[1,.35,.12],[.7,.35,.15],.5)); hit('glass2',modal([2637,5900,9400],[1,.35,.12],[.6,.3,.12],.45))
hit('woodh',modal([1180,2330,3600],[1,.4,.2],[.07,.05,.03],.12)); hit('woodl',modal([740,1480,2300],[1,.45,.2],[.09,.06,.03],.14)); hit('clave',modal([2480,5000],[1,.15],[.11,.05],.14))
hit('board',mix((modal([210,340,520,810],[1,.8,.5,.3],[.12,.09,.07,.04],.18),0,1),(bp(nz(.03),500,4000)*env(960,.0004,.015),0,.9)))
hit('bongoh',mix((chirp(395+60*np.exp(-T(.2)/.01),.2)*env(6400,.0008,.16),0,1),(modal([790,1090],[.3,.2],[.06,.05],.1),0,1),(bp(nz(.02),800,6000)*env(640,.0003,.01),0,.6)))
hit('bongol',mix((chirp(262+50*np.exp(-T(.26)/.012),.26)*env(int(.26*SR),.0008,.22),0,1),(modal([530,770],[.3,.2],[.08,.05],.1),0,1),(bp(nz(.02),500,4500)*env(640,.0003,.01),0,.6)))
hit('congas',mix((modal([330,620,1150,1900],[.6,.6,.7,.5],[.08,.06,.05,.04],.14),0,1),(bp(nz(.05),900,7000)*env(1600,.0005,.03),0,1.3)))
hit('dum',mix((chirp(78+30*np.exp(-T(.5)/.03),.5)*env(16000,.0015,.5),0,1),(modal([155,232],[.35,.2],[.25,.15],.3),0,1),(lp(nz(.05),1500)*env(1600,.001,.03),0,.8)),22050)
hit('tek',mix((modal([690,1240,2100,3300],[.6,.8,.6,.4],[.07,.05,.04,.03],.12),0,1),(hp(nz(.04),1800)*env(1280,.0004,.02),0,.9)))
hit('tri',modal([4180,5360,7420,9100,10800],[1,.8,.6,.4,.3],[1.1,.9,.6,.4,.3],.8),SR,.3); hit('zils',modal([3050,3110,6320,8650],[1,.9,.4,.3],[.7,.65,.3,.2],.5),SR,.2)
hit('gong',modal([88,131,178,203,262,331,418,560,730],[1,.8,.9,.7,.6,.5,.35,.25,.15],[2.4,2.2,1.8,1.6,1.3,1,.8,.6,.4],1.5,.012),22050,.6)
hit('gear',mix((modal([1650,2900,4300],[1,.7,.4],[.02,.02,.015],.04),0,1),(modal([980,2100],[1,.5],[.03,.02],.05),.035,.7)))
hit('steam',bp(nz(.45),2500,11000)*env(int(.45*SR),.02,.45)); hit('bell2',modal([540*1.0,809,1210],[1,.8,.2],[.22,.2,.1],.25)) # cowbell
hit('rev',(metal(.8,.9,3000)[::-1]),SR,.005); hit('zap',np.tanh(2*chirp((1900,120),.16))*env(5120,.001,.16)); hit('ice1',modal([3520,5270,8100],[1,.5,.3],[.35,.2,.1],.3)); hit('boom',lp(nz(.7),220)*env(22400,.004,.7)*2+chirp((70,34),.7)*env(22400,.002,.8),22050,.3)
def quack(): return 0
if __name__=='__main__':
    for n,l in OUT.items():
        for s in l: s['lk']=loud(s['x'])
    pickle.dump((OUT,K),open('inst.pkl','wb'))
    tot=sum(len(s['x'])*s['sr']/SR for l in OUT.values() for s in l); kt=sum(len(x)*sr/SR for x,sr in K.values())
    print(len(OUT),sum(map(len,OUT.values())),len(K),'KB',tot/2048,kt/2048)
    for n,l in OUT.items(): print(n,[round(s['lk'],1) for s in l],[round(float(np.max(np.abs(s['x']))),2) for s in l][:2])
