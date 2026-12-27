# Produced by Jack Orville Rose Jr. Every effect is built from maths: thumps, cloth, wood, pans, springs and tiny toy voices.
from lib import *
import inst, pickle
F={}  # name -> (signal, rate)
def fx(n,x,sr=SR,r=.02,p=.89,a=.0004): F[n]=(fade(norm(np.asarray(x),p),a,r),sr)
E=lambda d,a,t:env(int(d*SR),a,t)
def thump(f0,f1,d,t60): return chirp(f1+(f0-f1)*np.exp(-T(d)/.025),d)*E(d,.0015,t60)
def slap(d,lo,hi,t60,a=.0008): return bp(nz(d),lo,hi)*E(d,a,t60)
def puff(d,f0,f1,t60,a=.004): return ns(d,(f0,f1),.7,0)*E(d,a,t60)
def pot(f,d,t60): return modal([f*r*R.uniform(.985,1.015) for r in (1,1.52,2.31,2.77,3.61,4.43,5.6,7.1)],[1,.8,.75,.5,.5,.35,.25,.15],[t60/(1+.35*i) for i in range(8)],d)
def bellt(f,d,t60): return modal([f,f*2.0,f*2.76,f*4.07,f*5.4],[1,.35,.25,.12,.10],[t60,t60*.6,t60*.4,t60*.25,t60*.15],d)
def wood(f,d=.12): return mix((modal([f,f*1.62,f*2.45,f*3.8],[1,.6,.35,.2],[.09,.07,.05,.03],d),0,1),(slap(.02,600,6000,.01),0,.8))
def flutter(n,rate,dep): return 1-dep*(.5+.5*np.sin(2*np.pi*rate*np.arange(n)/SR+R.uniform(0,6)))
def reed(f,d,br=.8,mx=12000): f=np.asarray(f); return saw(f,len(f),br,mx)
def gl(d,*pts): # pitch line through points (time share, Hz)
    n=int(d*SR); return np.exp(np.interp(np.linspace(0,1,n),[p[0] for p in pts],[np.log(p[1]) for p in pts]))
def bubble(f,d=.09): return chirp((f,f*2.1),d)*E(d,.004,d*1.1)
seed(11)
# ---- fighting --------------------------------------------------------
for i in range(5):
    k=(1,.92,1.09,.86,1.16)[i]; fx(f'hit{i+1}',np.tanh(1.5*mix((thump(210*k,74*k,.2,.17),0,1.05),(slap(.07,500*k,3800,.045),0,1.5),(puff(.16,2600*k,500,.13),.012,.8),(modal([300*k,455*k],[1,.6],[.07,.05],.1),0,.35))))
for i in range(4):
    k=(1,1.13,.9,1.24)[i]; up=i%2==0; f=gl(.16,(0,760*k),(.35,1350*k if up else 1120*k),(.7,1220*k),(1,880*k if up else 1500*k)); y=reed(f,.16,.75)*(1+.25*np.sin(2*np.pi*58*T(.16))); y=pk(pk(bp(y,700,9000),2900,8,1.5),1500,4,1.5)
    fx(f'squeak{i+1}',mix((y*np.minimum(1,T(.16)/.008)*np.minimum(1,(.16-T(.16))/.05),0,1),(ns(.14,(2500,5200),1.5,1)*E(.14,.01,.12),0,.9)),SR,.03)
for i in range(2):
    k=(1,1.2)[i]; f=gl(.34,(0,520*k),(.15,980*k),(.55,1250*k),(.8,900*k),(1,600*k))*(1+.02*R.standard_normal(int(.34*SR)).cumsum()*.02); y=reed(f,.34,.55)*(1+.5*np.sign(np.sin(2*np.pi*74*T(.34)))); y=pk(pk(hp(y,600),1900,9,1.8),3300,6,2)
    fx(f'squawk{i+1}',mix((np.tanh(y*.8)*np.minimum(1,T(.34)/.01)*np.minimum(1,(.34-T(.34))/.08),0,1),(ns(.3,(1500,3500,1800),1.5,1)*E(.3,.02,.3),0,.6)),SR,.05)
for i in range(3):
    k=(1,.84,1.18)[i]; fx(f'bonk{i+1}',np.tanh(1.3*mix((pot(410*k,.4,.32),0,.45),(thump(330*k,150*k,.16,.14),0,1),(wood(620*k),0,.6),(slap(.03,900,6000,.015),0,.7))),SR,.08)
for i in range(4):
    k=(1,1.2,.85,1.05)[i]; d=(.24,.2,.28,.22)[i]; n=int(d*SR); e=np.interp(T(d)/d,[0,.45,1],[0,1,0])**1.6; fx(f'whoosh{i+1}',(ns(d,(420*k,2300*k,900*k),1.1,1)+.35*ns(d,(1500*k,5500*k,2500*k),.8,1))*e*flutter(n,34,.35),SR,.03)
for i in range(3):
    k=(1,.85,1.2)[i]; fx(f'splat{i+1}',mix((ns(.24,(2600*k,350*k),1.6,0)*E(.24,.002,.2),0,1.3),(thump(190*k,70*k,.12,.1),0,.8),*[(bubble(R.uniform(260,800)*k,.05),R.uniform(.02,.16),.28) for _ in range(5)]),SR,.05)
for i in range(3):
    k=(1,1.25,.82)[i]; fx(f'pop{i+1}',mix((chirp((330*k,1150*k),.075)*E(.075,.002,.075),0,1),(slap(.02,1200,8000,.008),.004,.7),(puff(.07,2500,700,.05),.01,.35)),SR,.02)
fx('ding1',mix((bellt(1568,.7,.8),0,1),(bellt(2349.3,.6,.6),.0,.4),(slap(.008,3000,10000,.004),0,.4)),SR,.2)
fx('chime1',mix(*[(bellt(f,.6,.6),i*.055,1-.1*i) for i,f in enumerate((1046.5,1318.5,1568,2093))]),SR,.2)
def horn(f,d,br=1.05,w=1500): y=saw(f,len(f),br,8000); return pk(lp(y,4200),w,8,1.2)*np.minimum(1,T(d)[:len(f)]/.015)*np.minimum(1,(d-T(d)[:len(f)])/.04)
fx('warn1',np.tanh(1.1*mix((horn(gl(.27,(0,392),(.75,784),(1,784)),.27),0,1),(horn(gl(.27,(0,523),(.75,1046),(1,1046)),.27),.30,1),*[(pot(1300,.12,.12),j*.055,.32) for j in range(9)])),SR,.05)
fx('siren1',np.tanh(1.2*mix((horn(gl(1.0,(0,330),(.42,880),(.55,900),(1,392)),1.0,.9,1700),0,1),(horn(gl(1.0,(0,333),(.42,889),(.55,905),(1,395)),1.0,.9,1200),0,.7),(ns(1.0,(600,1800,700),1.5,1),0,.3))),22050,.15)
def crackle(d,rate,lo,hi): 
    y=np.zeros(int(d*SR)); 
    for _ in range(int(rate*d)): s=int(R.uniform(0,d-.012)*SR); b=bp(nz(.01),lo,hi)*E(.01,.0002,.006); y[s:s+len(b)]+=b*R.uniform(.2,1)**2
    return y
fx('sizzle1',mix((hp(nz(.75),2800)*E(.75,.01,.95),0,.5),(crackle(.75,110,1800,11000),0,2.4),(puff(.2,3000,800,.15),0,.4)),SR,.25)
for i in range(2):
    k=(1,.85)[i]; fx(f'poof{i+1}',mix((ns(.42,(2700*k,420*k,260),.8,0)*E(.42,.004,.38),0,1.4),(thump(260*k,75,.25,.2),0,.8),(ns(.35,(1800,4200),.7,1)*E(.35,.05,.3)*flutter(int(.35*SR),26,.8),.06,.5)),SR,.12)
def wah(f,d,wob=0):
    t=T(d); ff=np.asarray(f)*(1+wob*np.sin(2*np.pi*5.5*t)*np.clip((t-.15)/.2,0,1)); y=saw(ff,len(ff),.8,7000); return svf(y,500+1500*np.sin(np.pi*np.clip(t/d,0,1)*.93)**1.2,2.2,0)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)
seq=[(196,190,.30,0),(185,179,.30,0),(174.6,169,.30,0),(164.8,147,.95,.03)]; fx('trombone1',mix(*[(wah(gl(d,(0,a*.97),(.1,a),(1,b)),d,w),i*.34,1) for i,(a,b,d,w) in enumerate(seq)]),22050,.2)
for i in range(2):
    k=(1,1.12)[i]; fx(f'dong{i+1}',np.tanh(1.2*mix((pot(262*k,.95,1.1),0,.8),(modal([262*k,264.5*k],[.8,.6],[1.2,1.1],.95),0,.7),(thump(180,90,.12,.1),0,.7),(slap(.02,1500,8000,.01),0,.5))),SR,.3)
fx('cymbal1',mix((inst.K['crash'][0][:int(.8*SR)]*E(.8,.0004,.9),0,1),(pot(890,.6,.6),0,.5),(pot(1210,.5,.5),.012,.3)),SR,.2)
for i in range(2):
    k=(1,1.2)[i]; d=.55; t=T(d); f=(150+230*(1-np.exp(-t/.16)))*k*(1+.34*np.exp(-t/.28)*np.sin(2*np.pi*(17-9*t)*t)); y=np.sin(2*np.pi*np.cumsum(f)/SR)+.45*np.sin(4*np.pi*np.cumsum(f)/SR+.6)+.3*np.sin(6.05*np.pi*np.cumsum(f)/SR)+.12*np.sin(14.2*np.pi*np.cumsum(f)/SR); fx(f'boing{i+1}',mix((y*E(d,.002,.5),0,1),(slap(.015,1500,7000,.008),0,.6)),SR,.12)
for i in range(2):
    d=(.62,.5)[i]; n=int(d*SR); t=T(d); f=gl(d,(0,150),(.2,118),(.55,96),(.8,128),(1,82))*(1.1 if i else 1); j=np.interp(t,np.linspace(0,d,60),1+.13*R.standard_normal(60)); y=saw(f*j,n,.35,5000); y=np.maximum(y,0)**1.3; y=pk(pk(lp(hp(y,90),2600),420,9,1.5),950,7,1.5); a=np.interp(t,np.linspace(0,d,26),np.clip(.75+.35*R.standard_normal(26),.15,1.2)); fx(f'whoopee{i+1}',np.tanh(1.3*norm(mix((y*a*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.09),0,1),(lp(nz(d),900)*a,0,.4)),1)),22050,.05)
def vo(f,d,F1,F2,br=.9,noise=.06):
    n=int(d*SR); y=saw(f,n,br,9000)+noise*R.standard_normal(n)*3; w=np.linspace(0,1,n); return vowel(y,F1)*(1-w)+vowel(y,F2)*w
EE=(560,3000,4100,5200); AA=(1150,1750,3400,4900); OO=(520,1050,3200,4700); UH=(850,1500,3300,4800); EH=(760,2500,3600,5000)
for i in range(2):
    k=(1,1.25)[i]; fx(f'sneeze{i+1}',mix((norm(vo(gl(.16,(0,430*k),(1,700*k)),.16,UH,AA))*np.interp(T(.16),[0,.03,.13,.16],[0,.5,1,0]),0,.55),(hp(nz(.06),3500)*E(.06,.004,.05),.185,1.6),(ns(.26,(5200,2400,1500),.8,1)*E(.26,.004,.22),.21,2.2),(norm(vo(gl(.17,(0,760*k),(1,420*k)),.17,OO,OO))*E(.17,.01,.2),.215,.6)),SR,.05)
fx('freeze1',mix(*[(bellt(R.uniform(2600,5200),.4,.35),R.uniform(0,.22),.22) for _ in range(11)],(chirp((1500,4200),.42)*np.hanning(int(.42*SR)),0,.25),(crackle(.42,90,3000,13000),0,1.8),(hp(nz(.5),6000)*E(.5,.05,.45),0,.35)),SR,.15)
for i in range(2): fx(f'fire{i+1}',mix((ns(.42,(420,1100,350),.8,0)*np.interp(T(.42)/.42,[0,.2,1],[0,1,0]),0,1.8),(crackle(.42,45,900,7000),0,1.3)),SR,.08)
for i in range(3):
    k=(1,.86,1.16)[i]; fx(f'crash{i+1}',np.tanh(1.2*mix((thump(240*k,80,.25,.2),0,1),(wood(260*k,.2),0,.7),*[(pot(R.uniform(420,1500),.4,R.uniform(.15,.4)),j*.05+R.uniform(0,.04),.42/(1+.25*j)) for j in range(6)],(slap(.2,900,8000,.12),0,.6))),SR,.12)
for i in range(2):
    k=(1,.85)[i]; fx(f'slam{i+1}',np.tanh(1.6*mix((thump(150*k,38*k,.6,.5),0,1.3),(puff(.4,1800,150,.3,.002),0,1.2),(wood(170*k,.25),0,.9),*[(pot(R.uniform(600,1600),.25,.2),.08+j*.06,.13) for j in range(4)])),22050,.15)
def snor():
    d=.62; t=T(d); f=62+16*np.sin(np.pi*t/d); y=np.maximum(saw(f,len(t),.2,3500),0)+.8*nz(d)*(1+np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))); y=pk(pk(lp(hp(y,80),2200),330,8,1.5),1000,5,1.5)*np.sin(np.pi*t/d)**.7
    d=.6; t=T(d); return mix((norm(y,1),0,1),(chirp(gl(d,(0,1250),(.5,1420),(1,900)),d)*np.sin(np.pi*t/d)*(1+.4*np.sin(2*np.pi*22*t)),.66,.22),(ns(d,(700,1300,600),2,1)*np.sin(np.pi*t/d),.66,.8))
fx('snore1',snor(),22050,.1)
def roar(k,d=.75):
    t=T(d); n=len(t); f=gl(d,(0,120*k),(.2,185*k),(.6,150*k),(1,88*k))*(1+.05*np.sin(2*np.pi*27*t)+.03*R.standard_normal(n)); y=saw(f,n,.45,5000)+1.2*nz(d); y=vowel(y,(620*k,1100*k,2400,3500),(110,130,200,300)); return np.tanh(2.2*norm(y,1)*np.interp(t/d,[0,.12,.6,1],[0,1,.8,0]))
fx('roar1',mix((roar(1),0,1),(roar(1.5),.01,.35)),22050,.08); fx('roar2',mix((roar(.85),0,1),(roar(1.35),.01,.35)),22050,.08)
fx('zap1',np.tanh(2*mix((chirp((1700,240),.17)*E(.17,.001,.16),0,1),(chirp((2550,330),.15)*E(.15,.001,.14)*np.sign(np.sin(2*np.pi*90*T(.15))),0,.5),(crackle(.17,160,2500,12000),0,1.4))),SR,.03)
fx('teleport1',mix(*[(np.sin(2*np.pi*np.cumsum(gl(.13,(0,500*2**(j*.25)),(1,1500*2**(j*.25))))/SR)*np.hanning(int(.13*SR)),j*.095,1) for j in range(4)],(ns(.5,(900,5000),1.5,1)*np.hanning(int(.5*SR)),0,.7)),SR,.05)
for i in range(2): k=(1,1.3)[i]; fx(f'blorp{i+1}',mix((chirp((170*k,560*k),.17)*np.interp(T(.17)/.17,[0,.1,.7,1],[0,1,.9,0]),0,1),(bubble(620*k,.07),.12,.5),(puff(.1,900,300,.08),0,.4)),22050,.02)
# ---- moves --------------------------------------------------------------
for i in range(2):
    k=(1,.88)[i]; fx(f'land{i+1}',mix((thump(130*k,58*k,.18,.15),0,1),(puff(.16,1500*k,300,.13),0,1.1),(slap(.05,300,1800,.04),0,.6)),22050,.04)
    n=int(.26*SR); fx(f'dash{i+1}',mix((ns(.26,(600*k,3200*k,1200*k),.9,1)*np.interp(T(.26)/.26,[0,.18,1],[0,1,0])*flutter(n,40,.4),0,1.4),(thump(150,70,.09,.07),0,.4),(ns(.2,(350,900),.7,0)*E(.2,.01,.16),0,.6)),SR,.04)
    fx(f'grab{i+1}',mix((slap(.05,300*k,2400*k,.035),0,1.3),(thump(170*k,85,.09,.07),0,.6),(ns(.12,(900,2600),1.3,1)*np.hanning(int(.12*SR)),.02,.9)),SR,.03)
    fx(f'throw{i+1}',mix((ns(.3,(350*k,1900*k,3000*k),1.,1)*np.interp(T(.3)/.3,[0,.6,1],[0,1,0])**1.4,0,1.5),(norm(vo(gl(.12,(0,480*k),(1,820*k)),.12,UH,OO))*np.hanning(int(.12*SR)),.05,.35)),SR,.04)
fx('catch1',mix((slap(.05,400,3200,.03),0,1.3),(thump(220,110,.1,.08),0,.8),(chirp((620,980),.06)*np.hanning(int(.06*SR)),.045,.35)),SR,.03)
surf={'soft':lambda k:mix((thump(120*k,70*k,.07,.05),0,.8),(slap(.06,200,1300*k,.04,.004),0,1)),
'wood':lambda k:mix((wood(230*k,.09),0,1),(slap(.03,200,1500,.02,.002),0,.6),(modal([95*k],[1],[.08],.09),0,.5)),
'tile':lambda k:mix((modal([870*k,1650*k,2700*k],[.5,.5,.3],[.03,.025,.02],.06),0,.6),(slap(.04,900,6500,.02,.001),0,1),(thump(140,80,.05,.04),0,.5)),
'snow':lambda k:mix((crackle(.13,420,1200*k,7000)*np.hanning(int(.13*SR)),0,2),(puff(.12,1700*k,500,.1,.02),0,.6)),
'water':lambda k:mix((ns(.16,(700*k,2600*k,900*k),1.2,1)*E(.16,.006,.13),0,1),(bubble(420*k,.05),.03,.45),(bubble(700*k,.04),.08,.3)),
'sand':lambda k:mix((bp(nz(.12),1500*k,6000)*np.interp(T(.12)/.12,[0,.3,1],[0,1,0])**1.3,0,1),(puff(.08,800,250,.06),0,.6))}
for s,g in surf.items():
    for i in range(3): fx(f'step_{s}{i+1}',g((1,1.13,.9)[i]),SR if s in('tile','snow') else 22050,.015)
# ---- menus: paper cards, knobs, drawers, the counter bell --------------------
for i in range(2):
    k=(1,1.1)[i]; fx(f'select{i+1}',mix((wood(880*k,.08),0,.7),(modal([1568*k,3136*k,4300*k],[1,.3,.2],[.22,.12,.05],.2),.012,.6)),SR,.05)
    fx(f'ui_page{i+1}',mix((bp(nz(.2),1500*k,9000)*np.interp(T(.2)/.2,[0,.25,.5,.7,1],[0,1,.35,.8,0])*flutter(int(.2*SR),60,.5),0,1),(slap(.03,500,3000,.02),.16,.7)),SR,.02)
    fx(f'ui_tick{i+1}',mix((modal([1900*k,3400*k,5200*k],[1,.6,.4],[.02,.015,.012],.045),0,1),(modal([420*k],[1],[.03],.045),0,.7)),SR,.01)
for i in range(3): fx(f'move{i+1}',mix((wood((1,1.12,.9)[i]*690,.06),0,1),(slap(.02,1500,6000,.01),0,.25)),22050,.015)
fx('back1',mix((wood(420,.1),0,1),(thump(260,140,.1,.08),.03,.7)),22050,.03)
fx('ui_drawer1',mix((ns(.24,(500,1500),1.4,1)*np.interp(T(.24)/.24,[0,.2,.9,1],[0,1,.8,0])*flutter(int(.24*SR),45,.6),0,1),(wood(190,.14),.22,1.1),(pot(1700,.12,.08),.23,.18)),SR,.04)
fx('ui_bell1',mix((modal([2794,5620,8380,11200],[1,.45,.2,.1],[.9,.5,.25,.1],.9),0,1),(slap(.01,3000,11000,.005),0,.6)),SR,.3)
fx('ui_stamp1',mix((thump(170,70,.14,.1),0,1),(wood(300,.12),0,.7),(slap(.05,400,3500,.03),0,.8)),22050,.03)
fx('count1',mix((modal([523.25,2056,4800],[1,.3,.1],[.35,.12,.04],.3),0,1),(wood(1046,.08),0,.5)),SR,.08)
fx('go1',mix(*[(modal([f,f*3.93],[1,.25],[.7,.2],.7),0,.6) for f in (523.25,659.3,784,1046.5)],(bellt(2093,.7,.7),0,.4),(inst.K['splash'][0]*E(.6,.0004,.5),0,.35)),SR,.2)
fx('bell1',mix((modal([540,809,1215,1840],[1,.85,.3,.2],[.4,.36,.2,.1],.5),0,1),(modal([560,835],[.7,.5],[.35,.3],.35),.11,.7),(slap(.01,1500,8000,.006),0,.4)),SR,.12)
fx('coin1',mix((modal([1976,4100,6900],[1,.4,.2],[.12,.08,.05],.1),0,.8),(modal([2637,5420,8900],[1,.4,.2],[.5,.25,.1],.42),.075,1)),SR,.12)
fx('ach1',mix(*[(bellt(f,.8,.8),i*.075,1) for i,f in enumerate((783.99,1046.5,1318.5,1568,2093))],(jg:=inst.K['jingle'][0],.3,.25)),SR,.3)
fx('tick1',mix((modal([2600,4100],[1,.5],[.02,.015],.04),0,1),(modal([900],[1],[.02],.04),0,.5)),SR,.01)
fx('save1',mix((bellt(1046.5,.4,.4),0,.8),(bellt(1568,.5,.5),.09,.8),(ns(.1,(1500,5000),1,1)*np.hanning(int(.1*SR)),0,.5)),SR,.15)
fx('error1',mix((modal([196,392,600],[1,.5,.2],[.2,.12,.08],.16),0,1),(modal([174.6,349,540],[1,.5,.2],[.25,.15,.08],.24),.13,1),(wood(300,.08),0,.5),(wood(270,.08),.13,.5)),22050,.05)
fx('ko1',np.tanh(1.4*mix((thump(190,42,.7,.6),0,1.2),(pot(262,.9,.9),0,.55),(slap(.1,500,5000,.06),0,1),(puff(.5,2200,250,.4),.02,.7),*[(bellt(f,.4,.35),.12+i*.07,.16) for i,f in enumerate((2093,1568,1318,1046))])),SR,.25)
fx('heart1',mix((thump(92,46,.18,.15),0,1),(thump(80,42,.2,.17),.2,.75),(slap(.05,90,500,.04,.004),0,.7),(slap(.05,90,450,.04,.004),.2,.5)),22050,.05)
# ---- little toy voices ---------------------------------------------------
def syl(f0,d,c,V1,V2,br=.7,rise=1.12):
    n=int(d*SR); f=gl(d,(0,f0*.94),(.3,f0),(1,f0*rise)); y=norm(vo(f,d,V1,V2,br,.03),1)*np.interp(T(d)/d,[0,.12,.65,1],[0,1,.85,0]); p=[(y,.012,1)]
    if c in 'pbdgt': p.append((slap(.02,*dict(p=(500,2500),b=(200,1200),d=(1500,5000),g=(900,2600),t=(2500,9000))[c],.012),0,.9))
    if c=='s': p.append((hp(nz(.04),4500)*E(.04,.01,.04),0,.5))
    if c in 'mn': p.append((norm(lp(saw(np.full(int(.035*SR),f0*.95),int(.035*SR),1),900),.5)*np.hanning(int(.035*SR)),0,.9))
    return mix(*p)
V=[('b',AA,EH),('d',EE,EH),('m',OO,UH),('g',UH,AA),('w',OO,AA),('p',EH,EE),('n',AA,OO),('t',EE,EE)]
for i,(c,a,b) in enumerate(V): fx(f'babble{i+1}',syl(330,.105,c,a,b,rise=(1.12,.9,1.2,1.05,1.25,.92,1.1,1.3)[i]),22050,.02)
for i in range(4):
    d=.11; f=gl(d,(0,430),(.3,(720,640,800,560)[i]),(1,390)); y=reed(f,d,.5)*(1+.5*np.sign(np.sin(2*np.pi*80*T(d)))); y=pk(pk(hp(y,400),1500,9,1.8),2900,6,2)*np.interp(T(d)/d,[0,.1,.6,1],[0,1,.8,0]); fx(f'bawk{i+1}',np.tanh(norm(y,1)*1.4),22050,.02)
for nm,f0,br,sc in (('low',150,.6,.78),('mid',290,.7,1.),('high',470,.8,1.12),('robot',220,.2,.95),('narr',215,.9,.85)):
    for i in range(3):
        c,a,b=V[(i*3+len(nm))%8]; y=syl(f0,.075,c,tuple(q*sc for q in a),tuple(q*sc for q in b),br,(1.08,.94,1.0)[i])
        if nm=='robot': y=y*np.sign(np.sin(2*np.pi*110*np.arange(len(y))/SR))
        fx(f'type_{nm}{i+1}',y,22050,.015)
# ---- the crowd of toys -----------------------------------------------------
def crowd(d,n,pit,Vs,shape,sp=.2):
    y=np.zeros(int(d*SR))
    for _ in range(n):
        dd=d*R.uniform(.55,.95); s=R.uniform(0,min(sp,d-dd)); f0=R.uniform(*pit); f=gl(dd,*[(q,f0*g*R.uniform(.96,1.04)) for q,g in shape])*(1+.012*np.sin(2*np.pi*R.uniform(4.5,7)*T(dd)+R.uniform(0,6))); k=R.uniform(.85,1.25); a,b=[tuple(q*k for q in v) for v in Vs]; v=norm(vo(f,dd,a,b,R.uniform(.6,1.),.05),1)*np.interp(T(dd)/dd,[0,.1,.6,1],[0,1,.8,0]); i=int(s*SR); y[i:i+len(v)]+=v*R.uniform(.3,1)
    return y
def claps(d,rate): 
    y=np.zeros(int(d*SR))
    for _ in range(int(rate*d)):
        q=R.uniform(0,1); s=int(q*(d-.06)*SR); b=bp(nz(.05),R.uniform(500,1100),R.uniform(3000,6500))*E(.05,.0008,.03); y[s:s+len(b)]+=b*R.uniform(.2,1)*np.interp(q,[0,.15,.6,1],[.3,1,.9,.2])
    return y
fx('crowd_cheer1',mix((norm(crowd(1.7,34,(290,640),(AA,EH),[(0,.8),(.25,1.25),(1,.95)]),1),0,1),(norm(claps(1.7,70),1),0,.45),(chirp(gl(.5,(0,1500),(.4,2500),(1,2100)),.5)*np.hanning(int(.5*SR)),.5,.06)),22050,.5)
fx('crowd_cheer2',mix((norm(crowd(1.5,30,(320,700),(EH,EE),[(0,.9),(.3,1.2),(1,1.)]),1),0,1),(norm(claps(1.5,60),1),0,.4)),22050,.5)
fx('crowd_gasp1',mix((norm(crowd(.75,26,(300,560),(UH,OO),[(0,1.15),(.3,1.2),(1,.7)],.08),1),.05,1),(ns(.3,(900,2600),1,1)*np.hanning(int(.3*SR)),0,1.2)),22050,.2)
fx('crowd_clap1',claps(1.7,95),22050,.4)
# ---- room sounds: played now and then behind the fight -------------------------
A=lambda n,x,sr=22050,r=.1:fx('a_'+n,x,sr,r)
t_=lambda d,*p:np.interp(T(d)/d,[q[0] for q in p],[q[1] for q in p])
A('owl',mix(*[(chirp(gl(d,(0,330),(.3,392),(1,345)),d)*t_(d,(0,0),(.2,1),(.7,.8),(1,0)),s,g) for s,d,g in ((0,.22,.6),(.36,.14,.5),(.55,.5,1))],(ns(1.05,(400,420),4,1),0,.05)))
f=gl(.9,(0,95),(.4,160),(.7,120),(1,190)); n=len(f); ph=np.cumsum(f)/SR; y=np.diff(np.floor(ph),prepend=0)*R.uniform(.5,1,n); y=sum(modal([fq],[1],[.05],.08)[:1]*0 for fq in (1,)) if 0 else S.lfilter(modal([410,770,1290,2100],[1,.8,.6,.4],[.05,.04,.03,.02],.06),[1],y); A('creak',y*t_(.9,(0,0),(.2,.8),(.6,1),(1,0)))
for i,f in enumerate((1250,1720)): A(f'drip{i+1}',mix((chirp((f*.8,f*1.25),.06)*E(.06,.001,.05),0,1),(chirp((f*.9,f*1.35),.08)*E(.08,.004,.07),.07,.4)),22050,.02)
A('train',np.tanh(sum(horn(np.full(int(1.5*SR),q*1.),1.5,1.1,900)*(.5) for q in (277,349,415,466))*t_(1.5,(0,0),(.07,1),(.45,1),(.5,.15),(.56,1),(.85,.9),(1,0))),22050,.2)
for i in range(2): d=(.5,.32)[i]; f=gl(d,(0,900),(.2,1500),(.6,1250),(1,820)); A(f'gull{i+1}',pk(bp(reed(f,d,.6)*(1+.3*np.sin(2*np.pi*31*T(d))),700,7000),2600,8,2)*t_(d,(0,0),(.15,1),(.6,.7),(1,0)))
def cric(d,rate,f): t=T(d); e=np.maximum(0,np.sin(2*np.pi*rate*t))**1.5; return np.sin(2*np.pi*f*t)*e
A('cricket',cric(.24,34,4300)*t_(.24,(0,0),(.2,1),(.8,1),(1,0)),SR,.02)
for i in range(2): d=.3; f=gl(d,(0,170),(1,(150,210)[i])); A(f'frog{i+1}',vowel(np.maximum(saw(f*.4,int(d*SR),.2,5000),0),(520,1250,2300,3200))*t_(d,(0,0),(.1,1),(.7,.8),(1,0)))
B=[[(0,3200),(.3,4400),(.6,3300),(1,4700)],[(0,4600),(.5,2900),(1,3600)],[(0,2600),(.2,3300),(.4,2700),(.6,3400),(.8,2700),(1,3500)]]
for i,b in enumerate(B): d=(.18,.22,.4)[i]; A(f'bird{i+1}',mix((chirp(gl(d,*b),d)*t_(d,(0,0),(.1,1),(.8,.8),(1,0)),0,1),(chirp(gl(d,*b),d)*t_(d,(0,0),(.1,1),(1,0)),d+.07,.7)),SR,.02)
for i,f in enumerate((240,390,560)): A(f'bub{i+1}',mix((bubble(f,.12),0,1),(bubble(f*1.5,.06),.09,.5)),22050,.02)
A('tock1',wood(1500,.05),22050,.01); A('tock2',wood(1180,.05),22050,.01)
A('thunder',(lp(nz(2.4),420)*np.interp(T(2.4),np.linspace(0,2.4,30),np.abs(R.standard_normal(30))*np.linspace(1.2,.1,30)+np.linspace(.6,0,30)))*3+pad(slap(.3,200,3000,.25),int(2.4*SR))*.5,22050,.6)
A('howl',mix((chirp(gl(1.7,(0,300),(.25,520),(.7,505),(1,340))*(1+.008*np.sin(2*np.pi*5*T(1.7))),1.7)*t_(1.7,(0,0),(.2,.8),(.7,1),(1,0)),0,1),(chirp(gl(1.7,(0,600),(.25,1040),(.7,1010),(1,680)),1.7)*t_(1.7,(0,0),(.2,.8),(.7,1),(1,0)),0,.2)),22050,.2)
A('bat',mix(*[(chirp((7200,5200),.03)*np.hanning(960),j*.05,1) for j in range(4)]),SR,.01)
A('foghorn',np.tanh(1.4*horn(gl(1.8,(0,104),(.75,104),(1,82)),1.8,.9,420)*t_(1.8,(0,0),(.12,1),(.85,1),(1,0))),22050,.3)
A('whale',mix((chirp(gl(1.9,(0,210),(.3,390),(.55,300),(.8,520),(1,430)),1.9)*t_(1.9,(0,0),(.2,1),(.8,.7),(1,0)),0,1),(chirp(gl(1.9,(0,420),(.3,780),(.55,600),(.8,1040),(1,860)),1.9)*t_(1.9,(0,0),(.2,1),(.8,.7),(1,0)),0,.3)),22050,.3)
A('sonar',modal([1175,2350],[1,.1],[1.6,.5],1.3,.004),22050,.4)
A('beep',mix((modal([1480],[1],[.12],.1,.004),0,1),(modal([1975],[1],[.12],.1,.004),.12,.8)),22050,.03)
A('clank',mix((pot(300,.5,.5),0,1),(pot(820,.35,.3),.03,.5),(lp(slap(.2,200,3000,.15),3000),0,.4)),22050,.15)
A('parrot',mix(*[(pk(bp(reed(gl(.13,(0,900),(.4,1700),(1,1100)),.13,.5),600,8000),2400,8,2)*np.hanning(int(.13*SR)),j*.17,1-.2*j) for j in range(3)]),22050,.02)
A('monkey',mix(*[(norm(vo(gl(.12,(0,420+60*j),(1,640+90*j)),.12,OO,UH),1)*np.hanning(int(.12*SR)),j*.15,.5+.12*j) for j in range(5)]),22050,.02)
A('flap',mix(*[(bp(nz(.09),300,2600)*np.hanning(int(.09*SR)),j*.12,1-.15*j) for j in range(5)]),22050,.02)
A('buoy',mix((modal([660,1332,1850,2700],[1,.6,.4,.2],[1.3,.8,.5,.3],1.1),0,1),(modal([655,1320],[.6,.3],[1.2,.7],.8),.35,.6)),22050,.4)
A('spray',ns(1.2,(600,2600,900),.7,1)*t_(1.2,(0,0),(.35,1),(1,0)),22050,.4)
A('voicewow',norm(crowd(.8,8,(300,600),(UH,OO),[(0,.9),(.4,1.3),(1,.8)]),1),22050,.2)
A('horn2',mix((horn(np.full(int(.16*SR),392.),.16,.8,1200),0,1),(horn(np.full(int(.22*SR),392.),.22,.8,1200),.22,1)),22050,.05)
# seamless background loops (length, then made circular)
def circ(y,d,x=.4): n=int(d*SR); k=int(x*SR); w=np.sqrt(np.linspace(0,1,k)); z=y[:n].copy(); z[:k]=z[:k]*w+y[n:n+k]*np.sqrt(1-np.linspace(0,1,k)); return z
LOOP={}
def L(n,x,sr=22050): F['l_'+n]=(norm(x,.89),sr); LOOP['l_'+n]=1
mur=crowd(4.5,46,(130,330),(UH,EH),[(0,1),(.3,1.1),(.6,.92),(1,1.02)],3.2)
def murm(d,n):
    y=np.zeros(int(d*SR))
    for _ in range(n):
        dd=R.uniform(.09,.2); s=int(R.uniform(0,d-dd)*SR); f0=R.uniform(130,420); a,b=[tuple(q*R.uniform(.7,1.1) for q in V[R.integers(8)][1+R.integers(2)]) for _ in 'ab']; v=norm(vo(gl(dd,(0,f0),(1,f0*R.uniform(.85,1.2))),dd,a,b,1.,.02),1)*np.hanning(int(dd*SR)); y[s:s+len(v)]+=v*R.uniform(.1,1)**2
    return lp(y,2600)
L('murmur',circ(murm(4.0,520),3.5))
L('cicada',circ(sum(np.sin(2*np.pi*q*T(2.4))*(.5+.5*np.sin(2*np.pi*r*T(2.4)+R.uniform(0,6))) for q,r in ((4600,21),(5050,27),(5500,23)))*(1+.3*np.sin(2*np.pi*.5*T(2.4))),2.0),SR)
pickle.dump((F,LOOP),open('sfx.pkl','wb'))
print(len(F),'KB',sum(len(x)*sr/SR for x,sr in F.values())/2048)
if __name__=='__main__':
    import collections; g=collections.OrderedDict()
    for n,(x,sr) in F.items(): g.setdefault(n.rstrip('0123456789'),[]).append((round(loud(x,.1),1),round(len(x)/SR,2)))
    print(' '.join(f'{k}:{v}' for k,v in g.items()).replace('np.float64',''))
