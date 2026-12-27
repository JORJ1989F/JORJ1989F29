from lm import *
# Landmarks for the second half of the arenas. Produced by Jack Orville Rose Jr
import lm
BR='#d8a838';GO='#f0b830';ST='#c4c8ce';CU='#d07a48';WD='#9a6236';DW='#5e3820';CR='#f2e6cf';RD='#c8302c';IR='#3a3c44';OK='#b87840'
rad=math.radians
_nr=lm.nrm
def _safe(V,F):
    N=_nr(V,F);z=np.linalg.norm(N,axis=1)<.5
    if z.any():m=N[~z].sum(0);N[z]=m/np.linalg.norm(m) if np.linalg.norm(m)>1e-6 else (0,1,0)
    return N
lm.nrm=_safe
_ad=lm.add
def add(V,N,*a,**k):
    N=np.nan_to_num(np.asarray(N,float).reshape(-1,3));z=np.linalg.norm(N,axis=1)<1e-6;N=N.copy();N[z]=(0,1,0);_ad(V,N,*a,**k)
lm.add=add
class T(T):
    def __init__(self,*a,**k):self.m=mat(*a,**k)
def fit(**k):
    """scale and move a whole landmark"""
    def d(f):
        def g():
            with T(**k):f()
        return g
    return d
_c=np.array([(x,y,z) for x in(-.5,.5) for y in(0,1) for z in(-.5,.5)],float)
def bx(x,y,z,w,h,d,fam='pine',col='#b87',ry=0,rx=0,rz=0,**k):
    """a plain block with five sides, for small things that come in hundreds; x z centre, y bottom"""
    V=[];N=[];F=[]
    for ax,sg in((0,1),(0,-1),(1,1),(2,1),(2,-1)):
        u,v=(ax+1)%3,(ax+2)%3;b=len(V)
        for a,c in((-1,-1),(1,-1),(1,1),(-1,1)):
            p=[0,0,0];p[ax]=sg;p[u]=a;p[v]=c;V.append((p[0]*w/2,p[1]*h/2,p[2]*d/2));n=[0,0,0];n[ax]=sg;N.append(n)
        F+=[(b,b+1,b+2),(b,b+2,b+3)] if sg>0 else [(b,b+2,b+1),(b,b+3,b+2)]
    add(V,N,F,fam,col,mat(x,y+h/2,z,ry,rx,rz),**k)
def dot(x,y,z,r,fam='gloss',col='#ffffff',ry=0,rx=0,sy=1,n=6,rz=0,**k):
    """half a small ball, flat side down"""
    lathe(x,y,z,[(r,0),(r*.75,r*.6*sy),(0,r*.95*sy)],fam,col,n,ry=ry,rx=rx,rz=rz,hard=181,**k)
def rnd(a,b):return lm.R.uniform(a,b)
def pick(*c):return lm.R.choice(c)
def arcp(cx,cy,z,r,a0,a1,n=16,ry=None):
    """points of an arc facing the camera, degrees from the right, anticlockwise"""
    return [(cx+r*cos(rad(a0+(a1-a0)*i/n)),cy+(ry or r)*sin(rad(a0+(a1-a0)*i/n)),z) for i in range(n+1)]
def hang(x0,y0,x1,y1,z,dip,n):
    return [(x0+(x1-x0)*i/(n-1),y0+(y1-y0)*i/(n-1)-dip*4*(i/(n-1))*(1-i/(n-1)),z) for i in range(n)]
def lights(x0,y0,x1,y1,z,dip,n,c=('#ffd070','#ff7a6a','#7ad0ff','#a0e070'),r=.03,wire='#2c3038'):
    p=hang(x0,y0,x1,y1,z,dip,n);tube(p,.007,'rubber',wire,5)
    for i,q in enumerate(p):cyl(q[0],q[1]-.03,q[2],.012,.03,'brass',BR,n=6);sph(q[0],q[1]-.03-r*.8,q[2],r,'emit',c[i%len(c)],n=8)
def bunting(x0,y0,x1,y1,z,dip,n,c=('#e84a3a','#f8f0e0','#3a8ac8','#f0c040'),s=.12,sh=None):
    p=hang(x0,y0,x1,y1,z,dip,n+1);tube(p,.006,'fabric','#f4ecd8',5)
    for i in range(n):
        a,b=p[i],p[i+1];mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;w=abs(b[0]-a[0])*.42;ext(mx,my,z,sh or [(-w,0),(w,0),(0,-s)],.008,'fabric',c[i%len(c)],.002,rx=rnd(-10,14),rz=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),back=False)
def flower(x,y,z,r,col='#f07ab0',c2='#f8d048',rx=-40,ry=0,n=5):
    with T(x,y,z,ry,rx):
        V=[(0,0,.0)];F=[]
        for i in range(n):
            a=tau*i/n;w=tau/n*.42;b=len(V);V+=[(r*.95*sin(a-w),r*.95*cos(a-w),r*.12),(r*1.12*sin(a),r*1.12*cos(a),r*.3),(r*.95*sin(a+w),r*.95*cos(a+w),r*.12)];F+=[(0,b+1,b),(0,b+2,b+1)]
        N=[(0,0,1)]+[(v[0]*.5/r,v[1]*.5/r,.8) for v in V[1:]];add(V,N,F,'fabric',col);add(V,-np.array(N),[(p,r_,q) for p,q,r_ in F],'fabric',col);dot(0,0,r*.05,r*.3,'fabric',c2,rx=90)
def catnap(x,y,z,r,col='#8a8c98',c2='#f4f0ec',ry=0):
    """a cat asleep in a ring"""
    with T(x,y,z,ry):
        blob(0,r*.5,0,r,'fabric',col,sx=1.25,sy=.55,sz=.9,amp=.03,n=18);cathead(r*.75,r*.55,r*.55,r*.48,col,c2,20,8,wh=False);tube([(-r*1.1,r*.35,.0),(-r*1.0,r*.25,r*.7),(-r*.1,r*.2,r*1.02),(r*.4,r*.22,r*1.0)],r*.14,'fabric',c2,8,sm=4)
def bunch(x,y,z,r,n,cols,fr=.06,sy=.7,lc='#4a8a3a'):
    for i in range(n):
        a=rnd(-100,100);e=rnd(5,85);d=(sin(rad(a))*cos(rad(e)),sin(rad(e)),cos(rad(a))*cos(rad(e)));flower(x+d[0]*r,y+d[1]*r*sy,z+d[2]*r,fr*rnd(.8,1.15),pick(*cols),rx=-e,ry=a)
    for i in range(int(n*.8)):leaf(x+rnd(-r,r)*.7,y,z+rnd(-r,r)*.5,r*.95,r*.35,rnd(-110,110),-rnd(15,60),lc)
def loaf(x,y,z,r,col='#c8803a',l=1.5,ry=0,cuts=3):
    with T(x,y,z,ry):
        blob(0,r*.55,0,r,'bread',col,sx=l,sy=.68,sz=.85,amp=.05,n=16,seed=int(x*97)%50,flat=-.55)
        for i in range(cuts):box((i-(cuts-1)/2)*r*l*1.2/cuts,r*1.17,0,r*.16,.012,r*.8,'bread','#f4dcae',.004,ry=30)
def barrel(x,y,z,r,h,col=WD,hoop='#4a4c54',ry=0,rx=0,rz=0,n=24):
    with T(x,y,z,ry,rx,rz):
        lathe(0,0,0,[(0,.02),(r*.8,.02),(r*.82,0),(r*.96,h*.25),(r,h*.5),(r*.96,h*.75),(r*.82,h),(r*.8,h-.02),(0,h-.02)],'oak',col,n)
        for t,k in((.07,.86),(.27,.975),(.73,.975),(.93,.86)):cyl(0,h*t-.018,0,r*k+.008,.036,'iron',hoop,n=n,cap=False)
def cup(x,y,z,r=.05,col='#f8f4ea',tea='#8a4a22',ry=0):
    with T(x,y,z,ry):lathe(0,0,0,[(0,0),(r*1.7,0.006),(r*1.8,.014),(r*.7,.012)],'gloss',col,16);lathe(0,.014,0,[(r*.5,0),(r*.6,.01),(r*1.0,r*.7),(r*1.08,r*1.3),(r*.98,r*1.3),(r*.9,r*1.05),(0,r*1.05)],'gloss',col,16);cyl(0,.014+r*1.0,0,r*.9,.006,'syrup',tea,n=14);tor(r*1.25,.014+r*.75,0,r*.35,r*.12,'gloss',col,rx=90,n=10,m=5)
def eyes(x,y,z,gap,r,col='#17131c'):
    for s in(-1,1):sph(x+s*gap,y,z,r,'gloss',col,n=10);sph(x+s*gap-r*.3,y+r*.4,z+r*.8,r*.3,'gloss','#ffffff',n=6)
def cathead(x,y,z,r,col='#f0a04a',c2='#fff2e0',ry=0,rx=0,rz=0,fam='fabric',wh=True):
    """a plush cat's head"""
    with T(x,y,z,ry,rx,rz):
        sph(0,0,0,r,fam,col,sx=1.12,sy=.95,sz=.9,n=24)
        for s in(-1,1):ext(s*r*.62,r*.55,0,[(-r*.38,0),(r*.38,0),(s*r*.16,r*.72)],r*.28,fam,col,r*.07);ext(s*r*.62,r*.62,r*.15,[(-r*.2,0),(r*.2,0),(s*r*.1,r*.42)],r*.03,fam,'#f4a8a8',r*.01);sph(s*r*.24,-r*.27,r*.76,r*.27,fam,c2,n=14,sy=.8)
        eyes(0,r*.12,r*.83,r*.42,r*.13);sph(0,-r*.1,r*.98,r*.1,'gloss','#e8708a',sx=1.3,n=8)
        if wh:
            for s in(-1,1):
                for k in(-1,1):tube([(s*r*.4,-r*.27+k*r*.05,r*.92),(s*r*1.15,-r*.25+k*r*.18,r*.8)],r*.018,'rubber','#3a3038',4)
def planks(x,y,z,w,h,n,d=.04,col=(WD,'#a86e40','#8c5830'),fam='oak',vert=True):
    for i in range(n):
        if vert:box(x-w/2+w*(i+.5)/n,y,z,w/n-.006,h,d,fam,pick(*col),.008)
        else:box(x,y+h*i/n,z,w,h/n-.006,d,fam,pick(*col),.008)
def gear(x,y,z,r,n,d=.08,fam='oak',col=OK,c2=DW,spokes=4,pin=.09,rot=0,ry=0,rx=0):
    with T(x,y,z,ry,rx,rot):
        ext(0,0,0,reg(36,r),d,fam,col,.01,holes=[reg(28,r*.78)]);cyl(0,0,-d*.8,r*.2,d*1.6,fam,c2,rx=90,n=18)
        for k in range(spokes):box(0,-r*.8,0,r*.13,r*1.6,d*.7,fam,c2,.008,rz=180*k/spokes) if False else None
        for k in range(spokes):
            with T(0,0,0,0,0,180*k/spokes):box(0,-r*.82,0,r*.13,r*1.64,d*.7,fam,c2,.008)
        for k in range(n):
            with T(0,0,0,0,0,360*k/n):box(0,r-.01,0,tau*r/n*.5,pin,d*.7,fam,c2,.01)
def L_greenhouse():
    # a pitcher plant that has swallowed a doughnut, in a jungle on a tiled bench
    box(0,0,-.06,2.5,.56,.86,'plaster','#e8e0d0',.01);box(0,.56,-.06,2.6,.06,.94,'marble','#e6efe2',.02)
    for j in range(3):
        for i in range(14):box(-1.16+i*.1785,.03+j*.175,.375,.168,.165,.02,'gloss','#2f8a6a' if (i+j)%2 else '#f4f0e0',.008)
    z=-.44;P0=arcp(0,1.35,z,1.18,0,180,24,1.02)
    for s in(-1,1):box(s*1.18,.62,z,.05,.75,.05,'paint','#f6f8f2',.01)
    tube(P0,.03,'paint','#f6f8f2',8);tube(arcp(0,1.35,z,.62,0,180,16,.54),.016,'paint','#f6f8f2',6)
    for a in range(0,181,30):tube([(.0,1.35,z),(1.18*cos(rad(a)),1.35+1.02*sin(rad(a)),z)],.015,'paint','#f6f8f2',6)
    for x in(-.6,0,.6):box(x,.62,z,.025,.75,.025,'paint','#f6f8f2',.005)
    box(0,1.33,z,2.36,.04,.04,'paint','#f6f8f2',.008);ext(0,.62,z-.02,[(1.18,0),(1.18,.73)]+[(1.18*cos(rad(a)),.73+1.02*sin(rad(a))) for a in range(10,180,10)]+[(-1.18,.73),(-1.18,0)],.006,'glass','#d0f0e0')
    with T(0,.62,.0,0,9):
        lathe(0,0,0,[(0,0),(.3,0),(.36,.2),(.38,.22),(.35,.22),(0,.2)],'clay','#c8683c',24)
        for a in range(0,360,40):leaf(sin(rad(a))*.12,.2,cos(rad(a))*.12,.5,.2,a,-32,pick('#4a9a3a','#5cac44'),.7)
        pr=[(.05,0),(.16,.06),(.3,.24),(.335,.42),(.29,.66),(.225,.86),(.235,.98),(.3,1.08)];lathe(0,.2,0,pr,'glaze','#b8d04a',32,grad='#c8302c',hard=60)
        lathe(0,.2,0,[(.3,1.08),(.24,1.0),(.2,.9),(0,.86)],'wet','#5a1420',28);tor(0,1.28,0,.31,.045,'glaze','#d8203a',n=36,m=10)
        for k in range(22):a=tau*k/22;tor(sin(a)*.31,1.28,cos(a)*.31,.047,.008,'glaze','#ffd0a0',rx=90,ry=math.degrees(a)+90,n=8,m=4)
        cyl(0,1.12,0,.215,.02,'syrup','#c8d83a',n=20);tor(.05,1.19,.02,.09,.045,'glaze','#f48ab8',rx=35,rz=20,n=16,m=8)
        for k in range(9):
            a=tau*k/9+.2;tube([(sin(a+.12*sin(i*1.3+k))*(r+.004),.2+y,cos(a+.12*sin(i*1.3+k))*(r+.004)) for i,(r,y) in enumerate(pr[1:])],.008,'glaze','#a01c30',5,sm=2)
        for s in(-1,1):grid(lambda u,v:(s*(.02+.06*v),.42+u*.75,(.33-.06*abs(u-.4)*2)+.07*v),10,3,'glaze','#8ab03a',both=True)
        # the lid, held up like an umbrella
        tube([(0,1.25,-.3),(0,1.45,-.38),(0,1.6,-.3)],.035,'glaze','#b8d04a',8,sm=3);grid(lambda u,v:((u-.5)*.85*sin(pi*min(1,v*.85+.12))**.7,1.6+.2*sin(v*2.2)-.5*(u-.5)**2,-.34+.68*v),11,9,'glaze','#d8483a',flip=True,both=True)
        for k in(-2,-1,0,1,2):tube([(k*.02,1.605,-.3),(k*.09,1.8-.02*abs(k),.02),(k*.08,1.77-.03*abs(k),.28)],.009,'glaze','#ffd890',5,sm=3)
    for s in(-1,1):
        for i in range(9):leaf(s*(.5+.08*i%.4),.6,-.3+.012*i,rnd(.75,1.1),rnd(.3,.42),s*(28+i*11)+(0 if i%2 else 25*s),-rnd(60,82),pick('#2f7a34','#3f9440','#27683a','#58a848'),rnd(.45,.75),n=7)
        with T(s*.92,.62,.16):
            lathe(0,0,0,[(0,0),(.1,0),(.13,.13),(.145,.13),(.145,.17),(.12,.17),(0,.15)],'clay','#c8683c',18)
            if s<0:
                for k in range(3):
                    with T(-.1+.1*k,.15,.02*k,0,8,(1-k)*14):tube([(0,0,0),(0,.14,0)],.012,'leaf','#5a9a3a',6);lathe(0,.12,0,[(.02,0),(.06,.07),(.045,.17),(.065,.2)],'glaze','#b8d04a',14,grad='#d8402c');tor(0,.32,0,.063,.012,'glaze','#d8203a',n=14,m=6);cyl(0,.29,0,.055,.01,'syrup','#4a1420',n=12);leaf(0,.3,-.05,.16,.12,0,-60,'#d8483a',.9)
    # the brass watering can
    with T(.92,.62,.22,150,s=1.15):
        cyl(0,0,0,.17,.27,'brass',BR,r2=.15,n=28);tor(0,.26,0,.15,.014,'brass','#f0c860',n=26,m=6);tor(0,.03,0,.172,.012,'brass','#f0c860',n=26,m=6)
        tube([(-.14,.06,0),(-.3,.16,0),(-.4,.36,0)],[.04,.022],'brass',BR,10,sm=4);cyl(-.4,.35,0,.03,.07,'brass','#f0c860',r2=.07,rz=35,n=16);tube([(.12,.25,0),(.3,.33,0),(.32,.14,0),(.17,.06,0)],.018,'brass',BR,8,sm=5);tube([(-.12,.27,0),(-.08,.4,0),(.08,.4,0),(.12,.27,0)],.016,'brass',BR,8,sm=5)
    for i,(x,t) in enumerate(((-.42,'BASIL'),(.42,'MINT'))):
        box(x,.62,.32,.26,.1,.14,'clay','#c8683c',.015);[leaf(x+rnd(-.09,.09),.7,.32+rnd(-.03,.03),.13,.07,rnd(0,360),-rnd(40,80),pick('#58b040','#74c850')) for k in range(16)];ext(x,.79,.4,[(-.09,0),(.09,0),(.09,.07),(-.09,.07)],.01,'paint','#fdf8ea',rx=-14);txt(t,x,.803,.41,.038,'paint','#2f6a3a',.006,'crumb-bold',rx=-14);box(x,.68,.39,.02,.13,.008,'pine',OK,.003,rx=-14)
    for i in range(5):sph(-.2+.13*i,.635,.36+.02*(i%2),.022,'glaze','#e8402c',n=8)
@fit(s=.93,z=-.2)
def L_lighthouse():
    # a great lamp: brass cage, stacked rings of glass, and a gull waiting for chips
    for i,(r,h,c) in enumerate(((.78,.12,'#2f5a7a'),(.68,.1,'#f4efe2'),(.56,.34,'#c8342c'),(.62,.07,'#f4efe2'))):cyl(0,[0,.12,.22,.56][i],-.08,r,h,'iron' if i<1 else 'gloss',c,n=16 if i<3 else 40,b=.015)
    for k in range(-3,4):
        a=rad(k*24);sph(sin(a)*.7,.17,-.08+cos(a)*.7,.024,'brass',BR,n=8)
        with T(sin(a)*.555,.27,-.08+cos(a)*.555,k*24):ext(0,0,0,arch(.13,.24,8),.03,'gloss','#f4efe2',.008) if k else (ext(0,0,0,rrect(.34,.17,.03),.03,'brass',BR,.008) if False else None)
    ext(0,.4,.51,rrect(.46,.19,.04),.03,'brass',BR,.008);txt('DO NOT',0,.415,.525,.055,'paint','#4a2a14',.01);txt('LICK',0,.335,.525,.055,'paint','#4a2a14',.01)
    with T(0,.63,-.08):
        cyl(0,0,0,.5,.05,'brass',BR,n=40)
        # glass: prisms above and below, a bull's eye in the middle
        for j in range(17):
            t=(j-8)/8;r=.47-.17*abs(t)**2.2;y=.62+t*.52
            if abs(j-8)<3:continue
            lathe(0,y,0,[(r-.045,-.02),(r,-.012),(r+.012,.006),(r-.04,.024)],'ice','#c8f0ec' if j%2 else '#e4fbf4',40,hard=20)
        lathe(0,.42,0,[(.44,0),(.47,.02),(.475,.38),(.44,.4)],'glass','#e0fff8',36)
        for a in(-62,0,62):
            with T(0,.62,0,a):
                for q,rr in enumerate((.19,.155,.118,.08)):tor(0,0,.455+.012*q,rr,.017,'ice',['#d8fff4','#bfeee8'][q%2],rx=90,n=26,m=7)
                sph(0,0,.49,.062,'emit','#fff0b0',sz=.5,n=16);tor(0,0,.455,.215,.014,'brass',BR,rx=90,n=32,m=8)
        sph(0,.62,0,.17,'emit','#ffd870',sy=1.35,n=18);cyl(0,.05,0,.08,.34,'brass',BR,n=16)
        for k in range(8):a=tau*(k+.5)/8;tube([(sin(a)*.32,.05,cos(a)*.32),(sin(a)*.46,.3,cos(a)*.46),(sin(a)*.5,.62,cos(a)*.5),(sin(a)*.46,.94,cos(a)*.46),(sin(a)*.32,1.2,cos(a)*.32)],.016,'brass',BR,8,sm=3)
        for y,r in((.3,.475),(.94,.475)):tor(0,y,0,r,.016,'brass',BR,n=44,m=8)
        lathe(0,1.17,0,[(.52,0),(.54,.03),(.5,.06),(.42,.16),(.26,.29),(.13,.35)],'copper','#4aa890',40);cyl(0,1.5,0,.11,.08,'brass',BR,n=20);sph(0,1.63,0,.085,'brass',BR,n=16);cyl(0,1.7,0,.012,.18,'brass',BR,n=8)
        for k in range(12):a=tau*k/12;tube([(sin(a)*.515,1.235,cos(a)*.515),(sin(a)*.43,1.34,cos(a)*.43),(sin(a)*.15,1.52,cos(a)*.15)],.011,'copper','#5cc0a4',5)
    # rail
    for k in range(-5,6):a=rad(k*21);cyl(sin(a)*.74,.22,-.08+cos(a)*.74,.012,.0+.001,'brass',BR,n=6) if False else None
    # clockwork that turns it
    with T(-.98,0,.05):
        box(0,0,0,.42,.9,.4,'oak',DW,.02);box(0,.9,0,.48,.04,.46,'oak',OK,.012);cyl(0,.5,.2,.16,.02,'brass',BR,rx=90,n=26);cyl(0,.5,.222,.135,.008,'paper','#f8f0dc',rx=90,n=26);txt('CHIPS',0,.55,.233,.034,'paint','#a83020',.005,'crumb-bold');txt('SOUP',0,.42,.233,.034,'paint','#2a5a7a',.005,'crumb-bold');box(.03,.49,.236,.1,.016,.008,'paint','#1c1412',.003,rz=35)
        gear(0,1.16,-.02,.2,14,.05,'brass',BR,'#b88828',3,.035);gear(.22,1.0,.08,.09,9,.04,'copper',CU,'#a85a30',2,.025);tube([(.22,1.0,.1),(.22,1.0,.22),(.32,1.0,.22),(.32,1.0,.3)],.014,'iron',IR,7);sph(.32,1.0,.32,.03,'gloss',RD,n=10)
        tube([(.2,1.16,-.02),(.45,1.0,-.05),(.55,.85,-.05)],.012,'brass',BR,6)
    with T(1.0,0,.08):
        barrel(0,0,0,.24,.5,'#a87444');
        for i in range(7):
            a=i*51
            with T(.1*sin(rad(a)),.5,.1*cos(rad(a)),a,-30+i*5,0):blob(0,.08,0,.07,'glaze',pick('#6aa8c8','#88c0d8','#e88a6a'),sx=.6,sy=1.5,amp=.02,n=12);ext(0,.2,0,[(0,-.03),(.07,.08),(0,.05),(-.07,.08)],.015,'glaze','#5a90b0',.004,back=True)
        for i in range(5):tor(.02*i-.05,.02+.035*i,.28,.16-.012*i,.022,'fabric',pick('#d8b878','#c8a868'),n=26,m=7) if i<4 else None
    # the gull
    with T(.42,.71,.34,-30):
        sph(0,.14,0,.1,'fabric','#fdfbf4',sx=.85,sy=.8,sz=1.35,n=16);sph(0,.27,.1,.065,'fabric','#fdfbf4',n=14);cyl(0,.26,.15,.02,.07,'gloss','#f0a030',r2=.006,rx=95,n=8);eyes(0,.285,.15,.034,.011)
        for s in(-1,1):sph(s*.08,.155,-.03,.09,'fabric','#9aa6b4',sx=.25,sy=.55,sz=1.3,n=12);cyl(s*.035,-.07,0,.008,.14,'gloss','#f0a030',n=6)
        [box((k-1.5)*.02,.25,.2,.012,.012,.08,'food','#f0c850',.003,ry=k*20) for k in range(3)]
@fit(s=.86,z=-.1)
def L_treebakery():
    # an old tree who has swallowed an oven and is pleased about it
    lathe(0,0,-.1,[(.74,0),(.6,.08),(.52,.28),(.5,.7),(.52,1.2),(.6,1.6),(.52,1.75),(0,1.8)],'bark','#8a6242',34,wob=.09,hard=70)
    for a,l in((-80,.62),(-45,.55),(0,.0),(45,.55),(80,.62),(-20,.45),(22,.42)):
        if l:tube([(sin(rad(a))*.42,.3,-.1+cos(rad(a))*.4),(sin(rad(a))*.62,.1,-.1+cos(rad(a))*.52),(sin(rad(a))*(.62+l),.01,-.1+cos(rad(a))*.62)],[.17,.1,.03],'bark',pick('#7a5638','#8a6242'),9,sm=4)
    # mouth
    ext(0,.42,.36,arch(.78,.62),.2,'brick','#5a2c20',.02);ext(0,.47,.42,arch(.6,.5),.1,'emit','#ff8a34')
    n=13
    for i in range(n+1):
        a=pi*i/n
        with T(cos(a)*.37,.68+sin(a)*.37,.46,0,0,math.degrees(a)-90):box(0,-.055,0,.095,.12,.16,'brick',pick('#c06a48','#b05a3c','#cc7c54'),.012)
    for s in(-1,1):[box(s*.37,.42+k*.088,.46,.12,.08,.16,'brick',pick('#c06a48','#b05a3c'),.012) for k in range(3)]
    for i in range(6):cyl(-.2+i*.08,.47,.46,.03,.1+.13*lm.R.random(),'emit',pick('#ffb040','#ffd070'),r2=.004,n=7)
    # tongue: a baking tray
    grid(lambda u,v:((u-.5)*(.5-.08*v**3),.44-.26*v**2.2+.02*cos((u-.5)*6),.4+.32*v),9,9,'fabric','#d8504a',both=True,flip=True)
    for i in range(3):loaf(-.15+i*.15,.415-.05*(i==1),.56,.075,pick('#d08a40','#c87a34'),.8,90,2)
    # eyes: two little oven windows, moss eyebrows, a knot for a nose
    for s in(-1,1):
        cyl(s*.24,1.3,.36,.13,.07,'brass',BR,rx=90,n=26);cyl(s*.24,1.3,.42,.105,.016,'emit','#ffd488',rx=90,n=22);sph(s*.24-.02,1.285,.44,.048,'gloss','#241410',sz=.5,n=12);sph(s*.24-.035,1.31,.462,.015,'gloss','#ffffff',n=6)
        for k in range(6):blob(s*(.1+k*.055),1.45+.07*sin(k*.62),.42-.012*k,.062,'moss',pick('#6a9a34','#7cae40','#588a2c'),amp=.35,f=4,n=10,seed=k)
        sph(s*.4,1.12,.34,.075,'food','#e88a6a',sz=.45,n=12)
    tube([(0,1.18,.38),(0,1.2,.5),(.05,1.16,.58)],[.09,.07,.06],'bark','#9a7050',10,sm=3);tor(.055,1.158,.585,.035,.012,'bark','#6a482e',rx=80,n=12,m=5)
    # branches
    B=[[(-.35,1.55,-.1),(-.75,1.75,0),(-1.15,1.72,.1),(-1.38,1.9,.1)],[(.35,1.55,-.1),(.75,1.7,.05),(1.1,1.9,.05),(1.35,1.85,.12)],[(-.1,1.7,-.15),(-.35,2.05,-.15),(-.55,2.3,-.1)],[(.15,1.7,-.15),(.4,2.05,-.2),(.7,2.25,-.1)]]
    for b in B:tube(b,[.15,.09,.045],'bark','#7a5638',9,sm=4)
    for x,y,z,r in((-1.28,2.0,0,.26),(-.62,2.24,-.12,.34),(0,2.2,-.2,.4),(.68,2.26,-.12,.33),(1.3,2.02,.02,.26),(-.95,1.98,-.18,.26),(1.0,2.08,-.18,.26)):
        blob(x,y,z,r,'moss',pick('#5a8a34','#6a9a3c','#4c7c30'),sy=.72,amp=.35,f=3,n=18,seed=int(x*10))
        for k in range(20):a=rnd(0,360);e=rnd(-5,80);leaf(x+sin(rad(a))*cos(rad(e))*r*.9,y+sin(rad(e))*r*.66,z+cos(rad(a))*cos(rad(e))*r*.85,.19,.12,a,-e*.6,pick('#74b03c','#8cc44c','#5a9a38','#e8a838'),.6)
    # fruit of the tree
    def hung(x,y,z,k,c):
        tube([(x,y+.2,z),(x,y,z)],.008,'fabric','#f0e4c8',5)
        if k==0:
            with T(x,y-.12,z,20,0,80):loaf(0,-.05,0,.085,c,1.6)
        elif k==1:
            tube([(x+q[0],y-.1+q[1],z+q[2]) for q in((-.05,.1,.0),(.1,.02,0),(.08,-.09,.0),(0,-.02,.03),(-.08,-.09,0),(-.1,.02,0),(.05,.1,.0))],.026,'bread',c,8,sm=5)
        else:tor(x,y-.1,z,.075,.042,'bread',c,rx=90,n=18,m=9)
    for i,(x,y,z) in enumerate(((-1.3,1.62,.14),(-1.0,1.52,.14),(-.7,1.5,.18),(.72,1.45,.18),(1.02,1.6,.16),(1.3,1.58,.16))):hung(x,y,z,i%3,['#c87a34','#a85a28','#d89448'][i%3])
    # a shelf of the day's bread and a basket
    with T(1.1,0,.2):
        lathe(0,0,0,[(0,0),(.22,0),(.27,.26),(.29,.26),(.29,.3),(.25,.3),(.2,.05)],'straw','#c89a54',22)
        for i in range(6):
            with T(.12*sin(i*1.1),.2,.12*cos(i*1.1),i*63,16,0):blob(0,.2,0,.055,'bread',pick('#d09048','#bc7432'),sy=4,amp=.03,n=12,seed=i)
    with T(-1.08,0,.22):
        cyl(0,0,0,.2,.34,'bark','#8a6242',n=18);cyl(0,.335,0,.185,.012,'pine','#e0b880',n=18);loaf(0,.35,0,.14,'#b8682c',1.05,20,3)
        box(-.02,.5,.0,.001,.001,.001,'pine',OK) if False else None
    ext(-.0,.2,.6,rrect(.52,.17,.04),.03,'pine','#d8a868',.008,rx=-12);txt('FRESH',0,.165,.625,.075,'paint','#5a2c18',.01,rx=-12);[cyl(s*.2,0,.58,.016,.16,'pine',WD,n=8) for s in(-1,1)]
def L_windmill():
    # two millstones under a great face wheel, with flour everywhere
    for s in(-1,1):box(s*1.22,0,-.36,.16,2.25,.16,'oak',DW,.02);box(s*.98,1.72,-.36,.1,.62,.1,'oak',DW,.015,rz=s*42)
    box(0,2.18,-.36,2.8,.17,.18,'oak',DW,.02);box(0,.0,-.05,2.5,.1,.84,'oak','#7a4c2c',.015)
    with T(-.42,1.28,-.28):
        gear(0,0,0,.84,30,.12,'oak','#b87840','#6e4426',3,.1,8);tor(0,0,.07,.7,.022,'iron',IR,rx=90,n=44,m=6);cyl(0,0,-.1,.09,.5,'oak',DW,rx=90,n=8);tor(0,0,.3,.09,.018,'iron',IR,rx=90,n=16,m=6)
        for k in range(12):a=tau*k/12;sph(sin(a)*.73,cos(a)*.73,.07,.02,'iron',IR,n=6)
    # lantern pinion on the upright shaft
    with T(.62,0,-.05):
        cyl(0,.9,0,.06,1.3,'oak','#6e4426',n=8);cyl(0,1.52,0,.2,.05,'oak',OK,n=22);cyl(0,1.86,0,.2,.05,'oak',OK,n=22);[cyl(sin(tau*k/9)*.16,1.55,cos(tau*k/9)*.16,.02,.33,'oak','#8a5a34',n=8) for k in range(9)];cyl(0,2.1,0,.09,.06,'iron',IR,n=16)
    # stones
    with T(.3,0,.02):
        cyl(0,.1,0,.6,.28,'oak','#8a5a34',n=16);[cyl(0,y,0,.608,.035,'iron',IR,n=32,cap=False) for y in(.14,.3)]
        cyl(0,.38,0,.58,.17,'stone','#c0b6a4',n=44,b=.02)
        with T(0,.575,0,0,0,3):
            cyl(0,0,0,.56,.2,'stone','#d2c8b6',n=44,b=.025);tor(0,.1,0,.562,.02,'iron',IR,n=48,m=6);cyl(0,.196,0,.13,.012,'paint','#4a3c30',n=22)
            for k in range(12):
                with T(0,.2,0,k*30):box(0,-.004,.34,.02,.01,.36,'stone','#8a8070',.003,ry=16)
            box(0,.2,0,.34,.03,.07,'iron',IR,.008)
        tor(0,.565,0,.55,.03,'snow','#fffaf0',n=40,m=6)
        # hopper
        for s in(-1,1):box(s*.46,.78,.02,.05,.68,.05,'oak',DW,.01);box(s*.46,.78,-.3,.05,.68,.05,'oak',DW,.01)
        H=[(-.42,1.72),(.42,1.72)]
        for a in range(4):
            with T(0,0,-.13,a*90):grid(lambda u,v:((u-.5)*(.16+.66*v),1.02+.44*v,.07+.31*v),4,4,'pine','#c89458');grid(lambda u,v:((u-.5)*(.14+.64*v),1.03+.44*v,.055+.31*v),4,4,'pine','#a87444',flip=True);box(0,1.45,.38,.84,.05,.04,'pine','#d8a868',.01);box(0,1.22,.235,.5,.04,.03,'pine','#a87444',.006,rx=35)
        blob(0,1.42,-.13,.33,'food','#e0b050',sy=.35,amp=.12,f=6,n=20);[blob(rnd(-.2,.2),1.5+rnd(0,.03),-.13+rnd(-.2,.2),.018,'food','#f0c868',sx=.6,sz=1.5,n=6,amp=0,ry=rnd(0,180)) for k in range(24)]
        tube([(0,1.02,-.1),(0,.9,.0),(0,.79,.0)],.05,'oak',WD,8);tube([(0,.98,-.05),(0,.78,0)],.022,'food','#e8c060',6)
        # flour spout to the sack
        with T(-.5,.4,.32,-40,38):box(0,0,0,.17,.03,.36,'pine','#d8a868',.008);[box(s*.08,.02,0,.02,.09,.36,'pine','#d8a868',.006) for s in(-1,1)];blob(0,.03,0,.07,'snow','#fffaf0',sy=.4,sz=2.3,n=12)
    def sack(x,z,r,h,open_=False,t=None,ry=0):
        with T(x,.1,z,ry):
            blob(0,h*.45,0,r,'fabric','#e4d2a8',sy=h/r*.52,amp=.08,n=20,seed=int(x*9),flat=-h/r*.45)
            if open_:lathe(0,h*.8,0,[(r*.72,0),(r*.86,.08),(r*.92,.11),(r*.84,.1),(r*.66,.03)],'fabric','#e4d2a8',20,wob=.05);blob(0,h*.9,0,r*.72,'snow','#fffaf0',sy=.5,n=16)
            else:lathe(0,h*.93,0,[(r*.3,0),(r*.16,.05),(r*.36,.15),(r*.2,.14)],'fabric','#e4d2a8',14,wob=.1);tor(0,h*.93+.05,0,r*.17,.012,'fabric','#a86a34',n=12,m=5)
            if t:ext(0,h*.5,r*1.03,rrect(r*1.4,.15,.03),.07,'paper','#fffaf0',.008);txt(t,0,h*.5-.035,r*1.03+.04,.07,'paint','#a83020',.012,'crumb-bold')
    sack(-.33,.38,.2,.34,True);sack(-.86,.2,.27,.56,False,'FLOUR',12);sack(1.08,.18,.25,.5,False,'OATS',-14)
    for i in range(12):blob(rnd(-.9,1.1),.1,rnd(.3,.46),rnd(.04,.1),'snow','#fffaf0',sy=.3,n=10,seed=i)
    with T(-1.02,1.5,.05):pass
    # a mouse on the stone, in flour
    with T(.66,.78,.2,30):sph(0,.07,0,.08,'fabric','#f4ece0',sz=1.2,n=14);sph(0,.12,.1,.055,'fabric','#f4ece0',n=12);[cyl(s*.045,.16,.085,.035,.012,'fabric','#f0a8a8',rx=80,n=12) for s in(-1,1)];eyes(0,.13,.145,.025,.009);sph(0,.11,.155,.012,'gloss','#e87088',n=6);tube([(0,.04,-.09),(.05,.03,-.18),(.14,.04,-.2)],.009,'fabric','#f0a8a8',5,sm=3)
def scallop(x,y,z,r,col='#f8b0a0',rx=0,ry=0,rz=0):
    with T(x,y,z,ry,rx,rz):
        for k in range(-3,4):a=k*22;tube([(0,-r*.55,.01),(sin(rad(a))*r*.6,-r*.5+cos(rad(a))*r*.75,.05*r/.1),(sin(rad(a))*r*(1-.08*abs(k)),-r*.5+cos(rad(a))*r*1.35,.01)],[.01,r*.2,r*.17],'gloss',col if k%2 else '#fff0e4',7,sm=2)
        ext(0,-r*.55,0,[(-r*.4,-r*.1),(r*.4,-r*.1),(r*.25,r*.2),(-r*.25,r*.2)],.03,'gloss',col,.006)
def L_beach():
    # a sandcastle with shell windows, biscuit door and an ice-cream spire
    S='#ecca88';S2='#e0b870'
    blob(0,.06,-.02,1.32,'sandst',S,sy=.17,sz=.42,amp=.12,f=2,n=36,flat=-.05)
    def tower(x,z,r,h,y=.12,roof=None,n=22):
        lathe(x,y,z,[(r*1.12,0),(r,.08),(r*.94,h-.12),(r*1.12,h-.06),(r*1.14,h),(0,h)],'sandst',S,n,wob=.015)
        k=max(6,int(r*30))
        for i in range(k):a=tau*i/k;box(x+sin(a)*r*1.02,y+h-.01,z+cos(a)*r*1.02,r*.34,.085,r*.22,'sandst',S2,.012,ry=math.degrees(a))
        for j in range(int(h/.16)):
            a=j*2.1-1;box(x+sin(a)*r*.93,y+.1+j*.14,z+cos(a)*r*.93,.12,.05,.05,'sandst','#d8ac64',.012,ry=math.degrees(a))
    box(0,.1,-.12,1.5,.62,.42,'sandst',S,.05)
    for i in range(9):box(-.64+i*.16,.71,.06,.09,.09,.09,'sandst',S2,.015)
    tower(-.78,.08,.25,.86);tower(.78,.08,.25,.86);tower(0,-.16,.36,1.28);tower(-.4,-.28,.17,1.45);tower(.4,-.28,.17,1.32)
    # spire: a cone and two scoops upside down
    lathe(0,1.4,-.16,[(.34,0),(.3,.1),(.02,.66),(0,.66)],'bread','#d89a50',26);[tube([(sin(a+t*1.6*s)*(.335-.31*t),1.42+.62*t,-.16+cos(a+t*1.6*s)*(.335-.31*t)) for t in [i/8 for i in range(9)]],.008,'bread','#b87434',5) for s in(-1,1) for a in [k*tau/8 for k in range(8)]]
    lathe(0,1.33,-.16,[(.3,0),(.4,.05),(.42,.12),(.34,.17)],'cream','#f8b4cc',26,wob=.06);[tube([(sin(a)*.38,1.42,-.16+cos(a)*.38),(sin(a)*.42,1.36,-.16+cos(a)*.42),(sin(a)*.41,1.28-.05*(k%3),-.16+cos(a)*.41)],[.05,.04,.03],'cream','#f8b4cc',7,sm=2) for k,a in enumerate([-1.6+i*.4 for i in range(9)])]
    sph(0,2.08,-.16,.06,'glaze','#d82848',n=12)
    def flag(x,y,z,h,c,l=.3):
        cyl(x,y,z,.012,h,'pine','#d8a868',n=6);grid(lambda u,v:(x+.01+l*u,y+h-.02-.17*(1-v)*(1-u*.9)-.085*u,z+.035*sin(u*6)),9,4,'fabric',c,both=True)
    flag(-.4,1.55,-.28,.62,'#2f9ad0');flag(.4,1.42,-.28,.62,'#f0b030');flag(-.78,.96,.08,.5,'#e8483a',.24);flag(.78,.96,.08,.5,'#3aa86a',.24)
    scallop(-.78,.66,.32,.11);scallop(.78,.66,.32,.11,'#b8a0e0');scallop(0,.95,.21,.16,'#f8a890');scallop(-.4,1.22,-.11,.08,'#80c8d0');scallop(.4,1.12,-.11,.08,'#80c8d0')
    ext(0,.12,.2,arch(.42,.5),.1,'sandst','#d8ac64',.02);ext(0,.12,.24,arch(.32,.43),.05,'food','#6a3c22',.015);[box(k*.1,.14,.268,.012,.34,.01,'food','#8a5230',.003) for k in(-1,0,1)];sph(.1,.32,.28,.02,'gloss','#e84a5a',n=8)
    for i in range(4):box(0,.13-.012*i,.3+i*.055,.32,.02,.045,'pine',pick('#d8a868','#c08a50'),.006)
    tube([(-.95,.13,.42),(-.5,.12,.38),(-.2,.11,.36)],.045,'water','#5ac0d8',7,sm=4);tube([(.95,.13,.42),(.5,.12,.38),(.2,.11,.36)],.045,'water','#5ac0d8',7,sm=4)
    # bucket, spade, starfish, crab, ball
    with T(1.12,.13,.24,-20,0,-6):
        lathe(0,0,0,[(0,0),(.17,0),(.23,.34),(.25,.34),(.25,.38),(.22,.38),(.2,.3),(0,.3)],'plastic','#e8402c',26);blob(0,.33,0,.2,'sandst',S,sy=.45,n=16);tube([(-.24,.35,0),(-.22,.52,.1),(0,.6,.14),(.22,.52,.1),(.24,.35,0)],.013,'plastic','#f8d040',7,sm=4);ext(0,.19,.205,reg(5,.09,90,.045),.02,'plastic','#f8d040',.006,rx=-9)
        [cyl(sin(tau*k/8)*.17,.3,cos(tau*k/8)*.17,.001,.001,'plastic','#ffffff') for k in range(0)]
    with T(-1.18,.14,.16,18,8,10):cyl(0,.24,0,.022,.6,'pine','#d8a868',n=10);tube([(-.08,.84,0),(.08,.84,0)],.024,'plastic','#2f9ad0',9);ext(0,.05,0,[(-.11,.24),(-.12,.02),(0,-.08),(.12,.02),(.11,.24)],.025,'plastic','#2f9ad0',.01,back=True)
    ext(-.62,.2,.42,[(p[0],p[1]) for p in reg(5,.13,100,.055)],.035,'food','#f08a4a',.014,rx=-62);[sph(-.62+.05*sin(k*1.256),.222,.42-.05*cos(k*1.256)*.9,.011,'food','#ffd0a0',n=6) for k in range(5)]
    with T(.45,.13,.44):
        sph(0,.05,0,.085,'gloss','#e8402c',sy=.6,n=14);[tube([(s*.06,.05,0),(s*.13,.08,.02*k),(s*.15,.01,.035*k)],.01,'gloss','#d83424',5) for s in(-1,1) for k in(-1,0,1)];[(tube([(s*.05,.06,.05),(s*.13,.1,.08)],.013,'gloss','#d83424',5),sph(s*.14,.13,.08,.035,'gloss','#e8402c',sx=.8,n=10)) for s in(-1,1)];eyes(0,.13,.04,.03,.017);[cyl(s*.03,.08,.03,.006,.05,'gloss','#e8402c',n=5) for s in(-1,1)]
    for i in range(14):x=rnd(-1.2,1.2);sph(x,.12,.36+rnd(0,.1)-abs(x)*.05,.02,'gloss',pick('#fff4ea','#f8c0b0','#c8b0e8'),sy=.6,n=6)
def L_camp():
    # a teardrop trailer, its little kitchen open for breakfast
    TE='#2fa098';C='#f8f0dc'
    P=[(-1.16,.36),(-1.24,.62),(-1.2,.9),(-1.06,1.16),(-.82,1.35),(-.5,1.46),(-.15,1.5),(.2,1.47),(.42,1.42),(.42,.3),(-1.08,.3)]
    ext(-.1,0,-.12,P[::-1],.78,'gloss',C,.05);ext(-.1,.0,-.12,[(.43,.29),(.43,.72),(-.3,.72),(-1.24,.66),(-1.255,.6),(-1.16,.34),(-1.08,.29)],.81,'gloss',TE,.05)
    tube([(-1.35,.655,.3),(-.4,.725,.3),(.32,.725,.3)],.02,'chrome','#f0f2f4',8)
    # galley: counter, shelves, stove
    X=.76
    box(X,.3,-.12,.84,.44,.76,'gloss',TE,.03);box(X+.01,.74,-.12,.9,.05,.8,'oak','#d8a060',.012);box(.36,.79,-.12,.05,.64,.74,'oak','#c88a50',.01)
    ext(X-.0,.79,-.47,[(-.4,0),(.42,0),(.36,.2),(.1,.5),(-.4,.64)],.05,'gloss',C,.01)
    for y,w in((1.02,.5),(1.24,.3)):box(.38+w/2,y,-.28,w,.025,.32,'oak','#c88a50',.006)
    for i in range(3):cup(.5+i*.14,1.045,-.2,.04,['#e8584a','#f8f4ea','#f0b840'][i])
    for i in range(2):cyl(.47+i*.13,1.265,-.24,.045,.12,'gloss',['#f0b840','#e8584a'][i],n=14);cyl(.47+i*.13,1.385,-.24,.047,.015,'pine',OK,n=14)
    for k in range(3):box(X-.27+k*.27,.36,.27,.24,.32,.02,'oak','#e0aa68',.012);sph(X-.27+k*.27,.62,.29,.018,'brass',BR,n=8)
    with T(.62,.79,.0):box(0,0,0,.34,.06,.3,'steel',ST,.012);tor(0,.065,0,.08,.01,'iron',IR,n=16,m=5);cyl(0,.075,0,.13,.035,'iron','#2c2e36',r2=.15,n=22);[(blob(-.05+k*.1,.112,.02*k,.05,'cream','#fffaf0',sy=.2,n=10,seed=k),sph(-.05+k*.1,.122,.02*k,.02,'glaze','#f8b020',n=8,sy=.7)) for k in(0,1)];tube([(.1,.1,.08),(.24,.12,.22)],.014,'iron','#2c2e36',6)
    lathe(1.02,.79,-.16,[(0,0),(.1,0),(.11,.03),(.075,.17),(.055,.19),(0,.21)],'gloss','#3a78c0',18);tube([(1.11,.82,-.16),(1.17,.92,-.16),(1.09,.95,-.16)],.013,'gloss','#3a78c0',6,sm=4);[sph(1.02+.09*sin(k),.86,-.16+.09*cos(k),.01,'gloss','#ffffff',n=5) for k in range(7)]
    loaf(.93,.79,.14,.08,'#c8803a',1.3,-10,2)
    # the open hatch
    hp=[(.32,1.42),(.55,1.6),(.85,1.72),(1.15,1.74),(1.4,1.66)]
    import numpy as _n
    def hat(o):
        def f(u,v):
            t=u*(len(hp)-1);i=min(int(t),len(hp)-2);q=t-i;return(hp[i][0]*(1-q)+hp[i+1][0]*q,hp[i][1]*(1-q)+hp[i+1][1]*q+o,.29-.82*v)
        return f
    grid(hat(.03),13,5,'gloss',C);grid(hat(0),13,5,'gloss',TE,flip=True);[tube([(a,b+.015,z) for a,b in hp],.02,'chrome','#f0f2f4',7,sm=3) for z in(.29,-.53)];tube([(1.4,1.675,.29),(1.4,1.675,-.53)],.02,'chrome','#f0f2f4',7)
    tube([(.42,1.2,.27),(1.05,1.72,.27)],.01,'steel',ST,6)
    for i in range(3):tube([(.72+i*.14,1.67+.02*i,.1),(.72+i*.14,1.6,.1)],.004,'steel',ST,4);[box(.72+i*.14,1.42,.1,.016,.18,.012,'oak',OK,.004),sph(.72+i*.14,1.41,.1,.035,'steel',ST,sz=.4,n=10)] if i%2 else [box(.72+i*.14,1.46,.1,.014,.15,.01,'steel',ST,.004),box(.72+i*.14,1.38,.1,.07,.09,.008,'steel',ST,.004)]
    # door, window, wheel, hitch
    ext(-.52,.42,.27,[(-.24,0),(.26,0),(.26,.78),(.18,.88),(-.1,.88),(-.24,.72)],.03,'gloss','#fffaf0',.012);cyl(-.5,1.05,.28,.15,.03,'chrome','#f0f2f4',rx=90,n=28);cyl(-.5,1.05,.305,.12,.012,'emit','#ffd890',rx=90,n=24);box(-.5,.94,.32,.02,.22,.01,'chrome','#f0f2f4',.003);box(-.5,1.04,.32,.23,.02,.01,'chrome','#f0f2f4',.003);tube([(-.32,.8,.29),(-.3,.8,.34),(-.3,.68,.34),(-.32,.68,.29)],.011,'chrome','#f0f2f4',6)
    cyl(-1.02,.98,.26,.1,.03,'chrome','#f0f2f4',rx=90,n=22);cyl(-1.02,.98,.282,.08,.012,'emit','#ffd890',rx=90,n=20)
    with T(-.02,.26,.22):
        cyl(0,0,-.02,.25,.16,'rubber','#26262c',rx=90,n=32,b=.03);cyl(0,0,.135,.15,.02,'gloss',C,rx=90,n=24);cyl(0,0,.15,.09,.03,'chrome','#f0f2f4',rx=90,n=20);tube(arcp(0,.02,.13,.3,-12,192,18),.045,'gloss',TE,8);grid(lambda u,v:(.3*cos(pi*(1-u)*1.05-.08),.02+.3*sin(pi*(1-u)*1.05-.08),-.04+.17*v),14,3,'gloss',TE,flip=False)
    tube([(-1.2,.3,-.12),(-1.42,.28,-.12)],.035,'iron',IR,8);sph(-1.44,.29,-.12,.05,'chrome','#f0f2f4',n=12);cyl(-1.32,0,-.12,.018,.3,'iron',IR,n=8)
    box(1.05,0,.1,.05,.3,.05,'iron',IR,.01)
    # lights, roof bits
    cyl(-1.42,0,-.3,.022,2.3,'pine',WD,n=8);cyl(1.42,0,.36,.022,2.2,'pine',WD,n=8);lights(-1.42,2.28,0,2.12,-.05,.16,9);lights(0,2.12,1.42,2.18,.1,.14,9);tube([(0,1.5,-.0),(0,2.12,.02)],.014,'pine',WD,6)
    box(-.75,1.42,-.12,.4,.05,.3,'chrome','#e8ecf0',.02);tube([(-.35,1.5,-.2),(-.35,1.72,-.2)],.035,'steel',ST,10);cyl(-.35,1.72,-.2,.06,.03,'steel',ST,n=14)
    # campfire pot
    with T(-1.02,0,.38):
        [tube([(sin(k*1.3)*.17,.02,cos(k*1.3)*.1),(-sin(k*1.3)*.05,.13,0)],.032,'bark','#8a6242',7) for k in range(5)];[cyl(rnd(-.06,.06),.06,rnd(-.04,.05),.045,rnd(.13,.24),'emit',pick('#ff8a2a','#ffc050'),r2=.004,n=7) for k in range(6)];[blob(sin(k*.7)*.22,.03,cos(k*.7)*.14,.055,'stone','#a8a094',amp=.15,n=8,seed=k) for k in range(9)]
        tube([(.1,.06,.08),(.36,.36,.12)],.009,'pine',WD,5);sph(.0,.0,0,.001,'cream','#ffffff',n=6) if False else cyl(.07,.13,.08,.035,.06,'cream','#fff6ea',rz=-40,n=12)
    with T(.45,0,.42,-10):box(0,.16,0,.36,.03,.2,'pine','#d8a868',.008);[tube([(s*.14,.16,-.08),(s*.14,0,.08)],.012,'pine',WD,6) for s in(-1,1)];[tube([(s*.14,.16,.08),(s*.14,0,-.08)],.012,'pine',WD,6) for s in(-1,1)];cup(-.08,.19,0,.04,'#e8584a');blob(.09,.21,0,.045,'bread','#c87a34',sy=.6,n=10)
@fit(s=.95,z=-.12)
def L_library():
    # a tower of cookbooks that winds up to an owl lamp
    CB=['#b8342c','#2f6a94','#3a8a5a','#d8982c','#7a4a94','#e8dcc0','#c86a3a','#28506a','#d85a7a','#5a7a34']
    cyl(0,0,-.06,.68,.1,'walnut',DW,n=36,b=.02);cyl(0,.1,-.06,.62,.05,'walnut','#74452a',n=36,b=.015);cyl(0,.15,-.06,.3,1.95,'walnut','#4a2c1a',n=24)
    pt=.4;tn=4.6;y0=.17
    def yy(a):return y0+pt*a/tau
    N=int(tn*22)
    for off,fl in((0,True),(-.035,False)):grid(lambda u,v:(sin(u*tn*tau)*(.28+.31*v),yy(u*tn*tau)+off,-.06+cos(u*tn*tau)*(.28+.31*v)),N,3,'walnut','#8a5532',flip=fl)
    grid(lambda u,v:(sin(u*tn*tau)*.59,yy(u*tn*tau)-.035+.035*v,-.06+cos(u*tn*tau)*.59),N,2,'brass',BR)
    a=0
    while a<(tn-.02)*tau:
        w=rnd(.045,.085)
        if cos(a)>-.45 and lm.R.random()>.05:
            h=rnd(.23,.335);c=pick(*CB);d=rnd(.2,.24)
            with T(sin(a+w)*.45,yy(a+w)+.002,-.06+cos(a+w)*.45,math.degrees(a+w),0,pick(0,0,0,-6)):
                bx(0,0,0,w*.92,h,d,'leather',c)
                if w>.055:bx(0,h*.72,d/2-.002,w*.94,.018,.012,'gold',GO);bx(0,h*.2,d/2-.002,w*.94,.012,.012,'gold',GO)
        a+=w/.5
    # round top with the owl
    cyl(0,2.06,-.06,.4,.05,'walnut','#74452a',n=32)
    with T(0,2.1,-.02):
        lathe(0,0,0,[(.0,0),(.13,0),(.17,.1),(.16,.22),(.13,.3),(0,.34)],'brass',BR,22);sph(0,.32,0,.15,'brass',BR,sx=1.15,sy=.85,sz=.9,n=20)
        for s in(-1,1):cyl(s*.068,.33,.09,.066,.05,'brass','#f0c860',rx=90,n=20);cyl(s*.068,.33,.137,.052,.01,'emit','#ffe08a',rx=90,n=18);sph(s*.068,.33,.147,.02,'gloss','#241410',n=8);ext(s*.11,.42,0,[(-.05,0),(.05,0),(s*.05,.11)],.05,'brass',BR,.01);sph(s*.165,.14,0,.12,'brass','#b88828',sx=.3,sy=1.1,n=12)
        cyl(0,.29,.13,.022,.05,'copper',CU,r2=.004,rx=115,n=8)
        for j in range(3):[sph((i-(2-j*.0)/2)*.06,.2-j*.05,.145-.0*j,.028,'brass','#f0c860',sz=.35,n=8) for i in range(3)]
    # ladder
    with T(.86,0,.28,-14,-9,6):
        for s in(-1,1):box(s*.17,0,0,.045,1.95,.045,'oak','#c89050',.01)
        for j in range(7):cyl(-.17,.18+j*.26,0,.017,.34,'oak','#d8a868',rz=-90,n=8)
    # side piles
    def pile(x,z,n,seed=0):
        y=0
        for i in range(n):h=rnd(.055,.09);w=rnd(.34,.44);ry=rnd(-22,22);c=pick(*CB);bx(x,y+.008,z,w-.02,h-.016,.26,'paper','#f4ead0',ry=ry);bx(x,y,z,w,.012,.28,'leather',c,ry=ry);bx(x,y+h-.014,z,w,.014,.28,'leather',c,ry=ry);y+=h
        return y
    y=pile(-.95,.12,8);cyl(-.95,y,.12,.08,.03,'brass',BR,n=16);cyl(-.95,y+.03,.12,.028,.14,'cream','#fbf4e0',n=12);sph(-.95,y+.2,.12,.022,'emit','#ffc860',sy=1.8,n=8)
    y=pile(.98,-.08,5);catnap(.96,y,-.02,.17)
    # an open book on a stand
    with T(-.6,0,.4,12):
        cyl(0,0,0,.13,.03,'walnut',DW,n=18);cyl(0,.03,0,.02,.5,'walnut',DW,n=10)
        with T(0,.55,0,0,48):
            box(0,-.02,0,.52,.02,.36,'leather','#b8342c',.006)
            for s in(-1,1):grid(lambda u,v:(s*.25*u,.02+.035*sin(min(1,u*1.3)*pi)*(1-u*.4),.165-.33*v),7,3,'paper','#fdf6e2',flip=s<0);[bx(s*.13,.052,.1-.045*k,.16,.004,.01,'paint','#8a7a68') for k in range(5)]
            sph(.14,.06,-.08,.04,'glaze','#e8483a',sy=.3,n=10)
@fit(z=-.05)
def L_gazebo():
    # a porcelain swan fountain in a rose arch
    W='#fbf8f0'
    with T(0,0,-.02,sz=.52):
        lathe(0,0,0,[(1.12,0),(1.16,.04),(1.08,.09),(1.06,.32),(1.2,.4),(1.2,.46),(1.08,.46),(1.04,.36),(0,.34)],'marble','#ece6da',48);cyl(0,.36,0,1.05,.05,'water','#6ac8d8',n=44)
        for k in range(28):a=tau*k/28;box(sin(a)*1.075,.1,cos(a)*1.075,.1,.22,.05,'marble','#d8d0c0',.015,ry=math.degrees(a))
    with T(0,.34,-.08,sz=.72):lathe(0,0,0,[(.34,0),(.3,.06),(.13,.12),(.12,.34),(.2,.42),(.56,.5),(.6,.55),(.58,.58),(.48,.55),(0,.52)],'marble','#ece6da',40);cyl(0,.54,0,.5,.03,'water','#8ad8e4',n=32)
    # the swan
    with T(.02,.9,-.06,-24):
        blob(0,.2,0,.34,'gloss',W,sx=.82,sy=.72,sz=1.25,amp=.03,n=26);tube([(0,.24,.3),(0,.5,.5),(0,.82,.34),(0,1.08,.22),(0,1.2,.34),(0,1.13,.46)],[.13,.085,.065,.06,.066,.075],'gloss',W,14,sm=5)
        sph(0,1.14,.45,.088,'gloss',W,sz=1.2,n=16);cyl(0,1.1,.52,.045,.13,'gloss','#f08a28',r2=.02,rx=112,n=12);sph(0,1.14,.535,.036,'gloss','#241a1c',n=10);eyes(0,1.175,.5,.058,.014)
        for s in(-1,1):
            for j in range(3):
                for k in range(6-j):
                    with T(s*(.2+.03*j),.22+.07*j,.2-.09*k,s*(12+3*k)+180*(0),0,0):
                        with T(0,0,0,180-s*12,0):leaf(0,0,0,.42-.05*j+.02*k,.14,0,-(26+j*13+k*5),W if j else '#e8f0f6',.35,n=5,fam='gloss',both=True)
        for k in(-2,-1,0,1,2):leaf(k*.05,.25,-.3,.28,.12,180+k*12,-48,W,.2,fam='gloss',both=True)
        lathe(0,1.2,.42,[(.055,0),(.07,.05),(.05,.03)],'gold',GO,10);[cyl(sin(tau*k/5)*.06,1.24,.42+cos(tau*k/5)*.06,.018,.06,'gold',GO,r2=.003,n=6) for k in range(5)]
    # water
    bx,bz=.02+sin(rad(-24))*.62,-.06+cos(rad(-24))*.62
    tube([(bx,1.96,bz),(bx-.07,1.98,bz+.03),(bx-.2,1.6,bz+.06),(bx-.26,.4,bz+.0)],[.016,.03],'water','#c8f4fc',7,sm=5)
    for k in range(-4,5):a=rad(k*24);tube([(sin(a)*.58,.92,-.08+cos(a)*.42),(sin(a)*.68,.88,-.08+cos(a)*.47),(sin(a)*.74,.4,-.06+cos(a)*.5)],.02,'water','#c8f4fc',6,sm=4)
    for k in range(14):sph(rnd(-.8,.8),.41,rnd(.1,.42),.03,'water','#f0ffff',sy=.3,n=8)
    # lily pads, a ladle and flowers
    for x,z,c in((-.72,.24,'#f8a8c8'),(.7,.26,'#fff4f8'),(.42,.4,'#f8a8c8')):cyl(x,.41,z,.11,.012,'leaf','#4a9a48',n=16);[leaf(x,.425,z,.09,.05,q*45,-45,c,.2,fam='fabric',both=True) for q in range(8)];sph(x,.44,z,.02,'food','#f8d048',n=6)
    # rose arch
    for z in(-.5,):
        tube([(-1.3,0,z),(-1.3,1.35,z)]+arcp(0,1.35,z,1.3,180,0,20,.88)+[(1.3,1.35,z),(1.3,0,z)],.035,'paint',W,8);tube([(-1.12,0,z),(-1.12,1.35,z)]+arcp(0,1.35,z,1.12,180,0,20,.72)+[(1.12,1.35,z),(1.12,0,z)],.025,'paint',W,8)
        for s in(-1,1):[box(s*1.21,.15+k*.2,z,.22,.02,.02,'paint',W,.004,rz=(-1)**k*35) for k in range(7)]
        for k in range(1,18):a=rad(k*10);tube([(1.12*cos(a),1.35+.72*sin(a),z),(1.3*cos(a+.08*(-1)**k),1.35+.88*sin(a+.08*(-1)**k),z)],.01,'paint',W,5)
    C=('#f05a8a','#f8a0c0','#fff0f4','#e83a5a')
    for k in range(26):
        a=rad(6+k*6.8);x,y=1.21*cos(a),1.35+.8*sin(a);flower(x+rnd(-.06,.06),y+rnd(-.05,.05),-.45+rnd(0,.06),rnd(.055,.085),pick(*C),rx=-25);[leaf(x,y,-.47,.16,.09,rnd(-90,90),-rnd(-30,70),pick('#4a8a3a','#5ca044')) for q in range(3)]
    for s in(-1,1):
        for k in range(9):y=.1+k*.14;flower(s*1.22+rnd(-.07,.07),y,-.42+rnd(0,.05),rnd(.05,.075),pick(*C),rx=-20);[leaf(s*1.22,y,-.45,.17,.09,rnd(-90,90),-rnd(-10,60),pick('#4a8a3a','#5ca044')) for q in range(3)]
        with T(s*1.18,0,.22):lathe(0,0,0,[(0,0),(.12,0),(.1,.04),(.17,.2),(.2,.24),(.17,.24),(0,.2)],'marble','#ece6da',18);bunch(0,.24,0,.18,12,('#f8d048','#f07ab0','#8a7ae0','#fff4e8'),.055)
    ext(0,.27,.565,rrect(.5,.13,.03),.012,'brass',BR,.004,rx=-4) if False else None
    txt('NO DIPPING',0,.165,.553,.065,'gold',GO,.012)
def puff(x,y,z,r,col='#d89a4a',ic=None,n=9):
    lathe(x,y-r*.8,z,[(r*.6,0),(r,r*.55),(r*.92,r*1.1),(r*.5,r*1.55),(0,r*1.7)],'bread',col,n,hard=181,wob=.05)
    if ic:lathe(x,y+r*.25,z,[(r*1.0,-.0),(r*.93,r*.2),(r*.52,r*.62),(0,r*.72)],'glaze',ic,n,hard=181)
@fit(s=.94,z=-.14)
def L_paris():
    # a cream-puff tower on a cafe table
    cyl(0,.62,0,.74,.05,'marble','#f6f2ec',n=48,b=.018);tor(0,.645,0,.745,.022,'brass',BR,n=52,m=8);cyl(0,.03,0,.05,.6,'iron','#24503f',n=14);tor(0,.36,0,.1,.018,'iron','#24503f',n=18,m=6)
    for k in range(4):a=rad(45+k*90);tube([(0,.28,0),(sin(a)*.25,.22,cos(a)*.25),(sin(a)*.42,.02,cos(a)*.42)],.028,'iron','#24503f',8,sm=5)
    def w(y):return .47*math.exp(-1.75*y)+.022-(0 if y<1.5 else .0)
    Y=.68
    def pt(sx,sz,y):q=w(y);return(sx*q,Y+y,sz*q)
    CA='#c87828'
    for sx in(-1,1):
        for sz in(-1,1):
            tube([pt(sx,sz,y) for y in [i*1.6/18 for i in range(19)]],[.032,.014],'syrup',CA,7)
            y=.03
            while y<1.45:
                r=.066-.028*y/1.5;p=pt(sx,sz,y);puff(p[0],p[1],p[2],r,pick('#dc9e4c','#d08e3e','#e4ac5c'),pick('#fff6ec','#f8a8c0','#7a4426',None,'#fff6ec'));y+=r*1.62
    # lattice between the legs
    lv=[.34,.5,.64,.78,.92,1.06,1.2,1.33,1.46]
    for face in range(4):
        for a,b in zip(lv,lv[1:]):
            for s in(-1,1):
                P=[(-s,1,a),(s,1,b)];Q=[]
                for u,v,y in P:
                    q=w(y);x,z=u*q,v*q;x,z=[(x,z),(z,-x),(-x,-z),(-z,x)][face];Q.append((x,Y+y,z))
                tube(Q,.0095,'syrup','#d88a30',5)
        q=[];
        for i in range(13):t=pi*i/12;yy=.34*sin(t)-.0;x=.36*cos(t);z=w(yy);x,z=[(x,z),(z,-x),(-x,-z),(-z,x)][face];q.append((x,Y+yy,z))
        tube(q,.02,'syrup',CA,7)
    for y,k,c in((.33,1.32,'#f6e2c0'),(.78,1.45,'#f6e2c0'),(1.44,2.3,'#f6e2c0')):
        q=w(y)*k;box(0,Y+y,0,q*2,.035,q*2,'bread','#c88a44',.01);box(0,Y+y+.035,0,q*2.04,.02,q*2.04,'cream',c,.008)
        n=max(2,int(q*2/.1))
        for f in range(4):
            for i in range(n):u=-q+2*q*(i+.5)/n;x,z=[(u,q),(q,-u),(-u,-q),(-q,u)][f];dot(x,Y+y+.05,z,.03,'cream',['#f8a0bc','#fffaf2'][i%2],n=8)
    with T(0,Y+1.5,0):puff(0,.05,0,.06,'#dc9e4c','#fff6ec',12);ext(0,.17,0,reg(5,.085,90,.038),.03,'gold',GO,.008,back=True);[flower(sin(k)*.07,.06,cos(k)*.07,.03,'#f07aa0',ry=k*57) for k in range(6)]
    # cups and macarons on the table
    cup(-.5,.67,.4,.06,ry=140);cup(.56,.67,.34,.06,'#8ac4c0')
    for i,(x,z) in enumerate(((-.14,.62),(0,.64),(.14,.62),(-.06,.63),(.08,.63))):
        y=.67+(.06 if i>2 else 0);c=['#f08ab0','#a8d890','#c8a0e0','#f8d060','#8ad0e0'][i];lathe(x,y,z,[(0,0),(.055,.004),(.064,.018),(.058,.024)],'food',c,14);lathe(x,y+.022,z,[(.056,0),(.06,.006),(.056,.012)],'cream','#fffaf0',14);lathe(x,y+.034,z,[(.058,0),(.064,.008),(.045,.028),(0,.034)],'food',c,14)
    # two rattan chairs and a loaf-holding basket
    for s in(-1,1):
        with T(s*1.06,0,-.02,-s*38):
            cyl(0,.46,0,.21,.035,'straw','#e0b060',n=26);tor(0,.475,0,.21,.02,'oak','#b8743a',n=28,m=7)
            for k in range(4):a=rad(45+90*k);tube([(sin(a)*.17,.46,cos(a)*.17),(sin(a)*.22,0,cos(a)*.22)],.016,'oak','#b8743a',7)
            tor(0,.2,0,.19,.01,'oak','#b8743a',n=22,m=5)
            q=[(-.19,.46,-.08),(-.2,.82,-.16),(0,1.02,-.2),(.2,.82,-.16),(.19,.46,-.08)];tube(q,.018,'oak','#b8743a',8,sm=6)
            for i in range(5):
                for j in range(4):x=-.13+i*.065;y=.6+j*.085+(.0 if abs(i-2)<2 else -.02);bx(x,y,-.13-.09*(y-.5),.05,.065,.012,'gloss',[['#c8342c','#fbf4e4'][(i+j)%2]][0])
            if s<0:
                with T(0,.5,.02,0,0,-6):lathe(0,0,0,[(0,0),(.1,0),(.13,.2),(.14,.22),(.12,.22),(.1,.05)],'straw','#c89850',18);[tube([(sin(k*2)*.04,.05,cos(k*2)*.04),(sin(k*2)*.09,.52+.05*k,cos(k*2)*.08)],[.03,.036,.02],'bread',pick('#c87a34','#d89448'),8) for k in range(4)]
            else:
                catnap(0,.49,.02,.15,'#f4efe8','#3a3640',-10);cyl(.12,.66,.1,.08,.02,'fabric','#c8302c',n=16,rz=-14);dot(.123,.675,.1,.08,'fabric','#c8302c',n=14,sy=.5,rz=-14)
def lantern(x,y,z,r,h,col='#ff5a34',fam='emit',cap='#2a2024',n=18):
    """y is the top"""
    p=[(r*.5,0)]
    for i in range(1,8):t=i/8;p.append((r*(.5+.5*sin(pi*t)**.6)*(1 if i%2 else .955),h*t))
    p.append((r*.5,h));lathe(x,y-h,z,p,fam,col,n,hard=181);cyl(x,y-h-.02,z,r*.55,.03,'paint',cap,n=n);cyl(x,y-.01,z,r*.55,.035,'paint',cap,n=n)
def L_tokyo():
    # a paper lantern the size of a car over the noodle bowl
    RW='#a83a24'
    for s in(-1,1):box(s*1.1,0,-.12,.17,2.1,.17,'oak',RW,.025);cyl(s*1.1,0,-.12,.16,.16,'stone','#6a6870',n=16);box(s*1.1,.16,-.12,.19,.1,.19,'paint','#2a2024',.01);tube([(s*1.02,1.65,-.12),(s*.75,2.0,-.12)],.045,'oak',RW,6)
    box(0,1.98,-.12,2.7,.13,.15,'oak',RW,.02)
    for i in range(3):ext(0,2.15+.055*i,-.12,[(-1.35-.05*i,.06),(-1.1,.0),(1.1,0),(1.35+.05*i,.06),(1.35+.05*i,.11),(1.1,.055),(-1.1,.055),(-1.35-.05*i,.11)],.66-.2*i,'walnut','#3a3c48',.012)
    for i in range(24):
        x=-1.27+i*.11;tube([(x,2.24+.03*max(0,abs(x)-1)*2,.24),(x,2.36,-.1)],.028,'gloss','#44485a',6)
    # the great lantern
    lz=-.12;r=.56;h=1.02;top=1.93
    p=[(r*.62,0)]
    for i in range(1,28):t=i/28;p.append((r*(.62+.38*sin(pi*t)**.55)*(1 if i%2 else .975),h*t))
    p.append((r*.62,h));lathe(0,top-h,lz,p,'paper','#e0301c',44,hard=181);[cyl(0,yy,lz,r*q,.07,'paint','#1e1a20',n=40) for yy,q in((top-h-.06,.66),(top-.01,.66))];[tor(0,yy,lz,r*.665,.012,'gold',GO,n=40,m=5) for yy in(top-h-.055,top+.055)]
    lathe(0,top-h-.1,lz,[(0,0),(r*.4,.0),(r*.5,.05)],'emit','#ffb060',28);cyl(0,top+.05,lz,.03,.1,'iron',IR,n=8)
    for s in(-1,1):tube([(s*.3,top+.05,lz),(s*.12,2.1,-.06)],.012,'iron',IR,6)
    ext(0,1.29,lz+.6,rrect(.6,.94,.1),.012,'paper','#e0301c') if False else None
    # letters wrapped round the front
    for i,ch in enumerate('SOUP'):
        a=rad((i-1.5)*27.5)
        with T(sin(a)*.565,1.32,lz+cos(a)*.565,(i-1.5)*27.5):txt(ch,0,0,-.005,.23,'paint','#1a1418',.03)
    for i in range(3):0
    tube([(0,.86,lz),(0,.62,lz)],[.02,.05],'fabric','#f0b830',10)
    # strings of small ones
    for s in(-1,1):
        for j in range(3):
            y=1.72-j*.42;x=s*(1.32-.0*j);tube([(s*1.18,y+.06,-.05),(x,y+.06,.08)],.012,'iron',IR,5);lantern(x,y+.03,.1,.13,.27,['#ff6a3a','#fff0c8','#ff6a3a'][j]);tube([(x,y-.26,.1),(x,y-.34,.1)],[.006,.014],'fabric','#f0b830',5)
    # noren behind and the noodle counter
    for i in range(4):grid(lambda u,v:(-.96+i*.49+.45*u,1.95-.62*v,-.16+.025*sin(u*9+i)*v),8,4,'fabric',['#24446a','#2c507a'][i%2],both=True,flip=True)
    box(0,0,.1,1.5,.3,.62,'oak','#8a5232',.02);box(0,.3,.1,1.6,.04,.7,'oak','#c88a4c',.012);[box(-.62+i*.31,.04,.415,.26,.22,.02,'oak','#a8683c',.01) for i in range(5)]
    with T(0,.34,.17,sx=1.12,sz=1,sy=1.12):
        lathe(0,0,0,[(.0,0),(.14,0),(.15,.03),(.3,.13),(.34,.2),(.325,.2),(.29,.14),(0,.12)],'gloss','#1f2a4a',32);tor(0,.165,0,.33,.008,'gold',GO,n=36,m=5);cyl(0,.15,0,.305,.012,'syrup','#c87a34',n=30)
        for k in range(10):a=k*.63;tube([(sin(a+t*.5)*(.07+.018*k),.165+.012*sin(t*3+k),cos(a+t*.5)*(.07+.018*k)) for t in range(6)],.012,'dough','#f8e0a0',5,sm=2)
        for x,z in((-.13,.1),(.1,.14)):sph(x,.165,z,.065,'dough','#fffaf0',sy=.5,n=12);sph(x,.18,z,.034,'glaze','#f8a030',sy=.6,n=10)
        for k in range(3):ext(.17,.2+.02*k,-.08+.05*k,rrect(.15,.2,.01),.008,'food','#1f3a2a',.003,rx=-20,ry=-20,back=True)
        cyl(-.05,.165,-.13,.07,.014,'cream','#fffaf6',n=16);tor(-.05,.18,-.13,.03,.008,'food','#f07aa0',n=12,m=4,arc=300);[tube([(.12+.05*k,.2,.08),(.52+.05*k,.36,.3)],.012,'oak','#b8402c',6) for k in(0,1)]
    for s in(-1,1):
        for k in range(3):cup(s*.55-.08*(k%2),.34+.045*k*0,.05+.13*k,.04,['#5a8a7a','#e8e0d0','#3a5a8a'][k],'#8ab050')
    with T(.92,0,.36,-14):lathe(0,0,0,[(0,0),(.1,0),(.13,.1),(.12,.22),(.07,.27),(.075,.3),(.05,.3)],'gloss','#2c507a',18);[tube([(0,.28,0),(.03*(k-2),.5+.04*k,-.02*k),(.09*(k-2),.74-.03*abs(k-2),.02*k)],.008,'bark','#6a4a3a',5,sm=3) for k in range(5)];[flower(rnd(-.18,.18),rnd(.48,.78),rnd(-.04,.05),.035,'#f8b0c8','#e85a8a',rx=-15) for k in range(20)]
def L_mexico():
    # a tiled altar of snacks under a sun stone
    T1=('#1f7aa8','#f0b030','#f8f0dc','#d8482c','#2a9a7a')
    st=[(2.4,.42,.98),(1.9,.3,.66),(1.3,.3,.36)];y=0
    for j,(w,h,d) in enumerate(st):
        z=-.45+d/2;box(0,y,z,w,h,d,'plaster',['#d85a30','#e8943a','#d84a7a'][j],.015);box(0,y+h,z,w+.06,.045,d+.05,'clay','#c86a40',.012)
        n=int(w/.145)
        for r in range(int(h/.145)):
            for i in range(n):
                x=-w/2+w*(i+.5)/n;c=T1[(i+r*2+j)%5];bx(x,y+.03+r*.147+(h-.03-int(h/.145)*.147)/2*0,z+d/2+.004,w/n-.01,.137,.016,'gloss',c)
                q=T1[(i+r*2+j+2)%5];ext(x,y+.03+r*.147+.068,z+d/2+.016,reg(4,.045,90),.008,'gloss',q,.002)
        y+=h+.045
    # the sun disc: rings, rays and glyph dots, no face
    with T(0,1.68,-.34):
        cyl(0,0,-.06,.56,.12,'stone','#b89a7c',rx=90,n=52,b=.02)
        for k in range(16):
            with T(0,0,-.02,0,0,k*22.5):ext(0,.66,0,[(-.1,-.12),(.1,-.12),(0,.13 if k%2 else .2)],.09,'stone','#c8aa88' if k%2 else '#d8b890',.014)
        for r,q in((.53,.025),(.39,.02),(.24,.022)):tor(0,0,.065,r,q,'stone','#d8c0a0',rx=90,n=48,m=7)
        for k in range(24):a=tau*k/24;cyl(sin(a)*.46,cos(a)*.46,.055,.036,.035,'stone',['#4aa0a0','#d8784a'][k%2],rx=90,n=10)
        for k in range(12):
            with T(0,0,.06,0,0,k*30+15):ext(0,.315,0,rrect(.09,.085,.02) if k%2 else reg(3,.055),.03,'stone','#e8d0a8' if k%2 else '#c86a4a',.008)
        for k in range(8):
            with T(0,0,.06,0,0,k*45):ext(0,.17,0,[(-.05,-.04),(.05,-.04),(0,.05)],.03,'stone','#4aa0a0',.008)
        sph(0,0,.06,.11,'gold',GO,sz=.5,n=22)
    # marigolds
    M=('#f89a1c','#ffb830','#f07a14')
    def mari(x,y,z,r):
        c=pick(*M);dot(x,y,z,r,'fabric',c,n=9,rx=rnd(15,50),ry=rnd(-60,60));dot(x,y+r*.35,z+r*.2,r*.6,'fabric','#ffc850',n=7,rx=35)
    for i in range(34):a=pi*i/33;mari(.98*cos(a)*1.02,1.15+1.0*sin(a)*1.02+rnd(-.02,.02),-.42+rnd(0,.05),rnd(.05,.07))
    for s in(-1,1):
        for i in range(8):mari(s*(.99+rnd(-.02,.02)),1.15-i*.055,-.34,.055)
        with T(s*.95,.465,.36):lathe(0,0,0,[(0,0),(.1,0),(.15,.12),(.13,.2),(.15,.22),(.12,.22),(0,.18)],'clay','#1f7aa8',18);tor(0,.11,0,.15,.014,'clay','#f0b030',n=20,m=5);[mari(rnd(-.13,.13),.24+rnd(0,.1),rnd(-.1,.1),.06) for k in range(12)];[leaf(rnd(-.08,.08),.2,0,.16,.06,rnd(0,360),-40,'#3f7a34') for k in range(8)]
    # paper flags
    cc=('#e8387a','#2f9ad8','#f0b030','#3aa85a','#8a4ab8','#e85a2c')
    for s in(-1,1):cyl(s*1.32,0,-.3,.025,2.25,'pine',WD,n=8);sph(s*1.32,2.28,-.3,.04,'gold',GO,n=10)
    p=hang(-1.32,2.2,1.32,2.2,.02,.0,2);n=7;P=hang(-1.32,2.2,1.32,2.2,-.12,.07,n+1);tube(P,.006,'fabric','#f8f0e0',5)
    for i in range(n):
        x=(P[i][0]+P[i+1][0])/2;yy=(P[i][1]+P[i+1][1])/2
        if abs(i-3)<2:continue
        ho=[[(a+.03*cos(q),b+.03*sin(q)) for q in [k*tau/6 for k in range(6)]] for a,b in((-.08,-.07),(.08,-.07),(0,-.13),(-.07,-.19),(.07,-.19))];ext(x,yy,-.12,[(-.15,0),(.15,0),(.15,-.24),(.1,-.28),(.05,-.24),(0,-.29),(-.05,-.24),(-.1,-.28),(-.15,-.24)],.008,'paper',cc[i%6],.002,holes=ho,rx=rnd(-6,10),back=True)
    # chili strings
    for s in(-1,1):
        tube([(s*1.32,1.95,-.24),(s*1.32,1.05,-.2)],.008,'fabric','#e8d8b0',5)
        for k in range(30):a=k*2.4;y=1.86-k*.026;tube([(s*1.32,y,-.22),(s*1.32+.09*sin(a),y-.05,-.2+.07*abs(cos(a))),(s*1.32+.1*sin(a),y-.16,-.19+.08*abs(cos(a)))],[.02,.024,.004],'glaze',pick('#d8241c','#c01c18','#e83a20'),6,sm=2)
        cyl(s*1.32,1.88,-.22,.03,.07,'leaf','#6a9a3a',n=8)
    # offerings
    for x,h,c in((-.62,.2,'#e8387a'),(-.4,.28,'#f8f0dc'),(.4,.28,'#f8f0dc'),(.62,.2,'#2f9ad8')):cyl(x,.81,.02,.035,h,'cream',c,n=12);sph(x,.81+h+.03,.02,.02,'emit','#ffc050',sy=1.8,n=8)
    for x in(-.18,.18):loaf(x,.81,.05,.11,'#c8803a',1.1,0,0);[box(x,.905,.05,.17,.03,.035,'bread','#e8b070',.012,ry=a) for a in(35,-35)];sph(x,.94,.05,.025,'bread','#e8b070',n=8)
    with T(0,.465,.4):
        lathe(0,0,0,[(0,0),(.12,0),(.2,.1),(.22,.1),(.21,.13),(.17,.1),(0,.09)],'stone','#5a5660',24);blob(0,.1,0,.16,'wet','#8ab83a',sy=.35,amp=.15,f=5,n=16);[ext(sin(k*1.1)*.13,.17,cos(k*1.1)*.13,reg(3,.09),.012,'food','#f0c050',.004,ry=k*63,rx=-20,back=True) for k in range(6)]
    for s in(-1,1):
        with T(s*.5,.465,.38):[sph(q[0],q[1],q[2],.05,'glaze',c,n=12) for q,c in(((-.06,.05,0),'#8ac03a'),((.05,.05,.03),'#8ac03a'),((0,.05,-.07),'#e8402c'),((0,.12,0),'#8ac03a'))]
    with T(1.32,0,.3,s=.95):lathe(0,0,0,[(0,0),(.13,0),(.18,.2),(.2,.24),(.16,.24),(0,.2)],'clay','#c86a40',18);cyl(0,.2,0,.09,.62,'leaf','#4a9a4a',r2=.08,n=14);sph(0,.82,0,.08,'leaf','#4a9a4a',n=12);tube([(0,.45,0),(-.18,.5,.02),(-.19,.72,.02)],.05,'leaf','#4a9a4a',9,sm=4);tube([(0,.55,0),(.16,.58,.02),(.17,.7,.02)],.045,'leaf','#54a854',9,sm=4);flower(0,.9,.03,.07,'#f07ab0')
def garland(pts,r,cols,n=30):
    pts=np.array(pts,float);d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))])
    for i in range(n):
        t=d[-1]*i/(n-1);p=[np.interp(t,d,pts[:,k]) for k in range(3)];sph(*p,r,'fabric',cols[i%len(cols)],n=7)
def L_india():
    # a clay oven, a brass elephant carrying the snacks, and a carved screen
    P='#e8d2a8'
    # screen with an onion arch
    def ogee(w,h,n=10):
        o=[]
        for i in range(n+1):t=i/n;o.append((w/2*(1-t**2.2)+.0,h*(.62+.38*(t**.8)) if t<1 else h))
        return [(-w/2,0),(w/2,0)]+o+[(-x,y) for x,y in o[::-1][1:]]
    for x,w,h,c in((-.92,.9,1.75,'#c8503a'),(0,1.1,2.35,'#d8683a'),(.92,.9,1.75,'#c8503a')):
        H=ogee(w*.74,h*.86);ext(x,0,-.42,ogee(w,h),.12,'plaster',c,.02,holes=[[(a,b+.08) for a,b in H]]);ext(x,.08,-.46,H,.03,'plaster','#2a7a80');ext(x,0,-.36,ogee(w,h),.03,'gold',GO,.006,holes=[ogee(w*.93,h*.965)])
        for j in range(9):
            for i in range(4):
                xx=(i-1.5)*w*.17+(j%2)*w*.085-w*.04;yy=.24+j*h*.075
                if yy<h*.6 or abs(xx)<w*.18:ext(x+xx,yy,-.44,reg(4,.055,90,.03),.02,'plaster','#f0d8a0',.003)
        sph(x,h+.03,-.4,.045,'gold',GO,n=10)
    # tandoor
    with T(-.62,0,.05):
        cyl(0,0,0,.52,.08,'brick','#a85a3c',n=36);lathe(0,.08,0,[(.47,0),(.5,.2),(.47,.5),(.36,.76),(.3,.84),(.32,.88),(.37,.9),(.37,.94),(.27,.94),(.24,.84),(.3,.6)],'clay','#c87a4c',38);cyl(0,.7,0,.3,.02,'emit','#ff7a20',n=24)
        [cyl(sin(k*2.4)*.13,.72,cos(k*2.4)*.13,.05,.16+.05*(k%3),'emit',['#ffa030','#ffd060'][k%2],r2=.004,n=7) for k in range(7)]
        for r,y in((.505,.22),(.465,.58)):tor(0,y,0,r,.02,'copper',CU,n=40,m=7)
        for k in range(16):a=tau*k/16;ext(sin(a)*.495,.42,cos(a)*.495,reg(4,.07,90),.02,'gloss',['#2a8a90','#f0b030'][k%2],.005,ry=math.degrees(a),rx=-4)
        ext(0,.1,.5,arch(.22,.2,8),.03,'emit','#ff7a20',.004)
        for k,(a,rr) in enumerate(((-30,.1),(25,.09),(70,.1))):
            with T(sin(rad(a))*.4,.98,cos(rad(a))*.36,a,-38):blob(0,.05,0,.15,'bread','#ecc88a',sx=.75,sy=1.1,sz=.14,amp=.12,f=4,n=16,seed=k);[dot(rnd(-.06,.06),.05+rnd(-.09,.09),.018,.018,'bread','#a86428',rx=90,n=6) for q in range(6)]
        for k in(-1,1):tube([(k*.12,1.0,-.05),(k*.3,1.55,-.18)],.01,'steel',ST,5);[sph(k*(.12+.18*t),1.0+.55*t,-.05-.13*t,.05,'food',pick('#d8582c','#e87838','#5a9a3a'),n=9) for t in(.45,.62,.79)]
    # the elephant
    with T(.56,.0,.02,-28,s=.98):
        box(0,0,0,1.02,.14,.62,'oak','#7a3a28',.03);box(0,.14,0,.96,.04,.56,'velvet','#a81848',.015)
        B='#d8a030';sph(0,.66,0,.33,'brass',B,sx=1.2,sy=.95,sz=.86,n=28)
        for x in(-.22,.2):
            for z in(-.14,.14):cyl(x,.18,z,.105,.36,'brass',B,r2=.115,n=16);tor(x,.25,z,.11,.014,'gold','#ffd868',n=16,m=6);[dot(x+.095*sin(a),.18,z+.095*cos(a),.022,'gold','#ffd868',n=6) for a in(-.7,0,.7,1.6)]
        sph(.42,.86,0,.215,'brass',B,sy=1.05,n=24);tube([(.56,.84,0),(.68,.7,0),(.7,.5,0),(.8,.42,0),(.88,.5,0)],[.105,.075,.055,.045,.04],'brass',B,12,sm=5)
        for s in(-1,1):
            with T(.36,.88,s*.17,s*(90-62)):ext(s*.13 if False else 0,0,0,[(.0,.12),(-.12,.17),(-.24,.1),(-.25,-.05),(-.15,-.2),(-.05,-.14),(0,-.06)],.03,'brass','#c89028',.01,back=True) if False else None
            with T(.3,.88,s*.2,0 if s>0 else 180):ext(0,0,0,[(s*p,q) for p,q in((.08,.1),(-.05,.18),(-.2,.12),(-.24,-.04),(-.16,-.2),(-.04,-.16),(.06,-.06))][::s],.035,'brass','#c08824',.012,ry=-18*1,rx=0);ext(-.0,0,.025,[(s*p*.7-s*.02,q*.7) for p,q in((.08,.1),(-.05,.18),(-.2,.12),(-.24,-.04),(-.16,-.2),(-.04,-.16),(.06,-.06))][::s],.02,'velvet','#c8386a',.006,ry=-18)
            tube([(.56,.78,s*.09),(.7,.72,s*.13),(.8,.78,s*.13)],[.028,.022,.008],'gloss','#fff6e4',8,sm=3);sph(.58,.93,s*.115,.026,'gloss','#1c1210',n=8)
            grid(lambda u,v:(-.24+.42*u,.93-.42*v,s*(.12+.21*sin(min(1,v*1.4)*pi/2)+.02)),10,6,'velvet','#a81848',both=True);tube([(-.24,.52,s*.35),(.18,.52,s*.35)],.016,'gold',GO,6);[sph(-.22+.1*k,.48,s*.35,.022,'gold',GO,n=6) for k in range(5)]
            [ext(-.03,.72,s*.335,reg(8,.09,90,.05),.02,'gold',GO,.004,rx=-0,ry=0 if s>0 else 180)]
        ext(.55,1.02,0,reg(4,.07),.02,'gold',GO,ry=90,back=True);tube([(-.38,.72,0),(-.48,.5,0),(-.47,.36,0)],.016,'brass',B,6,sm=3)
        # tray of samosas
        cyl(-.04,.97,0,.25,.03,'brass','#f0c860',r2=.28,n=26);[lathe(-.04+.15*sin(k*1.05)*(k<6),1.0+.09*(k>=6),.15*cos(k*1.05)*(k<6),[(.085,0),(.075,.03),(.01,.12),(0,.12)],'bread',['#d89a4a','#c88438'][k%2],3,ry=k*40) for k in range(7)]
    G=('#f8a020','#ffc030','#f8a020','#f07818')
    garland([(-1.36,1.5,-.32)]+hang(-1.36,1.5,-.5,1.72,-.3,.18,9),.045,G,22);garland(hang(-.5,1.72,.5,1.72,-.3,.3,12),.045,G,26);garland(hang(.5,1.72,1.36,1.5,-.3,.18,9),.045,G,22)
    for x in(-1.36,-.5,.5,1.36):garland([(x,1.6 if abs(x)>1 else 1.72,-.3),(x,1.15,-.28)],.04,('#fff6e0','#f8a020','#e8386a'),9)
    for k in range(4):x=-.2+k*.13;lathe(x-.05,0,.47,[(0,0),(.045,.004),(.06,.03),(.05,.03),(0,.02)],'clay','#c8683c',12);sph(x-.05,.045,.47,.014,'emit','#ffc050',sy=1.8,n=6)
def wheel(x,y,z,r,w,cap='#f0f2f4',tire='#26262c'):
    cyl(x,y,z-w/2,r,w,'rubber',tire,rx=90,n=26,b=w*.3);cyl(x,y,z+w*.36,r*.66,w*.2,'chrome',cap,rx=90,n=22);sph(x,y,z+w*.56,r*.2,'chrome',cap,sz=.4,n=10)
def L_italy():
    # a scooter loaded with cheese before a wall of barrels
    k=0
    for j,(n,y) in enumerate(((4,.36),(3,.99),(2,1.62))):
        for i in range(n):
            x=(i-(n-1)/2)*.73
            with T(x,y,-.6,0,90):
                barrel(0,0,0,.36,.52,pick('#a8703e','#9a6236','#b47c48'),n=24)
            for q in range(5):bx(x-.23+q*.115,y-sqrt_(.27,-.23+q*.115),-.105,.108,2*sqrt_(.27,-.23+q*.115),.02,'oak',pick('#c08a52','#b07a44','#c89660'))
            cyl(x,y-.12,-.1,.03,.1,'brass',BR,rx=90,n=10);sph(x,y-.12,.01,.03,'gloss',RD,n=8)
            if k%3==0:ext(x,y+.1,-.08,rrect(.3,.12,.03),.02,'paper','#f8ecd0',.004);txt(['CHEESE','RED','WHITE'][k//3%3],x,y+.075,-.066,.05,'paint','#8a2420',.006,'crumb-bold')
            k+=1
    for s in(-1,1):box(s*1.45,0,-.34,.1,1.2,.5,'oak',DW,.02,rz=s*3)
    # scooter
    M='#58b8a0'
    with T(-.05,0,.24,0,s=1.12):
        wheel(-.56,.18,0,.18,.1);wheel(.52,.18,0,.18,.1)
        ext(.38,.1,0,[(-.32,.0),(.3,.02),(.4,.16),(.38,.36),(.18,.48),(-.24,.48),(-.34,.3)],.24,'gloss',M,.05,holes=[]);cyl(.52,.18,.115,.2,.02,'gloss','#4aa48e',rx=90,n=24);cyl(.52,.18,.125,.13,.02,'chrome','#f0f2f4',rx=90,n=20);sph(.34,.42,.12,.13,'gloss',M,sx=1.5,sz=.4,n=16)
        box(-.14,.13,0,.6,.05,.26,'gloss',M,.02);[box(-.14,.18,-.08+.08*q,.5,.012,.02,'rubber','#3a3c44',.004) for q in range(3)]
        ext(-.44,.12,0,[(.0,0),(.1,.02),(.04,.62),(-.04,.68),(-.1,.64),(-.06,.2)],.36,'gloss',M,.05)
        ext(-.56,.2,0,[(-.22,.08)]+[(.22*cos(pi-pi*i/8),.08+.17*sin(pi*i/8)) for i in range(1,9)],.16,'gloss',M,.04)
        tube([(-.56,.2,.1),(-.5,.5,.1),(-.46,.82,0)],.022,'chrome','#f0f2f4',8);box(-.46,.8,0,.12,.1,.16,'gloss',M,.03);cyl(-.54,.86,0,.07,.05,'chrome','#f0f2f4',rz=90,n=18);cyl(-.585,.86,0,.055,.012,'emit','#fff0c0',rz=90,n=16)
        tube([(-.4,.9,-.26),(-.46,.88,-.1),(-.46,.88,.1),(-.4,.9,.26)],.014,'chrome','#f0f2f4',7,sm=4);[cyl(-.4,.9,s*.2,.022,.1,'rubber','#4a2c20',rx=90*s,n=8) for s in(-1,1)];tube([(-.46,.9,.14),(-.5,1.08,.2)],.007,'chrome','#f0f2f4',5);cyl(-.5,1.1,.2,.06,.015,'chrome','#f0f2f4',rz=70,n=14)
        box(.14,.58,0,.32,.08,.2,'leather','#8a4a2c',.035);box(.46,.6,0,.34,.02,.26,'chrome','#f0f2f4',.006)
        # cheese
        for q,(r,h,c) in enumerate(((.24,.15,'#e8b040'),(.21,.13,'#d8482c'),(.17,.11,'#f4e4b0'))):cyl(.46,.62+[0,.15,.28][q],0,r,h,'food',c,n=26,b=.025)
        ext(.46,1.01,.0,[(-.16,0),(.16,0),(-.16,.17)],.14,'food','#f8d058',.01);[cyl(-.1+.46+a,1.01+b,.066,.02,.008,'food','#d8a030',rx=90,n=8) for a,b in((-.02,.04),(.04,.07),(.0,.1),(.11,.03))]
        for s in(-1,1):tube([(.46+s*.24,.62,.13),(.46+s*.2,.92,.1),(.46,1.02,.12)],.008,'fabric','#f4ecd8',5,sm=3)
        tube([(.3,.1,-.02),(.1,.02,.1)],.01,'steel',ST,5)
    # table bits
    with T(1.12,0,.28):
        barrel(0,0,0,.2,.46);cyl(0,.46,0,.25,.025,'pine','#d8a868',n=22)
        lathe(-.06,.485,0,[(0,0),(.06,0),(.075,.05),(.05,.11),(.02,.16),(.02,.24),(0,.24)],'glassd','#3f6a3a',14);lathe(-.06,.485,0,[(.063,0),(.08,.05),(.07,.075)],'straw','#d8a850',14);cyl(-.06,.72,0,.017,.03,'pine','#d8a868',n=8);loaf(.1,.485,.07,.07,'#d09048',1.4,30,2);[sph(.08+.03*q,.51,-.1,.026,'glaze','#e83a28',n=8) for q in range(3)]
    with T(-1.2,0,.3):
        lathe(0,0,0,[(0,0),(.12,0),(.16,.22),(.17,.22),(.13,.03)],'clay','#c8683c',18);[leaf(rnd(-.05,.05),.18,rnd(-.05,.05),.22,.12,k*37,-rnd(35,80),pick('#4a9a34','#5cb040')) for k in range(14)]
    lights(-1.42,2.2,0,2.12,-.02,.1,8,('#ffe0a0',));lights(0,2.12,1.42,2.2,-.02,.1,8,('#ffe0a0',));[cyl(s*1.45,0,-.12,.02,2.22,'iron',IR,n=7) for s in(-1,1)];tube([(0,1.9,-.3),(0,2.12,-.02)],.01,'iron',IR,5)
def sqrt_(r,x):return math.sqrt(max(1e-4,r*r-x*x))
def L_greece():
    # a whitewashed bell chapel
    W='#fdfbf4';B='#2a6ac0'
    box(0,0,-.05,2.5,.12,.98,'plaster','#f0ece0',.05)
    for i in range(3):box(0,0+.0,.3+.08*(2-i),.8,.05+.05*i,.18,'plaster',W,.02)
    box(-.18,.12,-.1,1.3,1.0,.74,'plaster',W,.07);box(-.18,1.09,-.1,1.4,.07,.82,'plaster',W,.03);box(-.18,1.06,-.1,1.42,.03,.84,'paint',B,.008)
    cyl(-.18,1.14,-.12,.42,.24,'plaster',W,n=36,b=.03);tor(-.18,1.38,-.12,.42,.025,'plaster',W,n=36,m=8)
    for k in range(7):a=rad(-90+k*30);ext(-.18+sin(a)*.42,1.18,-.12+cos(a)*.42,arch(.09,.15,6),.02,'paint',B,.004,ry=math.degrees(a))
    lathe(-.18,1.38,-.12,[(.42,0),(.41,.1),(.36,.23),(.25,.35),(.12,.42),(0,.44)],'gloss',B,40,hard=181)
    for k in range(12):a=tau*k/12;tube([(-.18+sin(a)*r,1.38+y,-.12+cos(a)*r) for r,y in((.424,.02),(.414,.1),(.364,.234),(.254,.354),(.0,.445))],.009,'gloss','#4a8ae0',5,sm=2)
    sph(-.18,1.85,-.12,.05,'gold',GO,n=12);ext(-.18,1.96,-.12,[(-.012,-.09),(.012,-.09),(.05,.0),(.05,.1),(.03,.1),(.025,.02),(.012,.02),(.012,.12),(-.012,.12),(-.012,.02),(-.025,.02),(-.03,.1),(-.05,.1),(-.05,0)],.025,'gold',GO,.005)
    # door and windows
    ext(-.18,.14,.28,arch(.5,.8),.04,'plaster','#ece4d4',.012);ext(-.18,.14,.3,arch(.38,.72),.04,'paint',B,.01);[bx(-.18+q*.095,.16,.322,.012,.56,.008,'paint','#1f54a0') for q in(-1,0,1)];sph(-.06,.44,.33,.02,'brass',BR,n=8);ext(-.18,.66,.325,reg(5,.05),.01,'gold',GO)
    for s in(-1,1):
        x=-.18+s*.47;ext(x,.55,.28,arch(.18,.3,8),.02,'emit','#ffe0a0');[bx(x+t*.125,.55,.29,.07,.24,.02,'paint',B) for t in(-1,1)];box(x,.5,.31,.3,.04,.09,'plaster',W,.012);bunch(x,.54,.33,.07,7,('#e83a5a','#f8a0b8'),.04)
    # bell gable
    with T(.86,.12,-.12):
        ext(0,0,0,[(-.34,0),(.34,0),(.34,1.45),(.26,1.62),(.12,1.78),(0,1.86),(-.12,1.78),(-.26,1.62),(-.34,1.45)],.4,'plaster',W,.04,holes=[[(x*.95-.0,y+.95) for x,y in arch(.36,.58)],[(x,y+.2) for x,y in arch(.32,.55)]])
        ext(0,.2,-.1,arch(.32,.55),.03,'paint',B);[box(0,y,0,.76,.05,.48,'plaster',W,.02) for y in(.86,1.5)]
        cyl(-.2,1.45,0,.018,.4,'iron',IR,rz=-90,n=8);lathe(0,1.12,0,[(.15,0),(.13,.05),(.1,.2),(.07,.27),(0,.29)],'brass',BR,24);lathe(0,1.12,0,[(.11,.06),(.15,0)],'brass','#a87820',24);sph(0,1.11,0,.035,'iron',IR,n=8);tube([(0,1.1,0),(.05,.8,.24),(.06,.3,.26)],.008,'fabric','#e8d8b0',5,sm=3);sph(.06,.28,.26,.03,'fabric','#c8302c',n=8)
        sph(0,1.9,0,.045,'gold',GO,n=10);ext(0,2.0,0,reg(4,.07,90,.03),.025,'gold',GO,.005)
    # olive jar
    with T(.98,.12,.38):
        lathe(0,0,0,[(0,0),(.09,0),(.16,.12),(.19,.26),(.15,.4),(.09,.46),(.12,.5),(.09,.5),(.07,.45),(0,.43)],'clay','#c87a4a',28);tor(0,.27,0,.19,.012,'clay','#8a4a2c',n=28,m=5);[tube([(s*.1,.45,0),(s*.21,.43,0),(s*.18,.32,0)],.018,'clay','#c87a4a',7,sm=4) for s in(-1,1)];[sph(rnd(-.06,.06),.46+rnd(0,.04),rnd(-.06,.06),.028,'glaze',pick('#6a8a2a','#4a3050','#8aa03a'),sy=1.2,n=8) for q in range(12)]
    # bougainvillea climbs the left side
    tube([(-1.02,.1,.12),(-1.0,.6,.05),(-.92,1.0,.12),(-.6,1.22,.2),(-.3,1.18,.33)],[.05,.03,.015],'bark','#8a6a4a',8,sm=5)
    for q in range(75):
        t=rnd(.18,1);p=[np.interp(t,(0,.25,.5,.75,1),c) for c in((-1.02,-1.0,-.92,-.6,-.2),(.1,.6,1.0,1.24,1.2),(.12,.1,.18,.24,.34))];sp=.15+.06*sin(t*9);a=p[0]+rnd(-sp,sp),p[1]+rnd(-sp,sp),p[2]+rnd(-.05,.12)
        if q%3:flower(*a,rnd(.045,.07),pick('#e8309a','#f04ab0','#c8208a'),'#fff4d0',rx=-rnd(0,60),ry=rnd(-50,40),n=3)
        else:leaf(*a,.12,.08,rnd(-90,90),-rnd(10,60),'#4a8a3a')
    with T(-1.02,.12,.12):lathe(0,0,0,[(0,0),(.12,0),(.17,.2),(.18,.24),(.14,.24),(0,.2)],'gloss',B,18)
    # a table of lunch with a cat under it
    with T(-.72,.12,.42):cyl(0,.0,0,.02,.3,'paint',B,n=8);cyl(0,.3,0,.19,.025,'paint',B,n=22);[cyl(sin(k*2.1)*.1,0,cos(k*2.1)*.1,.012,.0+.02,'paint',B,n=6) for k in range(3)];cyl(0,.0,0,.12,.02,'paint',B,n=16);lathe(0,.325,0,[(0,0),(.08,0),(.14,.04),(.12,.04),(0,.02)],'gloss',W,20);[bx(rnd(-.06,.06),.35,rnd(-.06,.06),.035,.03,.035,'food',pick('#fffaf0','#e8402c','#7ab04a'),ry=rnd(0,90)) for q in range(12)]
    catnap(.42,.12,.38,.14,'#f0a04a','#fff2e0',10)
def L_bbq():
    # the big smoker
    K='#2c2c34'
    for s in(-1,1):box(s*1.18,0,-.4,.13,2.05,.13,'weather','#8a6a4c',.02)
    box(.0,1.7,-.4,2.6,.46,.07,'weather','#a87c54',.02);box(0,1.7,-.36,2.5,.03,.03,'weather','#6a4c34',.008);box(0,2.13,-.36,2.5,.03,.03,'weather','#6a4c34',.008);txt('LOW & SLOW',0,1.8,-.35,.23,'gloss','#f8e4b8',.04)
    # horns only, on a round plate
    cyl(0,2.17,-.4,.17,.08,'oak',DW,rx=90,n=24);tor(0,2.17,-.32,.16,.016,'brass',BR,rx=90,n=24,m=6)
    for s in(-1,1):tube([(s*.05,2.17,-.3),(s*.3,2.15,-.28),(s*.62,2.18,-.26),(s*.9,2.32,-.28),(s*1.0,2.46,-.3)],[.075,.07,.055,.035,.006],'gloss','#f4e6c8',12,sm=5,grad='#8a6a4a');cyl(s*.06,2.17,-.31,.085,.06,'leather','#7a3a24',rz=-90*s,n=14)
    with T(-.12,.84,.0):
        # drum: lower half closed, lid lifted back
        def half(a0,a1,r,fl,col,x0=-.8,x1=.8):grid(lambda u,v:(x0+(x1-x0)*u,r*sin(rad(a0+(a1-a0)*v)),r*cos(rad(a0+(a1-a0)*v))),3,16,'iron',col,flip=fl)
        half(200,362,.4,False,K);half(200,362,.375,True,'#5a3a30')
        for s in(-1,1):ext(s*.8,0,0,[(.4*cos(rad(a)),.4*sin(rad(a))) for a in range(180,361,12)],.03,'iron',K,ry=90,back=True)
        tube([(-.8,.0,.4),(.8,.0,.4)],.014,'steel','#a8acb4',6)
        with T(0,.02,-.38,0,-62):
            grid(lambda u,v:(-.8+1.6*u,.4*sin(pi*v*1.0),.4-.4*cos(pi*v)),3,14,'iron',K,flip=False);grid(lambda u,v:(-.8+1.6*u,.38*sin(pi*v),.4-.38*cos(pi*v)),3,14,'iron','#4a3a34',flip=True)
            for s in(-1,1):ext(s*.8,0,.4,[(.4*cos(rad(a)),.4*sin(rad(a))) for a in range(0,181,12)],.03,'iron',K,ry=90,back=True)
            tube([(-.4,.06,.82),(-.4,.06,.9),(.4,.06,.9),(.4,.06,.82)],.02,'chrome','#e8ecf0',8);cyl(.45,.34,.6,.08,.03,'chrome','#e8ecf0',rx=30,n=18)
        box(0,-.16,0,1.5,.02,.6,'emit','#ff5a1a',.004);[blob(rnd(-.7,.7),-.14,rnd(-.25,.25),.055,'rock',pick('#3a3034','#5a4640'),amp=.25,n=8,seed=q) for q in range(26)]
        for i in range(25):bx(-.76+i*.0633,.0,0,.012,.012,.78,'steel','#c8ccd2')
        # ribs, sausages, corn
        with T(-.45,.03,.02,8):box(0,0,0,.5,.06,.4,'wet','#8a3018',.03);[box(-.2+q*.08,.045,0,.035,.03,.42,'wet','#a84020',.012) for q in range(6)];[cyl(-.2+q*.08,.03,.2,.013,.06,'gloss','#f4e8d0',rx=90,n=8) for q in range(6)]
        for q in range(4):tube([(.02+.0*q,.06,-.24+q*.15),(.17,.075,-.27+q*.15),(.32,.06,-.24+q*.15)],.043,'glaze',pick('#b8482c','#a83c24','#c85a34'),9,sm=3)
        for q in range(3):cyl(.4+q*.13,.06,-.2,.05,.38,'food','#f0c030',rx=90,n=12);[bx(.4+q*.13,.105,-.14+t*.07,.05,.012,.012,'food','#6a3a1a') for t in range(5)]
        # thermometer, chimney
        cyl(-.9,-.05,0,.06,.02,'steel',ST,rz=90,n=8);tube([(-.72,.1,-.2),(-.95,.2,-.2),(-1.0,.6,-.2)],.075,'iron',K,12,sm=4);cyl(-1.0,.6,-.2,.11,.03,'iron',K,n=16);lathe(-1.0,.65,-.2,[(.13,0),(.02,.09)],'iron',K,16)
        cyl(0,-.2,.4,.07,.03,'chrome','#e8ecf0',rx=90,n=20);cyl(0,-.2,.428,.055,.006,'paper','#fff8e8',rx=90,n=18);box(.01,-.205,.436,.05,.01,.004,'paint',RD,.001,rz=35)
        for s in(-1,1):
            for z in(-1,1):tube([(s*.6,-.28,z*.24),(s*.66,-.84,z*.3)],.03,'iron',K,8)
        box(0,-.72,0,1.3,.04,.6,'pine','#b87c48',.01);box(0,-.32,.5,1.3,.03,.18,'pine','#c89058',.01)
    # firebox with a glowing door
    with T(1.02,.42,.0):
        box(0,0,0,.52,.52,.56,'iron','#383840',.03);box(0,.52,0,.42,.03,.44,'iron',K,.01);ext(0,.08,.29,rrect(.4,.34,.05) if False else [(-.19,0),(.19,0),(.19,.3),(-.19,.3)],.03,'iron',K,.008,holes=[[(-.13,.05),(.13,.05),(.13,.25),(-.13,.25)]]);ext(0,.13,.28,[(-.14,0),(.14,0),(.14,.2),(-.14,.2)],.01,'emit','#ff7a24');[bx(-.09+q*.06,.13,.3,.018,.2,.012,'iron',K) for q in range(4)];sph(.17,.22,.33,.022,'brass',BR,n=8)
        for s in(-1,1):box(s*.2,-.42,.0,.05,.42,.4,'iron',K,.01)
        lathe(-.02,.55,.02,[(0,0),(.14,0),(.17,.12),(.18,.12),(.16,.14)],'iron','#4a4c56',18);cyl(-.02,.64,.02,.155,.012,'syrup','#8a2414',n=16);tube([(.05,.64,.04),(.18,.9,.08)],.012,'oak',OK,6)
    # sauce, logs, bucket
    for i,(c,t) in enumerate((('#c8302c',0),('#e8b030',0),('#6a2c1c',0))):x=-.55+i*.13;cyl(x,.55,.5,.04,.13,'plastic',c,n=12);cyl(x,.68,.5,.035,.06,'plastic','#f8f0e0',r2=.006,n=10)
    for i,(x,y) in enumerate(((-1.12,.09),(-.92,.09),(-.72,.09),(-1.02,.25),(-.82,.25),(-.92,.41))):cyl(x-.12,y,.12,.088,.4,'bark',pick('#7a5638','#8a6444'),rx=90,n=12);cyl(x-.12,y,.515,.075,.012,'pine','#e0b880',rx=90,n=12)
    with T(.45,0,.4):lathe(0,0,0,[(0,0),(.12,0),(.16,.24),(.17,.24),(.14,.04)],'steel',ST,18);cyl(0,.18,0,.15,.02,'food','#3a3034',n=14);[blob(rnd(-.08,.08),.2,rnd(-.08,.08),.05,'rock','#3a3034',amp=.3,n=8,seed=q) for q in range(7)]
def L_luau():
    # a volcano that pours fruit punch
    def f(u,v):
        a=tau*u;r=.92*(1-v)**1.15+.27;r*=1+.07*sin(a*5+v*3)+.04*sin(a*11);return(sin(a)*r,1.42*v,-.08+cos(a)*r*.52)
    grid(f,56,16,'rock','#8a5a44');grid(lambda u,v:(sin(tau*u)*(.29-.05*v),1.42-.1*v,-.08+cos(tau*u)*(.15-.02*v)),40,3,'rock','#5a3a34')
    blob(0,1.36,-.08,.26,'glaze','#ff5a4a',sy=.4,sz=.6,amp=.1,n=20)
    for a,w,e in((-34,.07,1),(0,.12,1),(28,.08,1),(62,.055,.8),(-68,.05,.8)):
        def lv(u,v):
            y=max(.0,1-v*e);b=(u-.5)*2;wd=(16+30*v**2*(1 if v<.93 else .75)+5*sin(v*9+a))*w/.09;ang=a*(.75+.25*v)+b*wd/2+5*sin(v*5+a);p=f((ang%360)/360,min(y,.99));o=.02+.055*math.sqrt(max(0,1-b*b))*(1 if v<.95 else .8);n=(sin(rad(ang)),.45,cos(rad(ang)));return(p[0]+n[0]*o,p[1]+n[1]*o,p[2]+n[2]*o)
        grid(lv,9,20,'glaze',pick('#ff5a4a','#f8483e','#ff7a48'),flip=True)
    for k in range(9):t=k*2.4;blob(sin(t)*.13,1.46+.045*k,-.08+cos(t)*.08,.15-.011*k,'glaze',['#ff7a5a','#ff5a4a','#ffa060'][k%3],amp=.12,n=12,seed=k)
    for k in range(9):t=k*.7;sph(sin(t)*(.3+.05*(k%2)),1.62+.09*(k%3),-.06+cos(t)*.16,.035-.006*(k%3),'glaze','#ff8a5a',n=8)
    # punch bowl moat
    with T(0,0,.12,sz=.42):lathe(0,0,0,[(1.02,.0),(1.18,.04),(1.24,.2),(1.2,.22),(1.14,.2),(1.1,.1)],'bark','#8a5a34',44);cyl(0,.1,0,1.14,.06,'syrup','#f8405a',n=44)
    for i in range(9):a=rad(-64+i*16);x,z=sin(a)*1.06,.12+cos(a)*.445;(cyl(x,.15,z,.075,.022,'food',['#f8a030','#e8e060','#8ad040'][i%3],n=16),cyl(x,.17,z,.06,.006,'food',['#ffc860','#fff4a0','#c8f080'][i%3],n=14)) if i%2 else bx(x,.13,z,.08,.07,.08,'ice','#e8fbff',ry=i*31,rx=10)
    # umbrellas
    for x,z,c,rz in((-.42,.5,'#38b8d8',14),(.5,.48,'#f8c030',-12)):
        with T(x,.13,z,0,-8,rz):cyl(0,0,0,.008,.38,'pine','#d8a868',n=5);lathe(0,.32,0,[(.17,0),(.0,.1)],'paper',c,10,hard=20);lathe(0,.315,0,[(0,.1),(.17,0)],'paper',c,10,hard=20);[tube([(0,.424,0),(sin(q*.785)*.17,.324,cos(q*.785)*.17)],.004,'pine','#fff4e0',4) for q in range(8)]
    # torches
    for s in(-1,1):
        for j in range(2):
            x=s*(1.22-.3*j*0)-s*.0;x=s*(1.28 if j==0 else 1.0);z=.02 if j==0 else -.38;h=1.75 if j==0 else 2.0
            cyl(x,0,z,.03,h,'pine','#c89850',n=9);[tor(x,.35+q*.4,z,.031,.008,'pine','#8a6234',n=10,m=5) for q in range(4)];lathe(x,h-.02,z,[(.03,0),(.11,.18),(.12,.22),(.09,.22),(0,.18)],'straw','#b8864a',14);[tor(x,h+.04+q*.07,z,.07+q*.022,.01,'straw','#7a5030',n=14,m=5) for q in range(3)]
            for q in range(5):cyl(x+.04*sin(q*1.3),h+.17,z+.04*cos(q*1.3),.045,.14+.05*(q%3),'emit',['#ff8a2a','#ffc850'][q%2],r2=.004,n=7,rz=6*sin(q))
    # pineapples with friendly faces
    def pine(x,z,r,h,ry,c='#e8a830',mood=0):
        with T(x,0,z,ry):
            lathe(0,0,0,[(r*.6,0),(r*.95,h*.2),(r,h*.5),(r*.85,h*.82),(r*.45,h),(0,h)],'food',c,22,hard=181)
            for j in range(6):
                for i in range(11):
                    a=tau*(i+.5*(j%2))/11;t=.1+j*.15;rr=r*(.62+.4*sin(pi*(t*.85+.1)))
                    if cos(a)>.72 and 1<j<5:continue
                    if cos(a)>-.4:bx(sin(a)*rr*.96,h*t,cos(a)*rr*.96,r*.24,r*.24,r*.14,'food','#c8842a',ry=math.degrees(a),rz=45)
            for s in(-1,1):ext(s*r*.36,h*.56,r*.9,[(r*.2*cos(q*tau/10),r*.24*sin(q*tau/10)) for q in range(10)] if mood else [(-r*.22,-r*.1),(r*.22,-r*.1),(0,r*.24)],.05,'emit','#ffe070',.004)
            ext(0,h*.34,r*.95,[(-r*.5,r*.2),(-r*.25,-r*.05),(r*.25,-r*.05),(r*.5,r*.2),(r*.2,r*.12),(r*.1,r*.02),(-r*.02,r*.12),(-r*.2,r*.12)],.05,'emit','#ffe070',.004)
            for j in range(3):[leaf(0,h-.03,0,r*(1.5+.35*j),r*.42,q*51+j*24,-(38+j*20),pick('#4a9a3c','#5cb04a'),.5) for q in range(7)]
    pine(-1.0,.38,.19,.44,16);pine(1.02,.38,.17,.4,-18,'#f0b83a',1);pine(1.38,.32,.12,.28,-24,'#e8a830',1)
    # flowers and big leaves
    for s in(-1,1):
        for k in range(7):leaf(s*(.75+.05*k),.03,-.3+.02*k,rnd(.6,.85),.2,s*(10+18*k),-rnd(45,75),pick('#2f7a34','#3f9440','#4aa848'),.6)
    for k in range(15):a=-70+k*10;p=f(rad(a)/tau,.34 if k%2 else .48);flower(p[0]*1.03,p[1]+.02,(p[2]+.08)*1.06-.08,.075,['#f84a8a','#ffd040','#fff4ec','#f88a3a'][k%4],'#f8e070',rx=-35,ry=a*.6)
    with T(-1.42,0,.2,14):blob(0,.12,0,.12,'bark','#7a5030',amp=.04,n=16,flat=-.9,sy=1);cyl(0,.2,0,.09,.012,'cream','#fffaf0',n=16);tube([(0,.2,0),(.03,.36,.0),(.09,.4,.02)],.009,'plastic','#f84a8a',6);flower(-.05,.22,.06,.05,'#f84a8a')
def shut(x,y,z,r,col='#17131c',up=False,ry=0,w=.2):
    """a closed, happy eye"""
    with T(x,y,z,ry):tube([(r*cos(pi*i/6),(r if up else -r)*.7*sin(pi*i/6),0) for i in range(7)],r*w,'rubber',col,6)
def steam(x,y,z,s=1,col='#ffffff',n=5):
    for i in range(n):blob(x+.05*s*sin(i*1.7),y+i*.1*s,z,(.06+.018*i)*s*(1 if i<n-1 else .7),'cream',col,amp=.12,n=10,seed=i)
def teapot(x,y,z,r,col='#f8f4ea',c2='#d8483a',ry=0):
    with T(x,y,z,ry):
        lathe(0,0,0,[(0,0),(r*.6,0),(r*.62,r*.08),(r*.98,r*.5),(r,r*.8),(r*.8,r*1.25),(r*.5,r*1.42)],'gloss',col,30);lathe(0,r*1.4,0,[(r*.56,0),(r*.5,r*.12),(r*.2,r*.25),(0,r*.27)],'gloss',c2,24);sph(0,r*1.75,0,r*.13,'gloss',c2,n=10);tor(0,r*.8,0,r*1.0,r*.04,'gloss',c2,n=32,m=6)
        tube([(r*.85,r*.55,0),(r*1.35,r*.75,0),(r*1.55,r*1.3,0),(r*1.75,r*1.4,0)],[r*.24,r*.13,r*.1],'gloss',col,10,sm=4);tube([(-r*.75,r*1.15,0),(-r*1.35,r*1.2,0),(-r*1.4,r*.6,0),(-r*.9,r*.4,0)],r*.09,'gloss',c2,8,sm=5)
@fit(z=-.08)
def L_teahouse():
    # a tea bus: top deck for sipping, bottom deck for pouring
    RB='#cc2a24';C='#fbf2dc'
    box(0,.2,-.06,2.5,.4,.76,'gloss',RB,.07);box(0,1.02,-.06,2.5,.42,.76,'gloss',RB,.07);box(0,.99,-.06,2.54,.06,.8,'gloss',C,.02);box(0,.58,-.06,2.54,.035,.8,'gloss',C,.015)
    box(0,.6,-.38,2.46,.42,.08,'gloss',C,.02)
    for x in(-1.2,-.82,.5,1.2):box(x,.58,.27,.09,.44,.08,'gloss',RB,.02)
    box(-1.2,.58,-.1,.07,.44,.7,'gloss',RB,.02);box(1.2,.58,-.1,.07,.44,.7,'gloss',RB,.02)
    # downstairs windows and the serving hatch
    ext(-1.01,.8,.28,rrect(.27,.34,.05),.03,'emit','#ffdf9a',.004);[ext(.68+q*.33,.8,.28,rrect(.27,.34,.05),.03,'emit','#ffdf9a',.004) for q in(0,1)]
    box(-.16,.62,-.0,1.24,.38,.02,'emit','#ffcf80',.004);[box(-.16,.7+q*.15,.03,1.22,.018,.08,'oak',OK,.004) for q in(0,1)]
    for i in range(9):cyl(-.68+i*.13,.718,.04,.035,.09,'gloss',['#3a8a7a','#f0b840','#d8483a','#5a7ab8'][i%4],n=10)
    for i in range(9):cup(-.68+i*.13,.868,.04,.026,['#f8f4ea','#f0b840','#9ad0c8'][i%3])
    box(-.16,.58,.4,1.34,.045,.3,'oak','#d8a060',.012);[tube([(-.16+s*.55,.58,.46),(-.16+s*.55,.36,.32)],.016,'brass',BR,6) for s in(-1,1)]
    for i,x in enumerate((-.68,-.46,.1,.32)):cup(x,.625,.47,.05,['#f8f4ea','#9ad0c8','#f8f4ea','#f4b0b8'][i])
    teapot(-.17,.625,.38,.09,'#3a8a7a','#f0b840');[puff(.42+.07*q,.655,.33+.03*(q%2),.035,'#dca050') for q in range(2)]
    for i in range(10):grid(lambda u,v:(-.8+.128*(i+u),1.0-.13*v-.03*(v>.95)*sin(u*pi),.33+.26*v),4,5,'fabric',[RB,C][i%2],both=True,flip=True)
    # upstairs: open top, tables and seats
    box(0,1.36,-.06,2.32,.02,.6,'oak','#8a5a34',.004);
    for z,h in((.3,.13),(-.42,.13)):box(0,1.42,z,2.46,.05,.05,'gloss',RB,.02);tube([(-1.2,1.58,z),(1.2,1.58,z)],.018,'chrome','#f0f2f4',7);[cyl(-1.2+q*.4,1.44,z,.013,.14,'chrome','#f0f2f4',n=6) for q in range(7)]
    for x in(-1.2,1.2):box(x,1.42,-.06,.05,.05,.7,'gloss',RB,.02);tube([(x,1.58,.3),(x,1.58,-.42)],.018,'chrome','#f0f2f4',7)
    for i in range(3):
        x=-.88+i*.52;box(x-.15,1.38,-.06,.06,.32,.48,'leather','#2f7a70',.025);box(x-.08,1.38,-.06,.16,.13,.48,'leather','#2f7a70',.03);cyl(x+.13,1.38,-.06,.015,.2,'chrome','#f0f2f4',n=6);cyl(x+.13,1.57,-.06,.13,.018,'gloss',C,n=20);cup(x+.1,1.588,-.0,.035,'#f8f4ea');puff(x+.17,1.61,-.1,.035,'#dca050','#f8a8c0')
    with T(.78,1.38,-.06):teapot(0,0,0,.3,C,RB,0);steam(.56,.48,0,.8,n=4)
    # wheels, face of the bus at the left end
    for x in(-.78,.82):wheel(x,.2,.3,.2,.12);tube(arcp(x,.21,.33,.245,-5,185,14),.03,'gloss',C,7)
    box(-1.27,.32,-.06,.06,.22,.34,'chrome','#f0f2f4',.02);[cyl(-1.26,.46,s*.24-.06,.055,.05,'chrome','#f0f2f4',rz=90,n=16) for s in(-1,1)];box(-1.29,.18,-.06,.05,.06,.74,'chrome','#f0f2f4',.02)
    txt('TWO SUGARS',0,1.13,.33,.15,'gloss',C,.025);[ext(s*.98,1.2,.325,reg(5,.07,90,.03),.02,'gold',GO) for s in(-1,1)]
    cyl(1.33,.0,.2,.03,1.75,'iron','#24503f',n=10);cyl(1.33,1.75,.2,.16,.03,'gloss',RB,rx=90,n=26) if False else cyl(1.33,1.78,.19,.17,.03,'gloss',RB,rx=90,n=26);tor(1.33,1.78,.222,.15,.012,'gloss',C,rx=90,n=26,m=5);txt('SIP',1.33,1.75,.222,.07,'gloss',C,.012);cyl(1.33,0,.2,.1,.05,'iron','#24503f',n=16)
def roll(x,y,z,r,l,col,c2,c3,ry=0,rx=90,rz=0):
    """a rolled carpet lying towards the camera"""
    with T(x,y,z,ry,rx,rz):
        cyl(0,-l/2,0,r,l,'fabric',col,n=26,b=.01)
        for t,w,c in((.86,.05,c2),(.74,.03,c3),(.5,.12,c2),(.26,.03,c3),(.14,.05,c2)):lathe(0,-l/2+l*t-w/2,0,[(r+.004,0),(r+.004,w)],'fabric',c,26)
        for k in range(8):a=tau*k/8;ext(sin(a)*(r+.004),0,cos(a)*(r+.004),reg(4,r*.3),.01,'fabric',c3,.002,ry=math.degrees(a))
        q=[(r*.93*(1-i/42)*sin(i*.42),l/2+.004,r*.93*(1-i/42)*cos(i*.42)) for i in range(40)];tube(q,r*.05,'fabric',c2,5)
        for k in range(0):a=tau*k/14;bx(sin(a)*r*.93,l/2-.005,cos(a)*r*.93,.012,.03,.012,'fabric','#f8ecd0')
def mosaic(x,y,z,r,cols,sy=1.15):
    """a hanging lamp of coloured glass; y is the middle"""
    sph(x,y,z,r*.9,'emit',cols[0],sy=sy,n=16)
    for j in range(1,7):
        t=pi*j/7;n=max(5,int(13*sin(t)))
        for i in range(n):
            a=tau*(i+.5*(j%2))/n
            if cos(a)<-.35:continue
            d=(sin(t)*sin(a),-cos(t),sin(t)*cos(a));ext(x+d[0]*r*.93,y+d[1]*r*.93*sy,z+d[2]*r*.93,reg(4,r*.23) if (i+j)%2 else reg(3,r*.2),.015,'emit' if (i+j)%3 else 'glaze',cols[(i+j)%len(cols)],.003,ry=math.degrees(a),rx=math.degrees(t)-90)
    for t in(-.62,.62):tor(x,y+r*sy*t,z,r*.76,r*.06,'brass',BR,n=22,m=6)
    tor(x,y,z,r*.97,r*.05,'brass',BR,n=26,m=6);lathe(x,y+r*sy*.8,z,[(r*.6,0),(r*.3,r*.25),(r*.12,r*.5)],'brass',BR,16);lathe(x,y-r*sy*1.35,z,[(0,0),(r*.1,r*.1),(r*.4,r*.5)],'brass',BR,14);tube([(x,y-r*sy*1.3,z),(x,y-r*sy*1.75,z)],[r*.05,r*.1],'fabric','#c8302c',6)
def L_bazaar():
    # carpets, lamps and brass
    CC=[('#a82030','#f0c060','#1f4a6a'),('#1f5a7a','#f0b848','#e8e0c8'),('#6a2a6a','#f0a0a0','#f0c060'),('#2f7a5a','#f4e0b0','#c8482c'),('#d8782c','#7a1f3a','#fbe8c0'),('#24306a','#d8483a','#f0c868')]
    k=0
    for j,n in enumerate((4,3,2)):
        for i in range(n):roll((i-(n-1)/2)*.4+.06,.2+j*.345,.02,.195,.9-.08*j,*CC[(i*2+j*3)%6]);k+=1
    # a carpet hung behind
    grid(lambda u,v:(-.8+1.6*u,2.02-1.7*v,-.45+.02*sin(u*14)),14,8,'fabric','#8a1c30',flip=True)
    for q,c in((.94,'#f0c060'),(.86,'#1f4a6a'),(.7,'#f0c060')):
        w=.8*q;y0=2.02-1.7*(1-q)*.5-.0;y1=2.02-1.7+1.7*(1-q)*.5
        for a,b,cx,cy in((w*2,.05,0,y0-.05),(w*2,.05,0,y1),):box(cx,cy,-.425,a,b,.012,'fabric',c,.002)
        for s in(-1,1):box(s*(w-.025),y1,-.425,.05,y0-y1,.012,'fabric',c,.002)
    for x in(-.34,0,.34):ext(x,1.63,-.42,reg(8,.15,22.5,.08),.014,'fabric','#f0c060',.002);ext(x,1.63,-.41,reg(4,.07),.014,'fabric','#1f4a6a',.002)
    for i in range(27):bx(-.78+i*.06,2.02,-.44,.02,.06,.02,'fabric','#f8ecd0')
    # frame and lamps
    for s in(-1,1):box(s*1.3,0,-.36,.1,2.28,.1,'oak',DW,.02);sph(s*1.3,2.32,-.36,.07,'brass',BR,n=12)
    box(0,2.12,-.36,2.8,.1,.12,'oak',DW,.02);[tube([(s*1.0,2.16,-.36),(s*1.0,2.18,.14)],.025,'iron',IR,7) for s in(-1,1)]
    for x,y,z,r,c in((-1.08,1.66,.12,.2,('#ff5a3a','#ffc040','#ffe8b0','#ff8a30')),(1.08,1.6,.12,.22,('#30b0e0','#60e0d0','#fff0c0','#4a70e8')),(-1.1,1.12,.0,.13,('#a060e0','#ff80c0','#ffe0b0')),(1.12,1.0,.02,.13,('#50c860','#f0e060','#fff4c0')),(-.68,1.9,-.12,.13,('#40c0a0','#ffe070','#ff9050')),(.68,1.9,-.12,.13,('#ff6090','#ffd070','#ffb050'))):
        mosaic(x,y,z,r,c);top=2.16;tube([(x,y+r*1.4,z),(x,top,z if abs(x)>.9 else -.34)],.006,'brass',BR,5)
    # upright rolls in a pot at the left
    for i,(x,z,h) in enumerate(((-1.16,-.06,.95),(-1.3,.1,.8),(-1.02,.12,.7))):roll(x,h/2+.02,z,.09,h,*CC[(i*2+1)%6],rx=0,rz=[-4,8,-9][i])
    # brass trays and spices
    with T(1.1,0,.26):
        cyl(0,0,0,.05,.36,'brass',BR,n=12);cyl(0,0,0,.15,.03,'brass',BR,n=20);lathe(0,.36,0,[(0,0),(.3,0),(.34,.03),(.33,.03),(.3,.012),(0,.012)],'brass','#f0c860',36);[tor(0,.374,0,q,.005,'copper',CU,n=30,m=4) for q in(.1,.18,.25)]
        lathe(-.08,.375,-.04,[(0,0),(.07,0),(.09,.07),(.06,.14),(.03,.18),(.045,.22),(0,.26)],'copper',CU,18);tube([(-.02,.46,-.04),(.08,.5,-.04),(.1,.6,-.04)],[.02,.01],'copper',CU,7,sm=3);[lathe(.1+.08*sin(q*2.1),.375,.1+.07*cos(q*2.1),[(0,0),(.022,0),(.018,.03),(.028,.07),(.024,.07),(0,.05)],'glassd',['#c8302c','#2f8a6a','#e8a030'][q],10) for q in range(3)]
    for i,(x,c) in enumerate(((-.78,'#e89a1c'),(-.45,'#c83020'),(-.12,'#e8c838'),(.21,'#7a9a3a'),(.54,'#8a4a2c'))):lathe(x,0,.52,[(0,0),(.12,0),(.15,.12),(.17,.16),(.13,.16)],'fabric','#e0cca0',18,wob=.03);lathe(x,.12,.52,[(.14,0),(.07,.12),(0,.22)],'food',c,18)
    with T(-1.32,.0,.44,20):cyl(0,.28,0,.24,.02,'brass','#f0c860',rx=72,n=32);tor(0,.285,.01,.22,.012,'copper',CU,rx=72,n=30,m=5);ext(0,.285,.02,reg(8,.13,0,.06),.012,'copper',CU,.003,rx=-18)
@fit(z=-.04)
def L_dungeon():
    # a gate, and the dragon who was meant to guard it
    SC=('#8a8894','#9a98a4','#7a7884','#a4a2ac')
    for s in(-1,1):
        for j in range(9):
            for i in range(2):
                o=.1*(j%2);x=s*(.86+i*.3+o*.5)
                bx(x,j*.235,-.36,.0+.29,.228,.34,'stone',pick(*SC)) if False else box(x,j*.235,-.36,.295,.228,.34+.03*rnd(0,1),'stone',pick(*SC),.025)
        [box(s*(.86+i*.3),2.13,-.36,.2,.18,.36,'stone',pick(*SC),.025) for i in range(2)]
    n=9
    for i in range(n):
        a=pi*(i+.5)/n
        with T(cos(a)*.8,1.3+sin(a)*.62,-.34,0,0,math.degrees(a)-90):box(0,-.06,0,.3,.26,.4,'stone',pick('#b0aeb8','#a09eaa'),.03)
    for i in range(6):box(-.62+i*.25,2.03,-.38,.24,.16,.3,'stone',pick(*SC),.025)
    for i in range(3):box(-.45+i*.45,2.19,-.36,.24,.17,.34,'stone',pick(*SC),.025)
    ext(0,0,-.5,arch(1.44,1.9),.02,'paint','#1c1a26')
    # portcullis, half up
    for i in range(7):
        x=-.6+i*.2;t=1.32+math.sqrt(max(0,.72**2-x*x))*.8;y=.62;cyl(x,y,-.3,.028,t-y,'iron',IR,n=8);cyl(x,y-.14,-.3,.002,.14,'iron','#5a5c66',r2=.04,n=6)
    for y in(.8,1.05,1.3,1.55):cyl(-.68,y,-.28,.022,1.36,'iron',IR,rz=-90,n=8);[dot(-.6+i*.2,y,-.255,.022,'iron','#6a6c78',rx=90) for i in range(7)]
    # torches, chain and shield
    for s in(-1,1):
        x=s*1.0;tube([(x,1.25,-.16),(x,1.2,.0),(x,1.32,.04)],.02,'iron',IR,6);lathe(x,1.32,.04,[(.02,0),(.07,.13),(.05,.13)],'iron',IR,12);[cyl(x+.03*sin(q*1.3),1.42,.04+.03*cos(q*1.3),.04,.16+.06*(q%3),'emit',['#ff8a2a','#ffc850'][q%2],r2=.004,n=7) for q in range(5)]
        [tor(s*.68,1.98-q*.075,-.12,.032,.01,'iron','#6a6c78',rx=90 if q%2 else 0,ry=0 if q%2 else 90,rz=0 if q%2 else 90,n=10,m=5) for q in range(9)] if False else None
        ext(x,1.72,-.15,[(-.15,.16),(.15,.16),(.15,-.02),(0,-.2),(-.15,-.02)],.04,'gloss',['#c8302c','#2f6ab0'][s>0],.012);[box(x+q*.05,1.62,-.115,.018,.2,.02,'gold',GO,.004) for q in(-1,0,1)];cyl(x,1.6,-.12,.016,.1,'gold',GO,n=6);box(x,1.7,-.11,.13,.02,.02,'gold',GO,.004)
    # the dragon
    G='#5ab86a';G2='#f4e8a0';P='#f08a4a'
    q=[(-1.02,.08,.44),(-1.22,.1,.26),(-1.05,.16,.04),(-.62,.3,-.02),(-.1,.36,-.05),(.34,.32,.0),(.62,.32,.12)];tube(q,[.03,.09,.15,.27,.31,.26,.17],'fabric',G,18,sm=5)
    ext(-.96,.09,.52,[(-.09,0),(0,-.09),(.1,.0),(.02,.12)],.05,'fabric',P,.012,ry=30)
    qq=np.array(q)
    for i in range(12):
        t=i/11*5.6;j=int(t);f=t-j;p=qq[j]*(1-f)+qq[min(j+1,6)]*f;r=np.interp(t,range(7),[.03,.09,.15,.27,.31,.26,.17]);ext(p[0],p[1]+r*.93,p[2],[(-r*.4,0),(r*.4,0),(r*.1,r*.55+.02)],.03,'fabric',P,.008,back=True)
    with T(.78,.3,.24,-6,8,-4):
        sph(0,0,0,.25,'fabric',G,sx=1.1,sy=.9,n=24);sph(0,-.06,.2,.17,'fabric','#74cc80',sx=1.1,sy=.75,n=20);[dot(s*.06,.03,.33,.018,'rubber','#2a5a38',rx=60) for s in(-1,1)];[shut(s*.12,.07,.215,.05,w=.22,ry=s*20) for s in(-1,1)];tube([(-.1,-.1,.33),(0,-.125,.36),(.1,-.1,.33)],.009,'rubber','#2a5a38',5,sm=2)
        for s in(-1,1):tube([(s*.12,.18,-.03),(s*.17,.3,-.08),(s*.15,.38,-.14)],[.045,.03,.01],'fabric',G2,8,sm=2);ext(s*.27,.08,-.05,[(0,-.05),(s*.18,.08),(0,.09)][::1],.04,'fabric',P,.01,ry=-s*20);sph(s*.17,-.02,.17,.04,'fabric','#f8a0a0',sz=.4,n=8)
        [sph(.24+.09*i,.2+.12*i,.1,.001,'cream','#ffffff',n=6) for i in range(0)]
    for s,x,z in((1,-.3,.02),(-1,.12,-.12)):
        with T(x,.6,z,8,-18):ext(0,0,0,[(0,-.05),(-.16,.42),(-.34,.3),(-.42,.42),(-.52,.2),(-.66,.22),(-.4,-.02)] if s>0 else [(0,-.05),(.1,.44),(.28,.32),(.38,.42),(.48,.2),(.6,.2),(.38,-.02)],.04,'fabric',P,.012,back=True)
    # the cake it hugs
    with T(.12,0,.32):
        cyl(0,0,0,.26,.03,'gold',GO,n=28);cyl(0,.03,0,.22,.17,'cream','#f8a8c4',n=30,b=.03);[tube([(sin(a)*.222,.18,cos(a)*.222),(sin(a)*.232,.12-.03*(k%2),cos(a)*.232)],[.03,.02],'cream','#fffaf2',7) for k,a in enumerate([tau*i/14 for i in range(14)])];cyl(0,.18,0,.215,.035,'cream','#fffaf2',n=30,b=.015);[sph(sin(a)*.15,.235,cos(a)*.15,.032,'glaze','#e02838',n=8) for a in [tau*i/7 for i in range(7)]];cyl(0,.21,0,.014,.12,'cream','#6ac0e8',n=8);sph(0,.35,0,.018,'emit','#ffd060',sy=1.7,n=7)
    tube([(-.32,.32,.16),(-.26,.16,.42),(-.06,.12,.56),(.08,.13,.58)],[.1,.085,.08],'fabric',G,12,sm=4);tube([(.5,.28,.14),(.5,.13,.38),(.34,.11,.55),(.2,.12,.59)],[.1,.085,.08],'fabric',G,12,sm=4)
    for x in(.06,.23):[dot(x+(k-1)*.04,.11,.65,.022,'fabric',G2,rx=90) for k in range(3)]
    for i,(x,y,z,sz) in enumerate(((1.02,.75,.24,.1),(1.14,.95,.2,.14),(1.24,1.2,.15,.18))):txt('Z',x,y,z,sz,'emit','#d8ecff',.03,rz=-10+i*8)
    for i in range(18):cyl(-.5+rnd(-.4,.35),.0+.012*(i%3),.5+rnd(-.06,.1),.035,.012,'gold',GO,n=10)
    for i in range(7):blob(rnd(-1.4,1.4),.03,rnd(-.1,.1),rnd(.05,.09),'moss','#6a9a4a',sy=.4,amp=.3,n=8,seed=i)
@fit(z=-.05)
def L_zombie():
    # the slop machine
    GR='#7ae83a';M='#5a7a78'
    box(0,0,-.05,2.6,.14,.92,'corr','#6a6e74',.02);[bx(-1.28+i*.107,.02,.413,.055,.1,.01,'paint','#e8c030' if i%2 else '#22222a') for i in range(25)]
    # vat
    with T(-.05,.14,.02):
        lathe(0,0,0,[(.44,0),(.56,.1),(.6,.4),(.56,.72),(.62,.76),(.62,.82),(.53,.82),(.5,.7)],'worn','#8a9a98',40);cyl(0,.68,0,.53,.05,'glaze',GR,n=36);[tor(0,y,0,.6,.02,'iron',IR,n=40,m=6) for y in(.14,.6)];[dot(sin(tau*k/20)*.6,.4,cos(tau*k/20)*.6,.022,'iron',IR,ry=360*k/20,rx=90) for k in range(20)]
        for k in range(13):a=k*2.4;r=.1+.032*k;sph(sin(a)*r,.73,cos(a)*r,rnd(.05,.12),'glaze',pick(GR,'#a0ff5a','#5ac82a'),sy=.7,n=12)
        for k,a in enumerate((-58,-24,8,40)):l=[.22,.42,.26,.34][k];tube([(sin(rad(a))*.5,.8,cos(rad(a))*.5),(sin(rad(a))*.63,.82,cos(rad(a))*.63),(sin(rad(a))*.64,.8-l,cos(rad(a))*.62)],[.13,.085,.05,.042],'glaze',GR,10,sm=4);sph(sin(rad(a))*.63,.79-l,cos(rad(a))*.62,.055,'glaze',GR,sy=1.35,n=10);sph(sin(rad(a+9))*.61,.79,cos(rad(a+9))*.6,.08,'glaze',GR,sy=.8,n=10)
        for x,z in((-.24,.1),(.22,.16),(.02,-.22)):cauli(x,.76,z,.12)
        tube([(.28,.7,-.05),(.5,1.25,-.12)],.025,'oak',OK,8);sph(.5,1.26,-.12,.04,'oak',OK,n=8)
        ext(0,.13,.585,rrect(.5,.2,.03),.03,'emit','#c8ff7a',.004,rx=-6) if False else None
    # tower and pipes behind
    with T(-1.0,.14,-.16):
        cyl(0,0,0,.27,1.35,'worn',M,n=30);lathe(0,1.35,0,[(.27,0),(.22,.12),(.09,.2),(.07,.26)],'worn',M,30);[tor(0,y,0,.275,.018,'iron',IR,n=30,m=6) for y in(.1,.7,1.3)]
        ext(0,.75,.25,rrect(.17,.72,.08),.05,'iron',IR,.012);ext(0,.62,.275,rrect(.12,.42,.06),.02,'emit',GR,.004);ext(0,.92,.275,rrect(.12,.18,.05),.012,'glass','#d0ffe0')
        [sph(rnd(-.03,.03),.45+q*.1,.29,.016,'emit','#e8ffb0',n=6) for q in range(4)]
    tube([(-1.0,1.7,-.16),(-1.0,1.95,-.16),(-.55,1.95,-.2),(-.2,1.95,-.2),(-.2,1.5,-.05),(-.2,1.25,.0)],.075,'copper',CU,12,sm=3);cyl(-.2,1.2,.0,.1,.08,'iron',IR,n=16);cyl(-.2,.85,.0,.04,.36,'glaze',GR,r2=.05,n=10);[tor(x,1.95,-.19,.085,.016,'iron',IR,rz=90,n=14,m=6) for x in(-.75,-.45)]
    with T(1.0,.14,-.14):
        box(0,0,0,.58,.95,.46,'corr','#8a5a7a',.03);box(0,.95,0,.64,.05,.52,'iron',IR,.015)
        for i,(x,y) in enumerate(((-.14,.72),(.14,.72))):cyl(x,y,.23,.095,.03,'brass',BR,rx=90,n=22);cyl(x,y,.258,.078,.006,'paper','#f8f4dc',rx=90,n=20);box(x+.015,y-.005,.267,.07,.012,.005,'paint',RD,.001,rz=[50,130][i])
        for i in range(6):sph(-.18+.15*(i%3)*1.2,.5-.13*(i//3),.24,.035,'emit',['#ff4a3a','#ffc030','#7aff4a'][(i*2+i//3)%3],n=10)
        box(-.12,.08,.24,.2,.16,.03,'iron',IR,.008);[bx(-.19+.047*q,.1,.258,.02,.12,.01,'emit','#ffb040') for q in range(4)]
        cyl(.15,.17,.23,.05,.03,'iron',IR,rx=90,n=12);tube([(.15,.17,.26),(.17,.38,.36)],.018,'steel',ST,7);sph(.17,.4,.37,.045,'gloss',RD,n=10)
        tube([(-.29,.5,.0),(-.42,.45,.0),(-.5,.25,.05)],.05,'copper',CU,10,sm=4)
        # hopper of cauliflower
        for a in range(4):
            with T(0,1.0,0,a*90):grid(lambda u,v:((u-.5)*(.3+.36*v),.32*v,.15+.18*v),3,3,'worn','#a8b0b0');grid(lambda u,v:((u-.5)*(.28+.36*v),.32*v,.14+.18*v),3,3,'worn','#7a8484',flip=True)
        for q in(( -.14,1.32,.1),(.15,1.32,.08),(0,1.32,-.14),(0,1.46,.03)):cauli(*q,.15)
    # sign
    [cyl(s*.62+.02,1.3,-.44,.025,.9,'iron',IR,n=7) for s in(-1,1)] if False else None
    box(.46,1.62,-.4,1.3,.56,.06,'worn','#4a5250',.02);[cyl(x,.14,-.42,.03,1.6,'iron',IR,n=8) for x in(-.1,.9)];txt('BRAINS',.48,1.88,-.36,.2,'emit','#b8ff5a',.03);txt('(CAULIFLOWER)',.48,1.7,-.36,.08,'paint','#f8f4e0',.015,'crumb-bold');[sph(.46+x*.63,1.65+.25*k,-.36,.028,'emit','#ffb040',n=7) for x in(-1,1) for k in range(3)]
    # tins and puddles
    for x,z in((-1.18,.38),(-.88,.42)):cyl(x,.14,z,.09,.2,'worn','#a8b0b0',n=18);cyl(x,.17,z,.093,.14,'paper','#7ac83a',n=18,cap=False);cyl(x,.33,z,.075,.015,'glaze',GR,n=16);ext(x,.24,z+.095,reg(5,.05,90,.022),.01,'paint','#f8f4e0',.002)
    with T(.66,0,.5):blob(0,.02,0,.22,'glaze',GR,sy=.12,sz=.5,amp=.3,n=16);sph(-.05,.04,.02,.03,'glaze','#a0ff5a',n=8)
    lathe(.62,.14,.3,[(0,0),(.07,0),(.13,.07),(.12,.075),(0,.05)],'gloss','#f8f4ea',18);cyl(.62,.195,.3,.1,.012,'glaze',GR,n=14)
def cauli(x,y,z,r):
    for k in range(7):a=k*2.4;q=r*.32*k**.5*.8;blob(x+sin(a)*q,y+r*.35-(q*q)/r*.5,z+cos(a)*q,r*.42,'food',pick('#fdf6e0','#f4ecd0'),amp=.3,f=4,n=10,seed=k)
    for k in range(5):leaf(x,y-r*.35,z,r*1.35,r*.8,k*72+20,-38,pick('#7ab04a','#8cc058'),-.5,n=3)
@fit(z=-.06)
def L_mummy():
    # a golden cat with bandage rolls and cookie jars
    SA='#e0c088';BL='#2456a8'
    box(0,0,-.05,1.7,.2,.98,'sandst',SA,.02);box(0,.2,-.05,1.5,.2,.9,'sandst','#ecd09a',.02);box(0,.392,-.05,1.54,.03,.94,'gold',GO,.008)
    for i in range(9):
        x=-.64+i*.16;g=i%5;y=.3
        if g==0:cyl(x,y,.395,.035,.02,'paint',BL,rx=90,n=12);[box(x+s*.0,y-.07,.4,.016,.05,.01,'paint',BL,.002) for s in(0,)]
        elif g==1:ext(x,y,.405,[(-.05,-.04),(.05,-.04),(0,.05)],.012,'paint','#c8482c',.003)
        elif g==2:[tube([(x-.05+.025*q,y+.02*(-1)**q+k,.402) for q in range(5)],.007,'paint','#2a8a80',5) for k in(-.03,.02)]
        elif g==3:ext(x,y,.405,[(-.05,0),(-.01,.025),(.03,.005),(.055,.025),(.055,-.025),(.03,-.005),(-.01,-.025)],.012,'paint',BL,.003)
        else:ext(x,y,.405,reg(4,.045,90),.012,'paint','#c8482c',.003);dot(x,y,.41,.015,'gold',GO,rx=90)
    G='#f0b430'
    with T(0,.415,-.1,s=1.17):
        sph(0,.3,-.2,.33,'gold',G,sx=.95,sy=.95,sz=.85,n=26);sph(0,.42,.02,.27,'gold',G,sy=1.2,sz=.8,n=24)
        for s in(-1,1):tube([(s*.17,.13,-.05),(s*.18,.09,.2),(s*.18,.085,.42)],[.12,.09,.085],'gold',G,14,sm=3);sph(s*.18,.08,.44,.1,'gold',G,sy=.8,n=14);[tube([(s*.18+k*.035,.12,.5),(s*.18+k*.04,.06,.535)],.006,'rubber','#7a4a14',4) for k in(-1,1)];[tor(s*.18,.09,.26+k*.06,.098,.014,'gloss',[BL,'#c8482c'][k],rx=90,n=18,m=5) for k in(0,1)];sph(s*.3,.14,-.24,.17,'gold',G,sx=.7,n=14)
        lathe(0,.6,.0,[(.31,0),(.29,.05),(.16,.13)],'gloss',BL,28);[tor(0,.6+.035*k,.0,.312-.03*k,.014,'gloss' if k%2 else 'gold',['#c8482c',G,'#2a9a90'][k],n=30,m=5) for k in range(3)]
        # headdress: gold and blue stripes
        with T(0,.98,.02):
            for s in(-1,1):
                for k in range(1,8):
                    y=.24-k*.085;w=.2+.2*sin(min(1,k/6)*pi/2);box(s*w*.62,y-.07,-.08+.016*k,w*.95,.088,.2,'gloss' if k%2 else 'gold',BL if k%2 else G,.02,rz=-s*(18-k*3))
                for k in range(4):box(s*.25,-.4-k*.065,.13+.02*0,.15-.01*k,.066,.1,'gloss' if k%2 else 'gold',BL if k%2 else G,.015)
            cathead(0,0,.12,.27,G,'#f8d060',0,4,0,'gold',False);[tube([(s*.11,.035,.36),(s*.2,.04,.33),(s*.27,.0,.24)],.012,'gloss',BL,6) for s in(-1,1)];tube([(0,.2,.33),(0,.32,.38),(.0,.36,.34)],[.03,.022,.028],'gold',G,8,sm=3);sph(0,.375,.36,.022,'gloss','#c8302c',n=8)
            for s in(-1,1):[tube([(s*.08,-.07-k*.02,.36),(s*.28,-.05-k*.045,.31)],.005,'rubber','#7a4a14',4) for k in(0,1)]
        cyl(0,.6,.27,.035,.16,'gloss',BL,r2=.05,n=10)
        tube([(.2,.1,-.42),(.5,.08,-.3),(.52,.08,.05),(.46,.12,.2)],[.06,.05,.06],'gold',G,10,sm=4)
    # obelisks
    for s in(-1,1):
        with T(s*1.14,0,-.3):box(0,0,0,.4,.14,.36,'sandst',SA,.02);lathe(0,.14,0,[(.2,0),(.145,1.5),(0,1.76)],'sandst','#ecd09a',4,ry=45,hard=20);lathe(0,1.63,0,[(.15,0),(0,.28)],'gold',G,4,ry=45);[ (ext(0,.42+k*.27,.13-.0125*k,[reg(3,.055),reg(4,.05,90),[(-.055,0),(0,.03),(.055,0),(0,-.03)],reg(5,.055,90,.03)][k],.02,'paint',['#c8482c',BL,'#2a8a80','#c8482c'][k],.003)) for k in range(4)]
    # cookie jars
    for i,x in enumerate((-1.18,-.84,.84,1.18)):
        with T(x,0,.3-.06*(abs(x)>1)):
            lathe(0,0,0,[(0,0),(.1,0),(.15,.12),(.155,.26),(.12,.36),(.1,.38)],'gloss','#fbf0d8',22);[tor(0,y,0,r,.012,'gloss',['#c8482c',BL,'#2a8a80','#e8a020'][i],n=22,m=5) for y,r in((.08,.138),(.3,.15))];ext(0,.2,.15,rrect(.16,.09,.02),.02,'gold',G,.004)
            [dot(sin(q*1.5)*.03,.2+cos(q*1.5)*.0,.16,.0001,'food','#ffffff') for q in range(0)]
            if i==0:cathead(0,.46,.0,.1,'#fbf0d8','#ffffff',0,-5,0,'gloss',False)
            elif i==1:sph(0,.46,0,.1,'gloss','#fbf0d8',n=14);cyl(0,.45,.08,.03,.09,'gloss','#e8a020',r2=.004,rx=100,n=8);eyes(0,.48,.085,.045,.014)
            elif i==2:cyl(0,.38,0,.11,.03,'gloss','#fbf0d8',n=18);[cyl(rnd(-.03,.03),.41+q*.025,rnd(-.03,.03),.075,.024,'bread','#c88a4a',n=12) for q in range(4)];[dot(.02*q,.51,.03*(q%2),.012,'food','#4a2a18',n=5) for q in(-1,0,1)]
            else:sph(0,.46,0,.1,'gloss','#fbf0d8',n=14);[sph(s*.07,.54,0,.035,'gloss','#fbf0d8',n=8) for s in(-1,1)];sph(0,.44,.085,.045,'gloss','#f8dcb8',n=8);eyes(0,.485,.085,.04,.013);sph(0,.455,.125,.014,'gloss','#3a2018',n=6)
    # bandage rolls
    def roll_(x,y,z,r,w,rz=0,rx=0,ry=0):
        with T(x,y,z,ry,rx,rz):lathe(0,0,0,[(r*.35,0),(r,0),(r,w),(r*.35,w),(r*.35,0)],'fabric','#f6eed8',22);[tor(0,w,0,r*q,.005,'fabric','#d8c8a0',n=18,m=4) for q in(.5,.68,.85)]
    roll_(-.52,.4,.3,.09,.13);roll_(-.5,.53,.3,.08,.12);roll_(.56,.4,.28,.1,.14);roll_(-.5,.1,.52,.1,.13,ry=20,rx=90)
    grid(lambda u,v:(-.38+.95*u,.014+.02*abs(sin(u*9)),.52+.05*sin(u*5)+.1*(v-.5)),22,3,'fabric','#f6eed8',flip=True)
    grid(lambda u,v:(.56+.07*(v-.5)*1.4,.46-.45*min(1,u*1.2),.385+.035*sin(min(1,u*1.2)*pi)+.12*max(0,u-.8)),12,3,'fabric','#f6eed8',both=True)
    for i in range(20):cyl(rnd(-1.4,1.4),.0+.008*(i%2),rnd(.42,.56),.032,.012,'bread' if i%3 else 'gold',pick('#c88a4a','#b87838') if i%3 else GO,n=10)
@fit(z=-.04)
def L_alien():
    # three legs, one enormous breakfast
    PU='#6a4a9a';TE='#38d8b8';ME='#8a90b0'
    cyl(0,0,-.05,.62,.08,'plastic','#3a3458',n=36);tor(0,.085,-.05,.56,.02,'emit','#5affc8',n=40,m=6)
    for a in(0,125,235):
        s,c=sin(rad(a)),cos(rad(a));tube([(s*.2,1.0,-.05+c*.18),(s*.62,.9,-.05+c*.36),(s*.86,.45,-.05+c*.46),(s*.78,.03,-.05+c*.44)],[.09,.075,.06,.05],'plastic',PU,12,sm=5);cyl(s*.78,0,-.05+c*.44,.12,.05,'rubber','#2a2440',n=16);sph(s*.84,.62,-.05+c*.45,.09,'chrome','#e0e8f8',n=14)
    # cradle and great egg
    lathe(0,.6,-.05,[(.06,0),(.12,.05),(.2,.1),(.42,.3),(.52,.42),(.56,.42),(.5,.3),(.3,.1)],'plastic',PU,40);tor(0,1.02,-.05,.545,.035,'chrome','#e0e8f8',n=44,m=8)
    [sph(sin(tau*k/14)*.55,1.02,-.05+cos(tau*k/14)*.55,.03,'emit',['#ff6ad8','#5affc8'][k%2],n=8) for k in range(14)]
    def egg(x,y,z,r,c,sp,n=26,k=9,fam='emit'):
        pr=[(r*sin(t)*(1-.16*cos(pi-t)*-1*.0)*(1 if t<pi/2 else .92+.08*sin(t)),-r*1.0*cos(t) if t<pi/2 else -r*1.38*cos(t)) for t in [pi*i/14 for i in range(15)]];lathe(x,y,z,pr,fam,c,n,hard=181)
        for i in range(k):
            t=rnd(.7,2.5);a=rnd(-1.5,1.5);d=(sin(t)*sin(a),-cos(t)*(1 if t<pi/2 else 1.38),sin(t)*cos(a));dot(x+d[0]*r*.97,y+d[1]*r*.985,z+d[2]*r*.97,r*rnd(.1,.2),fam,sp,rx=math.degrees(t)-0,ry=math.degrees(a),sy=.35,n=9)
    egg(0,1.22,-.05,.35,'#c8ff6a','#6ae03a',30,16);lathe(0,1.04,-.05,[(.5,0),(.53,.16),(.5,.5),(.36,.82),(.16,1.0),(0,1.04)],'glass','#c0fff0',36)
    cyl(0,2.07,-.05,.09,.05,'chrome','#e0e8f8',n=18);sph(0,2.17,-.05,.06,'emit','#ff6ad8',n=12);tor(0,2.17,-.05,.13,.01,'chrome','#e0e8f8',rx=18,n=22,m=5)
    [tube([(s*.5,1.2,-.05),(s*.47,1.7,-.05),(s*.09,2.08,-.05)],.016,'chrome','#e0e8f8',6,sm=5) for s in(-1,1)]
    # side pods on hoses
    for i,(x,z,r,c,sp) in enumerate(((-1.12,.12,.2,'#ff9ae0','#e040a0'),(1.12,.12,.2,'#8ae8ff','#30a0e8'),(-.98,-.36,.17,'#ffe070','#f0a030'),(1.0,-.36,.17,'#d0a0ff','#8a50e0'))):
        lathe(x,0,z,[(r*1.25,0),(r*1.3,.04),(r*.5,.12),(r*.42,.24+(i>1)*.42),(r*1.0,.36+(i>1)*.42),(r*1.12,.42+(i>1)*.42),(r*.9,.4+(i>1)*.42)],'plastic',PU,26);yy=.5+(i>1)*.42;egg(x,yy+.04,z,r*.8,c,sp,18,7);lathe(x,yy-.08,z,[(r*1.05,0),(r*1.08,.12),(r*.9,.36),(r*.4,.5),(0,.52)],'glass','#c0fff0',22);cyl(x,yy+.43,z,.035,.05,'chrome','#e0e8f8',n=10)
        s=1 if x>0 else -1;q=[(x,yy+.46,z),(x-s*.05,yy+.75,z*.6),(s*.62,1.18+.1*(i>1),-.05),(s*.52,1.02,-.05)];tube(q,.035,'rubber','#4ad0b0',9,sm=6)
        [tor(x,.1+.1*k,z,r*.55,.012,'emit',c,n=16,m=5) for k in range(1)]
    # control stand: buttons and a side of toast
    with T(-.42,0,.42,14):
        cyl(0,0,0,.04,.5,'chrome','#e0e8f8',n=10);cyl(0,0,0,.12,.03,'plastic','#3a3458',n=16)
        with T(0,.52,0,0,28):box(0,0,0,.42,.05,.28,'plastic',ME,.03);[sph(-.13+.13*(k%3),.055,-.06+.11*(k//3),.032,'emit',['#ff5a4a','#ffd040','#5aff7a','#5ac8ff','#ff6ad8','#ffffff'][k],n=8) for k in range(6)]
    with T(.42,0,.44,-12):
        cyl(0,0,0,.04,.42,'chrome','#e0e8f8',n=10);cyl(0,0,0,.12,.03,'plastic','#3a3458',n=16);cyl(0,.42,0,.2,.025,'chrome','#e0e8f8',n=24)
        for q in range(4):ext(-.08+q*.045,.53,-.02,[(-.07,-.08),(.07,-.08),(.07,.03),(.085,.06),(.05,.085),(-.05,.085),(-.085,.06),(-.07,.03)],.025,'bread','#d89a50',.006,ry=74,back=True)
        lathe(.1,.445,.08,[(0,0),(.04,0),(.02,.03),(.05,.08),(.045,.08)],'gloss','#ff9ae0',12);sph(.1,.53,.08,.042,'cream','#fffaf0',sy=1.2,n=10)
    tube([(0,.05,.36),(0,.28,.45)],.03,'chrome','#e0e8f8',8)
    with T(0,.34,.48,0,-34):ext(0,0,0,rrect(.6,.26,.06),.04,'plastic','#2a2440',.01);txt('EGGS',0,-.065,.025,.13,'emit','#8affd0',.015)
@fit(z=-.05)
def L_gingerhouse():
    # the front of a gingerbread house
    GB='#b8703a';IC='#fffaf4'
    box(0,0,-.1,2.7,.07,1.0,'cream',IC,.03)
    H=[(-.86,0),(.86,0),(.86,1.0),(0,1.86),(-.86,1.0)];ext(0,.06,-.2,H,.5,'bread',GB,.04)
    for i in range(6):
        for j in range(8):
            y=.12+i*.155;x=-.74+j*.21+(i%2)*.1
            if abs(x)<.82:tube([(x-.05,y,.056),(x+.05,y,.056)],.006,'cream','#e8c8a0',4) if not(abs(x)<.34 and y<.85) and not(.34<abs(x)<.75 and .34<y<.85) else 0
    # roof slabs with icing and sweets
    for s in(-1,1):
        with T(0,1.93,-.18,0,0,-s*45):
            box(s*.64,-.05,0,1.36,.09,.74,'bread','#c87e42',.03);box(s*.64,.035,0,1.38,.07,.76,'cream',IC,.034)
            for i in range(9):tube([(s*(.02+i*.158),.05,.36),(s*(.02+i*.158),.02,.4),(s*(.02+i*.158),-.07-.05*(i%3),.4)],[.05,.05,.03],'cream',IC,8,sm=2)
            for i in range(6):
                for j in range(3):
                    if (i+j)%2:continue
                    dot(s*(.17+i*.21),.1,-.2+j*.24,.065,'jelly' if 0 else 'glaze',['#e8302c','#38a848','#f8c030','#8a4ac0','#f07ab0'][(i+j*2)%5],n=12,sy=1.2)
    for i in range(6):sph(0,1.98,-.5+i*.14,.075,'glaze',['#e8302c','#fffaf4'][i%2],n=12)
    # chimney of wafer with a marshmallow smoke
    box(.55,1.4,-.28,.24,.72,.24,'bread','#e0a860',.015);[box(.55,1.5+q*.12,-.28,.25,.015,.25,'bread','#b87438',.004) for q in range(5)];box(.55,2.1,-.28,.3,.07,.3,'cream',IC,.03);[cyl(.55+.03*q,2.17+.1*q,-.28,.07-.008*q,.09,'cream',['#ffffff','#f8c0d4'][q%2],n=14,b=.02) for q in range(3)]
    # door
    ext(0,.07,.07,arch(.56,.86),.06,'cream',IC,.02);ext(0,.07,.1,arch(.46,.8),.06,'food','#6a3a20',.02);[bx(-.15+q*.1,.1,.135,.012,.56,.008,'food','#8a5230') for q in range(4)];sph(.15,.42,.15,.03,'glaze','#f8c030',n=10);ext(0,.68,.135,[(0,-.05),(.07,.02),(.05,.06),(.02,.06),(0,.04),(-.02,.06),(-.05,.06),(-.07,.02)],.02,'glaze','#e8302c',.006)
    for i in range(11):a=pi*i/10;dot(cos(a)*.35,.62+sin(a)*.35,.06,.045,'glaze',['#e8302c','#38a848','#f8c030'][i%3],rx=90,n=10,sy=1.2)
    for s in(-1,1):
        x=s*.56;ext(x,.42,.065,rrect(.36,.42,.03),.05,'cream',IC,.018) if False else ext(x,.6,.065,rrect(.36,.42,.03),.05,'cream',IC,.018);ext(x,.6,.088,rrect(.28,.34,.02),.02,'emit','#ffd070',.004);bx(x,.43,.105,.022,.34,.02,'cream',IC);bx(x,.59,.105,.28,.022,.02,'cream',IC);box(x,.35,.12,.42,.06,.13,'bread','#e0a860',.02);[dot(x-.14+q*.095,.41,.13,.04,'glaze',['#f07ab0','#8a4ac0','#38a848','#f8c030'][q],n=9) for q in range(4)]
        for k in(-1,1):ext(x+k*.225,.6,.07,rrect(.08,.4,.02),.04,'glaze',['#38a848','#e8302c'][s>0],.01)
    ext(0,1.3,.07,[(.17*cos(q*tau/20),.17*sin(q*tau/20)) for q in range(20)],.05,'cream',IC,.015);ext(0,1.3,.09,[(.125*cos(q*tau/20),.125*sin(q*tau/20)) for q in range(20)],.03,'emit','#ffd070',.004);bx(0,1.18,.11,.02,.24,.015,'cream',IC);bx(0,1.29,.11,.24,.02,.015,'cream',IC)
    # corner canes and big canes
    def cane(x,z,h,r,flip=1,ry=0):
        q=[(x,0,z),(x,h,z)]+[(x+flip*(.13-.13*cos(pi*i/8)),h+.13*sin(pi*i/8)*1.1,z) for i in range(1,9)]+[(x+flip*.26,h-.1,z)];L=[0]
        q2=[];
        for a,b in zip(q,q[1:]):
            m=max(1,int(np.linalg.norm(np.subtract(b,a))/.075));q2+=[tuple(np.add(a,np.multiply(np.subtract(b,a),i/m))) for i in range(m)]
        q2.append(q[-1]);tube(q2,r,'glaze','#fffaf4',12)
        for i in range(0,len(q2)-1,2):
            a,b=np.array(q2[i]),np.array(q2[i+1]);d=(b-a);d/=np.linalg.norm(d);tube([a+d*.0,a+d*.045],r*1.05,'glaze','#e02a2c',12)
    cane(-1.18,.12,1.3,.055,1);cane(1.18,.12,1.3,.055,-1)
    # lollipops, gumdrop bushes, path
    for x,z,h,c,c2 in((-1.02,.34,.62,'#f07ab0','#fff4f8'),(1.05,.36,.72,'#58c8e0','#fffaf0'),(-1.3,-.2,1.0,'#f8c030','#e85a2c'),(1.32,-.2,.95,'#8ad048','#fffaf0')):
        cyl(x,0,z,.016,h,'cream',IC,n=7);cyl(x,h+.12,z-.025,.16,.05,'glaze',c,rx=90,n=26,b=.02);tube([(x+(.02+.0036*i)*sin(i*.42),h+.12+(.02+.0036*i)*cos(i*.42),z+.03) for i in range(36)],.013,'glaze',c2,5)
    for x,z,r,c in((-.74,.32,.13,'#38a848'),(-.52,.36,.09,'#e8302c'),(.72,.34,.12,'#8a4ac0'),(.5,.38,.09,'#f8c030'),(1.3,.3,.09,'#e8302c'),(-1.3,.36,.08,'#f8c030')):lathe(x,.05,z,[(0,0),(r,0),(r*.95,r*.5),(r*.6,r*1.25),(0,r*1.45)],'glaze',c,16,hard=70);[bx(x+r*.8*sin(k),.05+r*.5+rnd(0,r*.6),z+r*.75*cos(k),.012,.012,.012,'cream','#ffffff',ry=k*40) for k in(-.8,-.3,.2,.7)]
    for i in range(4):cyl((-1)**i*.07,.065,.18+i*.085,.085,.02,'food',['#f8a8c0','#a8e0c8','#f8d878','#c8a8e8'][i],n=14)
    with T(.27,.07,.36,-20):
        ext(0,.19,0,[(-.05,-.19),(-.015,-.19),(0,-.08),(.015,-.19),(.05,-.19),(.045,-.02),(.11,.0),(.11,.045),(.045,.05),(.06,.12),(.035,.17),(-.035,.17),(-.06,.12),(-.045,.05),(-.11,.045),(-.11,0),(-.045,-.02)],.05,'bread','#c88044',.014,back=True);[dot(s*.02,.3,.025,.01,'cream',IC,rx=90) for s in(-1,1)];[dot(0,.18+q*.04,.025,.011,'glaze',RD,rx=90) for q in(0,1)];tube([(-.02,.275,.027),(0,.265,.027),(.02,.275,.027)],.004,'cream',IC,4)
@fit(z=-.06)
def L_toybox():
    # a toy box with a surprise in it
    B1='#2f7ac0'
    box(0,.06,-.1,1.7,.72,.84,'gloss',B1,.03);[box(s*.72,0,-.1+k*.34,.14,.1,.12,'gloss','#f0b830',.03) for s in(-1,1) for k in(-1,1)]
    box(0,.74,-.1,1.78,.07,.92,'gloss','#f0b830',.025);box(0,.8,-.1,1.56,.02,.7,'paint','#1c2a48',.004)
    for s in(-1,1):box(s*.82,.06,.31,.09,.7,.06,'gloss','#f0b830',.02)
    for i,ch in enumerate('TOYS'):x=-.52+i*.35;ext(x,.42,.33,[(.17*cos(q*tau/22),.17*sin(q*tau/22)) for q in range(22)] if i%2 else reg(4,.215,45),.03,'gloss',['#e8402c','#f8f0e0','#48a858','#f8a0c0'][i],.01);txt(ch,x,.32,.345,.2,'gloss',['#f8f0e0','#e8402c','#f8f0e0','#2f5a98'][i],.03)
    # lid thrown back
    with T(0,.82,-.52,0,-12):box(0,0,0,1.78,.8,.07,'gloss',B1,.03);[box(0,y,.04,1.7,.05,.03,'gloss','#f0b830',.012) for y in(.04,.7)];[ext(x,.42,.045,reg(5,.13,90,.055),.02,'gloss','#f8f0e0',.006) for x in(-.55,0,.55)]
    # crank
    cyl(.89,.42,-.1,.06,.05,'brass',BR,rz=-90,n=16);tube([(.92,.42,-.1),(1.0,.42,-.1),(1.0,.64,-.02),(1.12,.64,-.02)],.02,'brass',BR,8);sph(1.13,.64,-.02,.045,'gloss',RD,n=12)
    # the spring and the cat
    cx=0;sp=[];n=96
    for i in range(n+1):t=i/n;a=t*tau*6;sp.append((cx+.05*sin(t*3)+sin(a)*(.19-.03*t),.8+.72*t,-.08+cos(a)*(.19-.03*t)+.08*t))
    tube(sp,.018,'chrome','#f0f2f4',8)
    with T(.03,1.56,.02,0,6,-5):
        lathe(0,-.06,0,[(.05,0),(.18,.03),(.2,.12),(.12,.2)],'velvet','#7a3aa8',20);[ext(sin(tau*k/9)*.17,.1,cos(tau*k/9)*.17,[(-.07,.05),(.07,.05),(0,-.13)],.02,'velvet',['#e8402c','#f8c030','#48a858'][k%3],.004,ry=k*40,rx=-28,back=True) for k in range(9)];[sph(sin(tau*k/9)*.23,-.0+.01,cos(tau*k/9)*.23,.022,'gold',GO,n=7) for k in range(9)]
        for s in(-1,1):tube([(s*.15,.04,.02),(s*.36,.1,.1),(s*.46,.26,.14)],[.06,.05],'fabric','#f0a04a',9,sm=4);sph(s*.47,.3,.15,.075,'fabric','#fff2e0',n=12)
        cathead(0,.36,.04,.26,'#f0a04a');tube([(-.09,.225,.275),(0,.19,.29),(.09,.225,.275)],.011,'rubber','#6a2a28',5,sm=3);ext(0,.19,.27,[(.04*cos(q*tau/10),.045*sin(q*tau/10)) for q in range(10)],.02,'fabric','#f07a8a',.004)
        for s in(-1,1):tube([(s*.04,.56,.0),(s*.14,.72,0),(s*.3,.7,.02),(s*.36,.58,.04)],[.12,.09,.05,.02],'velvet',['#e8402c','#3a8ac8'][s>0],10,sm=4);sph(s*.365,.56,.045,.035,'gold',GO,n=8)
        for k in(-1,0,1):tube([(k*.08,.58,.13),(k*.1,.61,.02)],.012,'fabric','#c87a2c',5)
    # what else is in the box
    with T(-.55,.82,-.02):blob(0,.1,0,.19,'fabric','#b88050',sy=1,amp=.04,n=16);sph(0,.3,.05,.13,'fabric','#b88050',n=14);[sph(s*.1,.41,.03,.045,'fabric','#b88050',n=8) for s in(-1,1)];sph(0,.27,.16,.055,'fabric','#f0d8b0',n=8);eyes(0,.33,.16,.045,.014);sph(0,.285,.21,.018,'gloss','#2a1a14',n=6)
    sph(.52,.93,.08,.17,'gloss','#f8f0e0',n=20);[lathe(.52,.93,.08,[(.173*sin(rad(t)),.173*cos(rad(t))) for t in range(5,180,10)][::-1],'gloss','#e8402c',4,ry=k*90,arc=45,hard=181) for k in range(4)];
    with T(.34,.8,-.3,0,0,-16):cyl(0,0,0,.02,.65,'pine','#d8a868',n=7);ext(0,.72,.0,reg(5,.12,90,.05),.03,'gold',GO,back=True)
    # blocks and friends on the floor
    def block(x,y,z,s,ch,c,ry=0):
        with T(x,y,z,ry):box(0,0,0,s,s,s,'pine','#f0d8a8',.02);ext(0,s/2,s/2,rrect(s*.8,s*.8,.02),.014,'gloss',c,.003,holes=[rrect(s*.64,s*.64,.015)]);txt(ch,0,s*.27,s/2,s*.46,'gloss',c,.02);ext(0,s,0,rrect(s*.8,s*.8,.02),.014,'gloss',c,.003,holes=[rrect(s*.64,s*.64,.015)],rx=-90);ext(s/2,s/2,0,rrect(s*.8,s*.8,.02),.014,'gloss',c,.003,ry=90)
    block(-1.12,0,.2,.27,'B','#e8402c',14);block(-.86,0,.44,.24,'U','#48a858',-10);block(-1.08,.27,.22,.23,'N','#3a8ac8',-14);block(1.1,0,.36,.25,'S','#f0a020',-18)
    with T(1.12,0,-.08):cyl(0,0,0,.19,.26,'gloss','#e8402c',n=26);[cyl(0,y,0,.2,.035,'gloss','#f0b830',n=26) for y in(0,.23)];cyl(0,.265,0,.18,.012,'paper','#f8f0e0',n=24);tube([(sin(a)*.2,.04 if k%2 else .23,cos(a)*.2) for k,a in enumerate([tau*i/14 for i in range(15)])],.008,'fabric','#f8f0e0',4);[tube([(-.12+.1*s,.29,.1),(.1+.05*s,.32,-.12+.1*s)],.012,'pine','#d8a868',6) for s in(0,1)]
    with T(.2,0,.46,8):
        for i,c in enumerate(('#48a858','#e8402c','#f0b830')):
            x=-.3+i*.27;box(x,.06,0,.21,.1 if i else .1,.14,'gloss',c,.015);[cyl(x+k*.065,.045,.07,.045,.025,'pine','#5a3a24',rx=90,n=12) for k in(-1,1)];
            if i<2:cyl(x+.13,.08,0,.01,.03,'brass',BR,rz=-90,n=6)
        box(-.36,.16,0,.1,.13,.14,'gloss','#48a858',.012);cyl(-.24,.16,0,.028,.1,'gloss','#f0b830',r2=.04,n=10);puff(-.03,.18,0,.05,'#d89a50');sph(.22,.19,.0,.05,'glaze','#e8402c',n=10);sph(.27,.19,.03,.045,'glaze','#8ac03a',n=10)
def duck(x,y,z,r,col='#ffd028',ry=0,n=26):
    with T(x,y,z,ry):
        blob(0,r*.62,0,r,'plastic',col,sx=.92,sy=.72,sz=1.12,amp=.02,n=n);sph(0,r*1.55,r*.38,r*.6,'plastic',col,n=n);tube([(0,r*.8,-r*.9),(0,r*1.05,-r*1.2),(0,r*1.3,-r*1.3)],[r*.35,r*.2,r*.05],'plastic',col,max(8,n//2),sm=3)
        for s in(-1,1):sph(s*r*.86,r*.78,-r*.08,r*.48,'plastic',col,sx=.32,sy=.7,sz=1.2,n=n-6 if n>14 else n,rx=-12)
        sph(0,r*1.42,r*.98,r*.3,'plastic','#f8802a',sx=1.2,sy=.32,sz=1.1,n=max(10,n//2),rx=-8);sph(0,r*1.36,r*.92,r*.24,'plastic','#e86a1c',sx=1.1,sy=.35,n=max(8,n//2));eyes(0,r*1.74,r*.85,r*.27,r*.1)
@fit(z=-.05)
def L_bubblebath():
    # a duck in charge of the bath
    W='#fbf8f2'
    with T(0,.18,-.06,sz=.5):lathe(0,0,0,[(0,0),(.62,.0),(.82,.1),(.98,.38),(1.04,.62),(1.13,.66),(1.15,.7),(1.12,.74),(1.02,.72),(.96,.6)],'gloss',W,52);lathe(0,0,0,[(.83,.11),(.985,.385),(1.035,.6)],'gloss','#e8608a',52,hard=181) if False else tor(0,.7,0,1.125,.03,'gloss',W,n=52,m=8)
    with T(0,.18,-.06,sz=.5):lathe(0,0,0,[(.6,-.004),(.835,.095),(.995,.375),(1.047,.58)],'gloss','#e8608a',52,hard=181);cyl(0,.6,0,.99,.03,'water','#8adcec',n=44)
    for sx in(-1,1):
        for z in(-.28,.2):tube([(sx*.62,.24,z*.8),(sx*.78,.2,z),(sx*.76,.08,z*1.1),(sx*.84,.03,z*1.2)],[.075,.06,.045,.05],'brass',BR,10,sm=4);sph(sx*.85,.045,z*1.2,.062,'brass',BR,sy=.75,n=12);[tube([(sx*.85+k*.03,.05,z*1.2+.03),(sx*.87+k*.04,.015,z*1.2+.08)],.013,'brass','#f0c860',5) for k in(-1,0,1)]
    duck(.0,.72,-.08,.46,ry=-8)
    # chef hat, worn as a shower cap
    with T(-.03,1.68,.05,-8,6,-7):
        cyl(0,0,0,.2,.13,'fabric',W,r2=.215,n=26);[blob(sin(k*tau/7)*.13,.2,cos(k*tau/7)*.13,.12,'fabric',W,amp=.05,n=12,seed=k) for k in range(7)];blob(0,.26,0,.15,'fabric',W,amp=.05,n=14)
    # the fountain out of its bill
    for a,l in((-66,.55),(-58,.62),(-50,.52)):
        s,c=sin(rad(a)),cos(rad(a));x0,z0=-.12,.36;tube([(x0,1.4,z0-.05),(x0+s*l*.35,1.5,z0+c*.05),(x0+s*l*.85,1.3,z0+c*.06),(x0+s*l*1.1,.84,z0+c*.05)],[.022,.03,.036],'water','#c0f4ff',7,sm=5)
    # foam
    for i in range(70):
        a=rnd(0,360);q=rnd(.55,1.0);x=sin(rad(a))*q*.98;z=-.06+cos(rad(a))*q*.46
        if abs(x)<.36 and z>-.1 and i%2:continue
        r=rnd(.05,.14)*(1.25 if abs(x)>.6 else .8);sph(x,.82+rnd(0,.1)+(.22*max(0,abs(x)-.45)),z,r,'cream',pick('#ffffff','#f4fbff','#fdf2f8'),n=9 if r>.09 else 8)
    for i in range(16):sph(-.95+rnd(-.12,.16),.5-.07*(i%6)+rnd(-.03,.03),.2+.02*(i%6)+rnd(0,.08),rnd(.05,.1),'cream','#ffffff',n=9)
    for i in range(9):blob(-.9+rnd(-.2,.3),.05,.42+rnd(-.06,.1),rnd(.06,.11),'cream','#ffffff',sy=.6,amp=.12,n=10,seed=i)
    for x,y,z,r in((-1.05,1.45,0,.09),(-.7,1.75,-.1,.06),(1.0,1.7,.05,.1),(.72,1.98,-.1,.06),(-.5,2.05,-.1,.08),(1.2,1.2,.1,.06),(-1.25,1.0,.1,.07),(.55,1.5,.3,.05)):sph(x,y,z,r,'glass','#ffe0ff',n=16)
    # taps and the pipe with its rose
    with T(1.02,.0,-.12):
        for z in(-.1,.1):cyl(.12,0,z,.022,1.0,'copper',CU,n=10);tube([(.12,1.0,z),(.02,1.04,z*.5)],.022,'copper',CU,8);cyl(.12,1.02,z,.02,.07,'brass',BR,n=10);[box(.12,1.1,z,.13,.022,.03,'brass','#f0c860',.01,ry=k) for k in(0,90)];sph(.12,1.13,z,.025,'gloss',['#3a7ae0','#e83a30'][z>0],n=8)
        tube([(.02,1.03,0),(-.12,1.08,0),(-.2,1.02,0),(-.2,.94,0)],.04,'brass',BR,10,sm=4);tube([(.12,1.0,0),(.12,2.1,0),(-.02,2.26,0),(-.3,2.26,0),(-.38,2.18,0)],.024,'copper',CU,9,sm=4);cyl(-.38,2.08,0,.15,.08,'brass',BR,r2=.04,n=22);[tube([(-.38+.09*sin(k*2),2.08,.09*cos(k*2)),(-.38+.12*sin(k*2),1.85-.05*(k%3),.12*cos(k*2))],.007,'water','#c0f4ff',4) for k in range(7)]
    # tray, sponge, little ducks, mat
    box(.5,.965,-.06,.1,.03,1.16,'pine','#d8a868',.01);box(.66,.965,-.06,.1,.03,1.16,'pine','#d8a868',.01);blob(.58,1.04,.3,.1,'dough','#f0c050',sx=1.2,sy=.6,amp=.1,f=5,n=14);cup(.58,.995,.08,.05,'#e8608a')
    duck(-1.18,0,.36,.12,'#ff8ab8',24,12);duck(-1.42,0,.22,.09,'#7ad0f0',30,10);duck(.52,0,.5,.11,'#ffd028',-14,14);duck(-.5,.86,.2,.09,'#8ad860',10,12)
    ext(.98,.02,.36,rrect(.62,.34,.06),.03,'fabric','#5ac0c8',.012,rx=-90);txt('SPLASH',.98,.036,.41,.1,'fabric','#fffaf0',.01,rx=-90)
    for i,(x,c,h) in enumerate(((1.25,'#e8608a',.26),(1.38,'#5aa8e0',.2))):cyl(x,0,.14,.055,h,'plastic',c,n=14);cyl(x,h,.14,.022,.05,'plastic',W,n=10);ext(x,h*.5,.2,rrect(.07,.09,.02),.008,'paper',W)
@fit(z=-.05)
def L_wizardtower():
    # an astrolabe with a hole in it where the pudding comes through
    ST_=('#7a7490','#8a84a0','#6a6480')
    for i,(r,h) in enumerate(((1.05,.13),(.86,.12))):
        with T(0,i*.13,-.08,sz=.5):cyl(0,0,0,r,h,'stone',ST_[i],n=10,b=.02)
        [box(sin(rad(a))*r*.985,i*.13+.03,-.08+cos(rad(a))*r*.5*.985,.12,.06,.03,'emit',['#ffb0ff','#8ad8ff'][k%2],.006,ry=a) for k,a in enumerate(range(-54,55,36))]
    C=(0,1.32,-.12)
    with T(*C):
        # big ring with marks
        tor(0,0,0,.94,.07,'brass',BR,rx=90,n=72,m=12);[tor(0,0,.06*s,.94,.02,'gold','#ffd868',rx=90,n=64,m=6) for s in(-1,1)]
        for k in range(24):
            with T(0,0,0,0,0,k*15):box(0,1.0,0,.03 if k%2 else .05,.05 if k%2 else .1,.05,'gold','#ffd868',.008)
        for k in range(12):
            a=rad(k*30+15);x,y=sin(a)*.94,cos(a)*.94
            if k%3==0:ext(x,y,.075,reg(5,.06,90,.026),.02,'emit','#a0e8ff')
            elif k%3==1:tor(x,y,.075,.035,.011,'emit','#ffb0ff',rx=90,n=14,m=5)
            else:ext(x,y,.075,reg(3,.05),.02,'emit','#ffe08a')
        tor(0,0,0,.8,.03,'copper',CU,rx=90,ry=34,n=56,m=8);tor(0,0,0,.76,.028,'brass','#f0c860',rx=62,rz=0,ry=-20,n=56,m=8)
        # the swirl
        cyl(0,0,-.09,.72,.02,'emit','#241460',rx=90,n=48)
        for k in range(6):
            c=['#7a5aff','#40c0ff','#ff6ae0','#5a80ff','#a050ff','#8affff'][k];q=[];
            for i in range(26):t=i/25;a=k*tau/6+t*4.2;q.append((sin(a)*.68*t**.8,cos(a)*.68*t**.8,-.05+.04*(1-t)))
            tube(q,[.012,.05,.075,.04],'emit',c,7)
        sph(0,0,0,.12,'emit','#ffffff',sz=.6,n=16);[sph(sin(k*2.4)*(.15+.045*k),cos(k*2.4)*(.15+.045*k),.03,.018+.008*(k%3),'emit',pick('#ffffff','#ffe08a','#b0f0ff'),n=7) for k in range(12)]
        # what comes out: a spoon, a doughnut, a star biscuit
        with T(.25,.12,.24,20,0,-40):sph(0,.16,0,.09,'steel','#e8ecf4',sy=1.35,sz=.35,n=14);tube([(0,.05,0),(0,-.26,.02)],[.016,.022],'steel','#e8ecf4',7)
        tor(-.3,.22,.24,.085,.045,'glaze','#f078b0',rx=60,rz=20,n=20,m=9);ext(-.12,-.3,.3,reg(5,.12,80,.06),.04,'bread','#d89a50',.014,ry=20,rx=-15,back=True)
    # brackets
    for s in(-1,1):tube([(s*.72,.24,-.12),(s*.95,.5,-.12),(s*.82,.86,-.12)],[.09,.06,.05],'brass',BR,10,sm=4);sph(s*.72,.28,-.12,.11,'brass',BR,sy=.6,n=14)
    # crystals
    def crys(x,y,z,s,c):
        for k,(dx,dz,h,r,rz) in enumerate(((0,0,.5,.085,0),(.1,.02,.34,.06,-20),(-.1,.03,.3,.06,22),(.03,.09,.22,.05,-6))):
            with T(x+dx*s,y,z+dz*s,k*30,10*(k==3),rz):lathe(0,0,0,[(r*s*.8,0),(r*s,h*s*.7),(0,h*s)],'emit' if k==0 else 'gloss',c,6,hard=5)
    crys(1.0,0,.3,1.1,'#c080ff');crys(-1.32,0,-.2,1.3,'#60d8ff');crys(1.4,0,-.12,.9,'#ff80d0')
    # book pile with a hat
    y=0
    for i in range(6):h=rnd(.07,.1);ry=rnd(-24,24);c=['#7a2440','#2a4a8a','#3a7a4a','#c88a2a','#5a2a7a','#2a6a7a'][i];w=.46-.02*i;bx(-1.0,y+.01,.22,w-.02,h-.02,.32,'paper','#f4ead0',ry=ry);[bx(-1.0,y+q,.22,w,.014,.34,'leather',c,ry=ry) for q in(0,h-.014)];y+=h
    with T(-1.0,y,.2,10,-4,4):cyl(0,0,0,.24,.025,'velvet','#4a2a9a',n=26);tube([(0,.0,0),(0,.2,0),(.03,.36,0),(.12,.5,.0),(.2,.5,.02)],[.15,.11,.075,.045,.015],'velvet','#4a2a9a',16,sm=4);tor(0,.05,0,.148,.018,'gold',GO,n=22,m=6);[ext(sin(rad(a))*.135,.17,cos(rad(a))*.135,reg(5,.045,90,.02),.012,'gold',GO,.003,ry=a,rx=-14) for a in(-50,5,60)]
    # pot of letters soup
    with T(.52,0,.42):lathe(0,.04,0,[(0,0),(.13,.0),(.19,.09),(.17,.2),(.2,.24),(.17,.23),(.15,.17)],'iron','#2c2a38',24);cyl(0,.2,0,.16,.02,'syrup','#58d06a',n=20);[txt(ch,-.08+.075*i,.225,.05-.05*(i%2),.06,'dough','#fff0b0',.012,rx=-90) for i,ch in enumerate('ABC')];[cyl(sin(k*2.1)*.1,0,cos(k*2.1)*.1,.02,.08,'iron','#2c2a38',n=6) for k in range(3)];[sph(.05*k,.32+.1*k,.0,.03-.005*k,'emit','#a0ffb0',n=8) for k in range(3)]
    # open book on the dais, candles
    with T(-.3,.13,.44,10):
        box(0,0,0,.46,.02,.3,'leather','#7a2440',.006);[grid(lambda u,v:(s*.21*u,.03+.03*sin(min(1,u*1.3)*pi),.13-.26*v),6,2,'paper','#fdf6e2',flip=s<0) for s in(-1,1)];[bx(s*.11,.062,.08-.045*k,.13,.003,.012,'paint','#7a5aa0') for s in(-1,1) for k in range(4)]
    for x,z,h in((.95,-.3,.4),(-.72,.36,.2),(1.15,.02,.2)):cyl(x,0,z,.045,h,'cream','#f8f0dc',n=10);sph(x,h+.04,z,.024,'emit','#ffc860',sy=1.8,n=8)
def L_cave():
    # an organ the water built, and the menu someone painted on the wall
    LI=('#e0c8a0','#d4b88c','#ecd8b4','#c8a878')
    blob(0,.9,-.42,1.42,'rock','#8a6a52',sy=.86,sz=.2,amp=.14,f=2.2,n=34,flat=-.66)
    box(0,0,-.1,2.7,.16,.86,'rock','#7a5c48',.06)
    # pipes: tallest in the middle, dripping tips above
    n=13
    for i in range(n):
        x=(i-6)*.135;h=1.72-.085*abs(i-6)**1.25-.05*(i%2);r=.066;z=-.14+.07*(i%2);c=LI[i%4]
        lathe(x,.5,z,[(r*.5,0),(r*.95,.14),(r*.9,.2),(r*1.05,.3),(r*.92,h*.45),(r*1.06,h*.6),(r*.96,h-.55),(r*1.15,h-.5),(r*1.1,h-.46),(r*.6,h-.47),(r*.5,h-.6)],'marble',c,14,wob=.05,hard=50)
        ext(x,.72,z+r*.93,[(-r*.62,0),(r*.62,0),(0,.1)],.02,'paint','#3a2820',.004)
        for q in range(2):tor(x,.5+h*(.45+.2*q)-.05,z,r*1.02,.012,'marble',LI[(i+2)%4],n=14,m=5)
    for i in range(17):
        x=-1.2+i*.15;l=rnd(.14,.34)*(1.4 if abs(x)>.9 else .6);lathe(x,2.06-l-.1*abs(x)**2*.5,-.16+rnd(0,.1),[(.004,0),(.03,l*.5),(.075,l)],'marble',pick(*LI),9)
    blob(0,2.02,-.34,1.22,'rock','#7a5c48',sy=.17,sz=.24,amp=.25,f=3,n=30)
    # console: three steps of keys, worn stops
    box(0,.16,.12,1.7,.34,.42,'rock','#9a7a5c',.05)
    for j in range(2):
        box(0,.5+j*.1,.2-j*.13,1.36,.06,.16,'stone','#b89a78',.015)
        for i in range(18):bx(-.61+i*.072,.56+j*.1,.215-j*.13,.062,.025,.13,'marble','#f8ecd0')
        for i in range(17):
            if i%7 in(2,6):continue
            bx(-.574+i*.072,.585+j*.1,.19-j*.13,.034,.022,.08,'gloss','#3a2a24')
    for s in(-1,1):[lathe(s*(.76+.07*(k%2)),.52+.0*k,.26-.09*k,[(.02,0),(.028,.05),(.0,.07)],'gloss',['#58d0c0','#f08aa0','#f8d060'][k%3],8) for k in range(4)]
    box(0,.16,.46,.7,.14,.18,'stone','#a88a6a',.05);[lathe(-.2+q*.1,.02,.46,[(.02,0),(.03,.14)],'stone','#a88a6a',8) for q in range(0)]
    # paintings on two pale slabs
    O='#a8381c';K='#3a2018';Y='#d88a20'
    for s in(-1,1):blob(s*1.16,.98,-.2,.44,'plaster','#ecd4a8',sx=.78,sy=1.3,sz=.18,amp=.06,n=26,seed=s+2)
    def P(x,y,poly,c,sc=1,rz=0):ext(x,y,-.118,[(a*sc,b*sc) for a,b in poly],.02,'paint',c,.003,rz=rz)
    def L(x,y,pts,c,w=.012):tube([(x+a,y+b,-.112) for a,b in pts],w,'paint',c,5)
    # left: fish chased by a fork; a bear
    P(-1.18,1.32,[(-.15,0),(-.06,.07),(.05,.05),(.11,.0),(.18,.07),(.17,-.07),(.11,-.0),(.05,-.05),(-.06,-.07)],O);dot(-1.27,1.33,-.105,.012,'paint',K,rx=90);L(-1.0,1.2,[(-.02,-.1),(.0,0),(.02,.09)],K);[L(-1.0,1.2,[(.02+k*.03,.09+abs(k)*.0),(.03+k*.03,.17)],K,.008) for k in(-1,0,1)]
    P(-1.2,.95,[(-.12,-.1),(-.05,-.1),(-.04,-.02),(.04,-.02),(.05,-.1),(.12,-.1),(.12,.06),(.18,.1),(.2,.17),(.15,.2),(.1,.17),(-.1,.1),(-.15,.02)],Y);[P(-1.05+k*.08,1.13,reg(6,.025),Y) for k in(0,1)]
    [L(-1.32+k*.09,.68,[(0,0),(.01,.12)],O,.011) for k in range(4)];L(-1.35,.74,[(0,0),(.32,.02)],O,.011)
    # right: a cake, a whisk, stars
    P(1.14,1.22,[(-.15,-.07),(.15,-.07),(.15,.05),(-.15,.05)],O);P(1.14,1.31,[(-.1,-.03),(.1,-.03),(.1,.05),(-.1,.05)],Y);[L(1.06+k*.08,1.37,[(0,0),(0,.07)],K,.009) for k in range(3)];[dot(1.06+k*.08,1.455,-.112,.016,'paint',O,rx=90) for k in range(3)]
    with T(1.18,.88,0,0,0,-28):L(0,0,[(0,-.2),(0,-.02)],K,.014);[L(0,0,[(0,-.02),(k*.07,.08),(k*.05,.17),(0,.2)],K,.009) for k in(-1,-.35,.35,1)]
    P(1.33,1.05,reg(5,.05,90,.02),Y);P(1.0,.78,reg(5,.045,70,.02),O);P(1.0,1.08,[(-.05,0),(0,.05),(.05,0),(0,-.05)],Y)
    # glowing mushrooms, puddle, bone-shaped biscuits
    for x,z,h,c in((-1.2,.24,.3,'#50e8d0'),(-1.02,.34,.2,'#50e8d0'),(-1.36,.32,.16,'#80a0ff'),(1.18,.26,.26,'#ff90d8'),(1.35,.2,.36,'#50e8d0'),(1.02,.36,.15,'#ff90d8')):tube([(x,.0,z),(x+.02,h*.6,z),(x,h,z)],[.04,.025,.03],'cream','#f4e8d0',8,sm=2);lathe(x,h-.02,z,[(0,.01),(.11,0),(.12,.03),(.08,.09),(0,.12)],'emit',c,16,hard=60)
    for x,z in((-.7,.42),(.66,.44)):lathe(x,0,z,[(.13,0),(.1,.1),(.05,.3),(.0,.42)],'marble',pick(*LI),12,wob=.08);lathe(x+.13,0,z+.05,[(.09,0),(.05,.12),(.0,.2)],'marble',pick(*LI),10,wob=.08)
    with T(.3,.3,.47,20,-14):tube([(-.09,0,0),(.09,0,0)],.024,'bread','#f0dcb0',8);[sph(s*.1,k*.024,0,.032,'bread','#f0dcb0',n=8) for s in(-1,1) for k in(-1,1)]
@fit(z=-.06)
def L_opera():
    # the smallest opera house, with a sad cat and a glad cat
    GD='#e0a838';RV='#b01c30'
    box(0,0,.0,2.6,.32,1.0,'walnut','#4a2c1a',.03);box(0,.32,.0,2.66,.05,1.06,'oak','#c07a40',.012);[box(-1.2+i*.3,.05,.505,.24,.2,.02,'gold',GD,.012) for i in range(9)]
    [bx(-1.2+i*.2,.372,.05,.008,.002,.9,'paint','#6a3c20') for i in range(13)]
    # backdrop
    box(0,.37,-.46,2.3,1.6,.04,'fabric','#24305a',.006);cyl(.35,1.35,-.43,.24,.02,'emit','#fff0b8',rx=90,n=30);[dot(rnd(-.7,.7),rnd(1.0,1.7),-.435,.014,'emit','#ffffff',rx=90) for i in range(16)]
    # proscenium
    for s in(-1,1):
        box(s*1.16,.37,-.1,.24,1.5,.34,'gold',GD,.03);[box(s*1.16+k*.06,.5,.075,.03,1.2,.02,'gold','#ffd878',.008) for k in(-1,0,1)];box(s*1.16,.37,-.06,.32,.12,.42,'gold','#c88a24',.02);box(s*1.16,1.8,-.06,.32,.12,.42,'gold','#c88a24',.02);[tor(s*(1.16+k*.1),1.86,.16,.05,.018,'gold','#ffd878',rx=90,n=14,m=6) for k in(-1,1)]
    box(0,1.88,-.1,2.62,.14,.4,'gold',GD,.03);[sph(-1.2+i*.16,1.95,.11,.032,'emit','#ffe0a0',n=8) for i in range(16)]
    ext(0,2.02,-.1,[(-.95,0),(.95,0),(.7,.12),(.45,.1),(.3,.3),(0,.36),(-.3,.3),(-.45,.1),(-.7,.12)],.22,'gold','#c88a24',.03)
    # curtains
    for s in(-1,1):
        def cu(u,v):
            w=(.9 if v<.62 else .9)*(1-.72*sin(min(1,v/.62)*pi/2)**2 if v<.62 else .28+.25*(v-.62)/.38);x=s*(1.06-w*u);return(x,1.88-1.5*v,.02+.045*sin(u*30)+.03*sin(v*3))
        grid(cu,44,14,'velvet',RV,both=True);tor(s*.93,.95,.04,.15,.03,'gold',GO,rx=8,rz=s*8,n=20,m=7);tube([(s*.88,.94,.19),(s*.86,.74,.2)],[.015,.04],'gold',GO,8)
    for i in range(5):
        x=-.88+i*.44
        grid(lambda u,v:(x-.23+.46*u,1.9-(.12+.24*sin(pi*u))*v,.1+.05*sin(v*9)*sin(pi*u)+.03),12,8,'velvet','#c82038',both=True,flip=True);tube([(x-.23+.46*q/10,1.9-(.12+.24*sin(pi*q/10))-.01,.13) for q in range(11)],.018,'gold',GO,6)
    # masks
    def mask(x,y,z,r,happy,rz,c,c2):
        with T(x,y,z,0,-12,rz):
            sph(0,0,0,r,'gloss',c,sx=1.05,sy=1.05,sz=.42,n=30)
            for s in(-1,1):
                ext(s*r*.62,r*.62,0,[(-r*.32,0),(r*.32,0),(s*r*.22,r*.62)],r*.2,'gloss',c,r*.05);ext(s*r*.62,r*.68,r*.12,[(-r*.16,0),(r*.16,0),(s*r*.12,r*.34)],r*.03,'gloss',c2,r*.01)
                if happy:tube([(s*r*.4+r*.2*cos(pi*q/8),r*.08+r*.2*sin(pi*q/8),r*.38) for q in range(9)],r*.06,'gloss','#2a1620',7)
                else:tube([(s*r*.4+r*.19*cos(pi*q/8),r*.18-r*.17*sin(pi*q/8),r*.39) for q in range(9)],r*.06,'gloss','#2a1620',7);sph(s*r*.42,-r*.22,r*.39,r*.07,'glaze','#5ab8f0',sy=1.5,n=8) if s>0 else 0
                [tube([(s*r*.5,-r*.18+k*r*.06,r*.36),(s*r*1.15,-r*.12+k*r*.2,r*.26)],r*.018,'gold',GO,4) for k in(-1,1)];cyl(s*r*.62,-r*.25,r*.3,r*.13,r*.04,'gloss',c2,rx=82,n=12)
            sph(0,-r*.1,r*.44,r*.09,'gloss',c2,sx=1.3,n=8);q=1 if happy else -1
            ext(0,-r*.42,r*.36,[(-r*.38,q*r*.14),(-r*.2,-q*r*.02),(0,-q*r*.06 ),(r*.2,-q*r*.02),(r*.38,q*r*.14),(r*.2,-q*r*.24),(0,-q*r*.32),(-r*.2,-q*r*.24)],r*.1,'gloss','#2a1620',r*.02)
    mask(-.27,2.1,.12,.29,True,10,'#fff6e0','#f08aa0');mask(.29,2.05,.17,.27,False,-10,'#f0b840','#c05a30')
    for s in(-1,1):tube([(s*.2,1.98,.12),(s*.5,1.92,.22),(s*.62,1.74,.2),(s*.7,1.62,.24)],.03,'velvet',['#e84a5a','#3a8ac8'][s>0],7,sm=4)
    # on stage: a cooking pot soprano and a pepper mill tenor
    with T(-.26,.37,.05,12):
        lathe(0,0,0,[(0,0),(.17,0),(.2,.05),(.2,.3),(.215,.32),(.19,.32)],'copper',CU,26);lathe(0,.36,-.04,[(.2,0),(.16,.07),(.04,.1),(0,.1)],'copper',CU,24,rx=-24);sph(0,.49,-.08,.035,'brass',BR,n=10);[tor(s*.215,.22,0,.05,.014,'brass',BR,rx=90,n=14,m=5) for s in(-1,1)];eyes(0,.21,.2,.065,.022);ext(0,.1,.205,[(.05*cos(q*tau/12),.045*sin(q*tau/12)) for q in range(12)],.012,'gloss','#5a1420',.003);[sph(-.1+q*.05,.35+.02*(q%2),.08,.045,'glaze',pick('#e84a30','#f8b030'),n=8) for q in range(5)]
    with T(.24,.37,.02,-14):lathe(0,0,0,[(0,0),(.11,0),(.12,.04),(.06,.16),(.08,.28),(.05,.34),(.09,.4),(.1,.48),(.05,.55),(0,.56)],'walnut','#7a4426',22);sph(0,.59,0,.035,'brass',BR,n=8);eyes(0,.44,.09,.035,.014);tube([(-.03,.385,.09),(0,.375,.1),(.03,.385,.09)],.007,'gloss','#1c1210',5,sm=2);ext(0,.3,.075,[(-.06,-.03),(0,0),(.06,-.03),(.06,.03),(0,0),(-.06,.03)][:3]+[(.06,.03),(-.06,.03)],.02,'velvet',RV,.004)
    for i,(x,y,c) in enumerate(((-.05,1.02,'#ffe08a'),(.1,1.2,'#ffb0c8'),(-.5,1.12,'#a0e8ff'))):sph(x,y,.1,.035,'emit',c,sx=1.2,sy=.85,n=8,rz=20);tube([(x+.035,y,.1),(x+.035,y+.15,.1),(x+.09,y+.11,.1)],.008,'emit',c,5)
    # footlights and roses
    for i in range(7):x=-.9+i*.3;lathe(x,.37,.42,[(.0,0),(.05,.0),(.075,.07),(.07,.07)],'brass',BR,14,ry=90);sph(x,.43,.42,.04,'emit','#ffe8b0',n=9)
    for i in range(7):x=rnd(-.8,.8);tube([(x,.385,.28),(x+.12,.385,.3)],.006,'leaf','#3a7a34',4);sph(x,.395,.28,.026,'fabric','#e82a4a',n=8)
@fit(z=-.06)
def L_lavalake():
    # a stone dragon who never lets the barbecue go out
    OB='#2a2434';OB2='#3a3046'
    for i in range(26):
        a=i*tau/26;blob(sin(a)*1.22,.06,-.02+cos(a)*.5,rnd(.11,.2),'rock',pick('#3a3038','#4a3c40','#2e262e'),sy=.8,amp=.3,n=10,seed=i)
    with T(0,.03,-.02,sz=.42):cyl(0,0,0,1.18,.06,'emit','#ff5a14',n=44)
    for i in range(12):a=i*2.4;ext(sin(a)*.2*(i**.5)*1.35+.0,.098,cos(a)*.1*(i**.5)*1.2,[(rnd(.8,1.2)*q[0],rnd(.7,1.1)*q[1]*.6) for q in reg(7,rnd(.09,.17))],.02,'rock','#2e2228',.006,rx=-90) if abs(sin(a)*.27*(i**.5))>.55 else 0
    def fb(x,y,z,r,c=OB,sx=1,sy=1,sz=1,n=10,ry=0,rx=0,rz=0,amp=.1,seed=0):
        with T(x,y,z,ry,rx,rz):blob(0,0,0,r,'gloss',c,sx=sx,sy=sy,sz=sz,amp=amp,n=n,seed=seed,f=3)
    # lower jaw: a trough of coals
    ext(0,.32,.0,[(-.6,-.42),(-.48,.32),(-.26,.56),(.26,.56),(.48,.32),(.6,-.42)][::-1] and [(-.6,.42),(-.5,-.3),(-.28,-.54),(.28,-.54),(.5,-.3),(.6,.42)],.3,'gloss',OB,.05,rx=-90)
    ext(0,.485,.0,[(-.5,.36),(-.42,-.26),(-.23,-.46),(.23,-.46),(.42,-.26),(.5,.36)],.03,'emit','#ff6a1a',.004,rx=-90)
    for i in range(44):x=rnd(-.42,.42);z=rnd(-.2,.42);x*=1-.35*max(0,z)/.42;blob(x,.5+rnd(0,.02),z,rnd(.035,.06),'rock',pick('#2a2024','#5a2a1c','#7a3a20'),amp=.3,n=7,seed=i)
    for i in range(9):bx(0,.575,-.1+i*.062,.96-.05*max(0,i-3)**1.35,.014,.014,'steel','#b8b4b8')
    tube([(-.52,.58,-.2),(-.44,.58,.24),(-.25,.58,.47),(.25,.58,.47),(.44,.58,.24),(.52,.58,-.2)],.03,'gloss',OB2,8)
    for x,z,s in((-.5,.12,1),(-.42,.33,.9),(-.2,.52,1.15),(.2,.52,1.15),(.42,.33,.9),(.5,.12,1)):lathe(x,.44,z,[(.05*s,0),(.045*s,.08*s),(0,.24*s)],'gloss','#f4e8d0',8,hard=181)
    # food on the fire
    for i,(x,ry) in enumerate(((-.26,14),(-.06,4),(.14,-6),(.32,-16))):
        with T(x,.625,.18,ry):tube([(0,0,-.24),(0,0,.34)],.008,'pine','#d8a868',5);[(sph(0,.0,-.14+q*.085,.043,'glaze',['#e84a30','#f0b830','#7ab83a','#b86a3a'][(q+i)%4],n=9) if (q+i)%2 else box(0,-.035,-.14+q*.085,.075,.07,.07,'wet','#a8583a',.018)) for q in range(5)]
    # skull above
    for s in(-1,1):tube([(s*.5,.4,-.28),(s*.6,.75,-.34),(s*.45,1.1,-.34)],[.13,.11,.14],'gloss',OB,9,sm=3)
    fb(0,1.3,-.34,.52,OB,1.12,.72,.72,16,amp=.07);fb(0,1.17,-.06,.4,OB2,1.0,.52,.95,14,rx=14,amp=.06,seed=3);fb(0,1.12,.16,.26,OB2,1.05,.5,.7,12,rx=16,amp=.05,seed=5)
    for s in(-1,1):
        with T(s*.25,1.4,.04,s*14,-24,s*-16):sph(0,0,0,.13,'emit','#ff7a1a',sx=1.15,sy=.8,sz=.5,n=14);ext(0,.09,.03,[(-.19,-.03),(.19,-.03),(.15,.09),(-.12,.06)],.1,'gloss',OB,.02);sph(0,-.0,.05,.045,'emit','#ffe890',sy=1.5,sz=.5,n=8)
        sph(s*.09,1.235,.33,.032,'emit','#ff7a1a',sz=.7,n=8)
        tube([(s*.32,1.58,-.34),(s*.55,1.85,-.4),(s*.86,1.98,-.36),(s*1.06,2.2,-.28)],[.13,.1,.065,.012],'gloss',OB2,9,sm=4,grad='#8a7a90')
        [tor(s*(.42+.13*k),1.7+.1*k-.01,-.37,.12-.02*k,.018,'gloss',OB,rz=-s*(50-8*k),n=12,m=5) for k in range(3)]
        for k in range(3):lathe(s*(.52+.03*k),1.3-.17*k,-.2-.04*k,[(.06,0),(0,.26)],'gloss',OB,7,rz=-s*(70+12*k),hard=181)
        for k in range(4):lathe(s*(.08+.1*k),1.07+.012*k*k*.5,.27-.045*k*k*.6,[(.03,0),(0,.13 if k==1 else .09)],'gloss','#f4e8d0',7,rx=180,hard=181)
    for k in range(5):lathe(0,1.62-.03*abs(k-1),-.05-.13*k if k<4 else -.5,[(.055,0),(0,.2)],'gloss',OB2,7,hard=181,rx=-14)
    # flames, glowing cracks and rocks
    for x,z,h in((-.86,-.2,.4),(-.96,-.1,.26),(.88,-.2,.42),(.98,-.08,.28),(-.76,-.32,.3),(.76,-.34,.32)):cyl(x,.09,z,.07,h,'emit',pick('#ff8a2a','#ffc040'),r2=.004,n=8);cyl(x+.04,.09,z+.03,.045,h*.6,'emit','#ffe070',r2=.004,n=7)
    for i in range(12):sph(rnd(-.95,.95),.7+rnd(0,1.3),rnd(-.2,.1),.013,'emit','#ffb040',n=5) if 0 else None
    for s in(-1,1):blob(s*1.2,.2,-.34,.3,'rock','#3a3038',amp=.35,sy=1.3,n=14,seed=s+4);lathe(s*1.34,.0,.1,[(.13,0),(.1,.3),(.0,.55)],'gloss',OB,6,hard=5,rz=-s*8);lathe(s*1.18,.0,.2,[(.09,0),(.07,.2),(.0,.36)],'gloss',OB2,6,hard=5,rz=s*10)
    with T(1.12,.0,.46):cyl(0,0,0,.09,.18,'gloss','#c8302c',n=16);cyl(0,.18,0,.03,.06,'gloss','#f8f0e0',n=10);ext(0,.09,.09,rrect(.11,.08,.02),.01,'paper','#f8f0e0',.002);txt('HOT',0,.075,.095,.03,'paint','#c8302c',.005,'crumb-bold')
    box(-1.1,0,.46,.3,.02,.2,'oak',OK,.006);[tube([(-1.1+k*.05,.05,.38),(-1.1+k*.05,.05,.56)],.02,'glaze','#c85a34',7) for k in(-1,0,1)]
@fit(z=-.02)
def L_blizzard():
    # the soup bus is stuck, but it is still open
    Y='#f0a820';CR_='#fbf4e4';SN='#f6fbff'
    with T(.2,.02,-.14,-9,0,5):
        box(0,.16,0,1.95,.62,.72,'gloss',Y,.09);box(.12,.74,0,1.66,.42,.68,'gloss',Y,.08);box(.12,1.12,0,1.7,.09,.74,'gloss',CR_,.04);box(0,.6,0,1.98,.04,.74,'gloss',CR_,.015)
        for i in range(4):x=-.42+i*.39;ext(x,.93,.335,rrect(.31,.27,.05),.03,'gloss','#3a3440',.006);ext(x,.93,.35,rrect(.27,.23,.04),.02,'emit','#ffcf6a',.004);bx(x,.82,.362,.016,.22,.01,'gloss','#3a3440')
        sph(-.41,.88,.365,.06,'gloss','#a86a30',sz=.2,n=10);[sph(-.41+s*.045,.935,.365,.024,'gloss','#a86a30',sz=.3,n=8) for s in(-1,1)];sph(.36,.88,.365,.055,'gloss','#e8a0b0',sz=.2,n=10);[ext(.36+s*.02,.95,.365,rrect(.018,.07,.008),.01,'gloss','#e8a0b0',.002) for s in(-1,1)]
        ext(-.73,.92,0,rrect(.02,.3,.005),.6,'emit','#ffe0a0',.004);box(-.98,.34,0,.05,.22,.4,'chrome','#f0f2f4',.02);[cyl(-.97,.45,s*.27,.075,.05,'emit','#fff0b0',rz=90,n=18) for s in(-1,1)];[tor(-1.0,.45,s*.27,.08,.014,'chrome','#f0f2f4',rz=90,n=18,m=5) for s in(-1,1)];box(-1.0,.2,0,.06,.08,.76,'chrome','#f0f2f4',.02)
        wheel(-.6,.18,.34,.2,.12);wheel(.62,.18,.34,.2,.12);txt('SOUP BUS',-.14,.38,.365,.15,'gloss','#a8301c',.02)
        # roof: snow, a pot, skis
        grid(lambda u,v:(-.76+1.76*u,1.2+(.16+.05*sin(u*9)+.03*sin(v*7+u*5))*(max(0,sin(pi*u))*max(0,sin(pi*v)))**.35,.42-.84*v+.02*sin(u*13)),26,12,'snow',SN)
        for i in range(12):x=-.68+i*.14;l=.06+.13*abs(sin(i*2.3));cyl(x,1.17-l,.375,.004,l,'ice','#dff2ff',r2=.026,n=7)
        with T(.45,1.3,0):lathe(0,0,0,[(0,0),(.17,0),(.18,.03),(.18,.24),(.2,.25)],'gloss','#c8302c',24);lathe(0,.25,0,[(.2,0),(.17,.05),(.03,.08),(0,.08)],'gloss','#c8302c',24);sph(0,.35,0,.035,'brass',BR,n=8);steam(.02,.46,0,.9,'#ffffff',4)
        [tube([(-.62,1.33,z),(.12,1.36,z),(.22,1.42,z)],.02,'gloss',c,6,sm=3) for z,c in((.1,'#3a8ac8'),(.18,'#3a8ac8'))]
        tube([(.95,.32,-.2),(1.08,.32,-.2)],.03,'steel',ST,8)
    # drifts over the right end
    f=lambda u,v:0
    blob(1.0,.12,-.05,.72,'snow',SN,sx=.95,sy=1.0,sz=.7,amp=.13,n=30,flat=-.2,seed=2);blob(.45,.02,.18,.62,'snow',SN,sx=1.3,sy=.36,sz=.5,amp=.15,n=26,flat=-.05,seed=5);blob(-.55,.0,.02,.8,'snow',SN,sx=1.15,sy=.28,sz=.62,amp=.15,n=26,flat=0,seed=7);blob(1.2,.5,-.4,.42,'snow',SN,amp=.12,n=20,seed=9)
    # snowman with a colander hat
    with T(-1.08,.08,.18,14):
        sph(0,.22,0,.3,'snow',SN,sy=.92,n=22);sph(0,.62,.01,.215,'snow',SN,n=20);sph(0,.93,.02,.165,'snow',SN,n=20);cyl(0,.92,.17,.028,.17,'food','#f0802a',r2=.004,rx=88,n=9);eyes(0,.98,.165,.055,.017);[dot(-.06+.03*k,.865-.012*(2-abs(k-2)),.175,.011,'gloss','#241c20',rx=80) for k in range(5)];[dot(0,.52+.09*k,.205+.012*(k==1),.02,'gloss','#c8302c',rx=80) for k in range(3)]
        tor(0,.79,.01,.145,.04,'fabric','#c8302c',n=24,m=8);tube([(.08,.78,.13),(.12,.62,.2),(.1,.5,.22)],.04,'fabric','#c8302c',7,sm=2);lathe(0,1.04,.0,[(.18,0),(.165,.08),(.09,.16),(0,.18)],'steel',ST,24,hard=181,rx=-6);tor(0,1.045,0,.18,.014,'steel',ST,n=24,m=5);[dot(sin(rad(a))*.165,1.12,cos(rad(a))*.16,.011,'paint','#3a3c44',ry=a,rx=70,n=5) for a in range(-80,81,20)]
        for s in(-1,1):tube([(s*.18,.66,.02),(s*.38,.8,.06),(s*.46,.95,.08)],.016,'bark','#6a4a34',6,sm=2);tube([(s*.4,.83,.06),(s*.5,.83,.08)],.011,'bark','#6a4a34',5)
        with T(-.46,.72,.09,0,0,8):cyl(0,-.62,0,.016,1.0,'pine','#c89050',n=7);sph(0,.42,0,.07,'pine','#c89050',sy=1.3,sz=.45,n=12)
    # sign and shovel
    cyl(1.12,.4,.36,.025,.85,'pine',WD,n=8,rz=-5);ext(1.17,1.17,.37,[(-.33,-.11),(.24,-.11),(.36,0),(.24,.11),(-.33,.11)],.04,'pine','#d8a868',.01,rz=-6);txt('OPEN-ISH',1.13,1.12,.395,.085,'paint','#a8301c',.012,rz=-6);blob(1.15,1.29,.36,.12,'snow',SN,sx=2,sy=.4,sz=.5,n=12)
    with T(-.62,.24,.48,0,-10,14):cyl(0,0,0,.016,.6,'pine','#c89050',n=7);ext(0,-.06,0,rrect(.2,.24,.05),.025,'steel',ST,.008);tube([(-.05,.61,0),(.05,.61,0)],.018,'gloss','#c8302c',7)
@fit(z=-.04)
def L_submarine():
    # a window on the deep, and a neighbour who wants a biscuit
    SW='#7a98a0'
    box(0,0,-.4,2.7,2.2,.16,'worn','#5a8088',.05);box(0,.0,-.1,2.74,.16,.76,'iron','#3a4a54',.03)
    for x in(-1.28,1.28):box(x,.1,-.28,.12,2.12,.12,'worn','#46666e',.02)
    for x in(-1.28,1.28):[dot(x,.25+k*.21,-.22,.024,'brass',BR,rx=90) for k in range(10)]
    for i in range(20):[dot(-1.1+i*.116,y,-.318,.018,'worn','#8ab0b8',rx=90) for y in(.24,2.12)]
    C=1.2
    with T(0,C,-.32):
        cyl(0,0,0,.86,.02,'emit','#0c3a5a',rx=90,n=52)
        # sea floor, weeds and beams behind the fish
        ext(0,0,.03,[(.84*cos(rad(a)),.84*sin(rad(a))) for a in range(212,329,8)],.02,'emit','#0a2a40',.004);[tube([(x,-.62+abs(x)*.1,.05),(x+.05,-.4,.06),(x-.04,-.2,.06),(x+.03,.0+.1*(k%2),.06)],[.03,.02,.006],'emit',['#1f9a70','#28b888'][k%2],6,sm=3) for k,x in enumerate((-.62,-.52,.55,.66,.45))]
        [ext(x,.3,.02,[(-.05,.5),(.05,.5),(.16,-.5),(-.02,-.5)],.01,'emit','#144e72',.002) for x in(-.35,.05,.4)]
        # the fish
        with T(-.04,-.06,.2,14):
            FC='#7a5ab8';sph(0,0,0,.4,'gloss',FC,sx=1.12,sy=.95,sz=.62,n=30);ext(-.5,.02,-.06,[(0,-.05),(-.24,-.22),(-.17,0),(-.24,.22),(0,.06)],.06,'gloss','#a07ae0',.015,back=True);ext(-.06,.34,-.02,[(-.2,0),(.16,0),(.02,.12),(-.06,.1),(-.14,.16),(-.22,.12)],.05,'gloss','#a07ae0',.012)
            for s in(-1,1):sph(.1+s*.15,.16,.2,.105,'gloss','#fffaf0',n=16);sph(.115+s*.15,.155,.285,.05,'gloss','#1a1424',n=10);sph(.1+s*.15,.18,.325,.016,'gloss','#ffffff',n=6);sph(.1+s*.29,-.02,.2,.05,'gloss','#f08ac0',sz=.4,n=8)
            ext(.1,-.1,.235,[(-.27,.06),(-.2,-.05),(-.08,-.13),(.08,-.13),(.2,-.05),(.27,.06),(.12,-.0),(-.12,-.0)],.05,'gloss','#3a1c40',.01)
            for k in range(6):q=(k-2.5)/2.5;ext(.1+q*.18,-.105+.045*q*q+.01,.268,[(-.022,0),(.022,0),(0,-.055)],.012,'gloss','#fffaf0',.002)
            for k in range(4):q=(k-1.5)/1.5;ext(.1+q*.11,-.2+.03*q*q+.0,.262,[(-.02,0),(.02,0),(0,.045)],.012,'gloss','#fffaf0',.002)
            tube([(.02,.34,.08),(.02,.58,.12),(.2,.68,.18),(.34,.58,.24)],[.022,.012],'gloss','#a07ae0',8,sm=5);sph(.35,.52,.25,.065,'emit','#ffe87a',n=14);[sph(.35+.1*sin(k*1.05),.52+.1*cos(k*1.05),.25,.012,'emit','#fff8c0',n=5) for k in range(6)]
            ext(.3,-.14,.12,[(0,.05),(.17,.12),(.2,0),(.12,-.08),(0,-.05)],.04,'gloss','#a07ae0',.01,ry=-20)
        for k,(x,y,r) in enumerate(((.55,.1,.05),(.6,.27,.035),(.5,.42,.045),(-.6,.3,.035),(-.55,.45,.025))):sph(x,y,.14,r,'emit' if 0 else 'ice','#c0f0ff',n=10)
        for x,y,s,c in((-.5,.5,1,'#ff9a3a'),(-.34,.6,.8,'#ffd040'),(.42,-.5,1,'#ff9a3a')):ext(x,y,.1,[(-.07*s,0),(-.02*s,.035*s),(.03*s,.0),(.07*s,.035*s),(.07*s,-.035*s),(.03*s,0),(-.02*s,-.035*s)],.03,'emit',c,.004)
        # brass surround
        tor(0,0,.13,.93,.115,'brass',BR,rx=90,n=64,m=14);tor(0,0,.2,.84,.035,'rubber','#26262c',rx=90,n=56,m=8);[cyl(sin(tau*k/16)*.94,cos(tau*k/16)*.94,.22,.04,.045,'brass','#f0c860',rx=90,n=6) for k in range(16)]
        sph(0,0,.2,.82,'glass','#c0f0ff',sz=.2,n=36)
        for s in(-1,1):box(s*1.04,-.12,.12,.12,.24,.14,'brass',BR,.03)
    # valves and pipes
    def valve(x,y,z,r,c,sp=5):
        with T(x,y,z):cyl(0,0,-.12,.025,.13,'brass',BR,rx=90,n=10);tor(0,0,.01,r,r*.16,'gloss',c,rx=90,n=26,m=8);[tube([(0,0,0),(sin(k*tau/sp)*r,cos(k*tau/sp)*r,.01)],r*.09,'gloss',c,6) for k in range(sp)];sph(0,0,.015,r*.24,'brass',BR,n=10)
    for s in(-1,1):
        tube([(s*1.12,.16,-.12),(s*1.12,.62,-.12),(s*1.16,.9,-.2)] if s<0 else [(s*1.12,.16,-.12),(s*1.12,1.0,-.12),(s*1.2,1.3,-.2),(s*1.2,2.1,-.2)],.055,'copper',CU,12,sm=4);tor(s*1.12,.3,-.12,.065,.018,'brass',BR,n=16,m=6)
    valve(-1.12,.5,.06,.14,'#d8302a');valve(1.12,.72,.06,.12,'#f0b020',4);valve(1.12,.4,.04,.09,'#3a9a5a',4)
    tube([(-1.2,1.0,-.2),(-1.2,1.75,-.2),(-1.0,2.08,-.2),(-.6,2.12,-.2)],.045,'copper',CU,10,sm=4)
    for x,y,t in((-1.17,1.45,40),(1.16,1.75,-50),(-1.17,1.1,-20)):cyl(x,y,-.17,.105,.06,'brass',BR,rx=90,n=24);cyl(x,y,-.113,.085,.006,'paper','#f8f4e0',rx=90,n=22);box(x,y-.006,-.1,.012,.075,.005,'paint',RD,.001,rz=t);[bx(x+sin(rad(q))*.066,y+cos(rad(q))*.066-.006,-.104,.008,.014,.004,'paint','#241c1c',rz=-q) for q in range(-120,121,40)]
    # sill with biscuits, a sign and a periscope tea mug
    box(0,.16,.12,1.7,.1,.34,'oak','#a8683c',.02);ext(0,.21,.3,rrect(.96,.15,.03),.02,'gloss','#a82030',.005);txt('PLEASE DO NOT TAP',0,.187,.312,.055,'paint','#fff6dc',.008,'crumb-bold')
    lathe(-.5,.26,.12,[(0,0),(.11,0),(.18,.035),(.16,.035),(0,.02)],'gloss','#f8f4ea',22);[cyl(-.5+.06*sin(k*1.6),.285+.018*k,.12+.06*cos(k*1.6),.065,.02,'bread',pick('#d89a50','#c88040'),n=14) for k in range(5)];cup(.44,.26,.13,.07,'#d8302a')
    duck(.72,.26,.1,.075,ry=-20,n=12)
    with T(.02,.26,.1,8):ext(0,.05,0,[(-.1,0),(-.03,.055),(.05,0),(.1,.045),(.1,-.045),(.05,0),(-.03,-.055)][:3]+[(.1,.045),(.1,-.045),(.05,-.0),(-.03,-.055)],.03,'bread','#e8b060',.008)
@fit(z=-.06)
def L_moonbase():
    # a soup-powered rocket
    W='#f8f4ea';R_='#e0402c';GY='#a8acb8'
    blob(0,.0,-.05,1.36,'plaster','#b8b6c0',sy=.13,sz=.42,amp=.1,n=34,flat=0)
    for x,z,r in((-1.05,.34,.12),(.95,.42,.1),(-.62,.46,.07),(1.2,.2,.07)):tor(x,.09,z,r,.03,'plaster','#cccad4',n=18,m=6);cyl(x,.08,z,r*.9,.012,'plaster','#8a8894',n=16)
    cyl(0,.12,-.08,.62,.14,'iron','#4a4e5c',n=8,b=.02);cyl(0,.26,-.08,.56,.03,'steel',GY,n=32);[bx(sin(rad(a))*.575,.14,-.08+cos(rad(a))*.575,.2,.09,.02,'paint','#f0b820' if k%2 else '#26262e',ry=a) for k,a in enumerate(range(-90,91,15))] if False else [box(sin(rad(a))*.565,.15,-.08+cos(rad(a))*.565,.36,.07,.03,'paint','#f0b820',.005,ry=a) for a in(-67.5,-22.5,22.5,67.5)]
    with T(0,.3,-.08):
        lathe(0,0,0,[(.18,0),(.24,.0),(.16,.12),(.1,.16)],'iron',IR,26);cyl(0,.02,0,.17,.02,'emit','#ff9a3a',n=20)
        prof=[(.2,.14),(.3,.3),(.35,.62),(.35,.9),(.3,1.25),(.2,1.56),(.1,1.78),(0,1.9)];lathe(0,0,0,[(0,.13),(.2,.14)],'gloss',W,36);lathe(0,0,0,prof[:4],'gloss',W,40,hard=181);lathe(0,0,0,prof[3:5]+[(.27,1.35)],'gloss',W,40,hard=181);lathe(0,0,0,[(.275,1.34),(.2,1.56),(.1,1.78),(0,1.9)],'gloss',R_,40,hard=181);[tor(0,y,0,r,.016,'chrome','#f0f2f4',n=40,m=6) for y,r in((1.33,.283),(.62,.352),(.3,.302))];lathe(0,0,0,[(.303,.31),(.337,.5),(.348,.6)],'gloss',R_,40,hard=181)
        cyl(0,1.9,0,.012,.12,'chrome','#f0f2f4',n=6);sph(0,2.03,0,.03,'emit','#ff5a4a',n=8)
        for a in(0,90,180,270):
            with T(0,0,0,a+45):ext(.0,0,0,[(.26,.62),(.33,.58),(.56,.2),(.6,-.03),(.5,-.03),(.42,.12),(.22,.2)],.06,'gloss',R_,.02,back=True);cyl(.55,-.04,0,.05,.04,'rubber','#26262e',n=12)
        cyl(0,.95,.3,.155,.07,'brass',BR,rx=90,n=30);cyl(0,.95,.355,.12,.02,'emit','#8ae0ff',rx=90,n=26);[cyl(sin(tau*k/8)*.137,.95+cos(tau*k/8)*.137,.365,.014,.014,'brass','#f0c860',rx=90,n=6) for k in range(8)]
        with T(0,.93,.375,s=.95):sph(0,0,0,.06,'fabric','#a8a4b0',sz=.4,n=12);[sph(s*.055,.055,0,.034,'fabric','#a8a4b0',sz=.3,n=10) for s in(-1,1)];eyes(0,.015,.022,.024,.008);sph(0,-.01,.028,.01,'gloss','#e87088',n=6)
        ext(0,.46,.338,reg(5,.09,90,.04),.02,'gloss',W,.004,rx=-9)
    # gantry
    with T(.68,.1,-.26):
        for x in(-.13,.13):
            for z in(-.1,.1):cyl(x,0,z,.02,1.95,'iron','#d86a28',n=7)
        for k in range(7):
            y=.05+k*.3;[box(0,y,z,.28,.03,.03,'iron','#d86a28',.005) for z in(-.1,.1)];
            if k<6:tube([(-.13*(-1)**k,y,.1),(.13*(-1)**k,y+.3,.1)],.012,'iron','#d86a28',5);tube([(.13,y,-.1*(-1)**k),(.13,y+.3,.1*(-1)**k)],.012,'iron','#d86a28',5)
        box(0,1.95,0,.4,.04,.34,'iron',IR,.01);[box(-.3,y,.05,.42,.04,.12,'steel',GY,.01) for y in(.72,1.4)];sph(0,2.05,0,.05,'emit','#ff5a4a',n=10);cyl(0,1.99,0,.03,.03,'iron',IR,n=8);[box(-.13,.05+q*.12,.12,.16,.015,.02,'steel',GY,.003) for q in range(0)]
    # soup tanks and hoses
    def tank(x,z,r,h,c,t,ry=0):
        with T(x,.08,z,ry):
            [cyl(s*r*.7,0,k*r*.6,.025,.14,'iron',IR,n=6) for s in(-1,1) for k in(-1,1)];cyl(0,.1,0,r,h,'gloss',W,n=30,b=.05);sph(0,.1+h,0,r*.98,'gloss',W,sy=.35,n=28);[cyl(0,y,0,r+.006,.05,'gloss',c,n=30,cap=False) for y in(.16,.1+h-.1)];cyl(0,.1+h+r*.3,0,.05,.05,'brass',BR,n=12);ext(0,.1+h*.52,r*.97,rrect(r*1.5,.2,.04),.05,'gloss',c,.01);txt(t,0,.1+h*.52-r*.18,r+.022,r*.37,'gloss',W,.02)
    tank(-1.02,-.1,.27,.75,'#e0402c','SOUP',14);tank(1.16,.04,.22,.52,'#e8a020','PEAS',-14)
    tube([(-1.02,1.02,-.1),(-1.02,1.3,-.05),(-.7,1.25,.1),(-.5,.9,.16),(-.32,.82,.04)],.045,'rubber','#e8c030',10,sm=6);cyl(-.38,.8,.05,.055,.06,'brass',BR,rz=-70,n=12)
    tube([(-.8,.3,.0),(-.72,.14,.3),(-.35,.13,.48),(-.12,.13,.4),(-.05,.34,.24)],.045,'rubber','#e0402c',10,sm=6)
    tube([(1.16,.8,.04),(1.14,1.05,.06),(.8,1.1,.12),(.5,.75,.16),(.3,.72,.05)],.035,'rubber','#48b060',10,sm=6)
    # valve, spill, spoon flag, cheese
    with T(-.62,.1,.3):cyl(0,0,0,.03,.26,'brass',BR,n=10);tor(0,.27,0,.07,.013,'gloss',R_,n=18,m=6);[tube([(-.07*cos(a),.27,-.07*sin(a)),(.07*cos(a),.27,.07*sin(a))],.008,'gloss',R_,5) for a in(0,pi/2)]
    blob(-.28,.1,.5,.15,'glaze','#e8602c',sy=.12,sz=.55,amp=.3,n=16);[bx(-.33+.05*k,.115,.5+.02*(k%2),.03,.02,.03,'food',pick('#f8a030','#58a838'),ry=k*35) for k in range(4)]
    cyl(-1.36,.08,.1,.014,.7,'chrome','#f0f2f4',n=6);grid(lambda u,v:(-1.35+.34*u,.78-.22*v,.1+.02*sin(u*8)),9,4,'fabric','#3a8ac8',both=True);ext(-1.18,.67,.13,[(-.02,-.09),(.02,-.09),(.015,.02),(.045,.05),(.04,.09),(0,.11),(-.04,.09),(-.045,.05),(-.015,.02)],.01,'fabric',W,.002)
    ext(.6,.17,.46,[(-.17,0),(.17,0),(-.17,.17)],.17,'food','#f8d058',.012,ry=-24);[cyl(.6+a,.17+b,.52,.022,.03,'food','#d8a030',rx=90,ry=-24,n=9) for a,b in((-.08,.04),(-.1,.11),(.01,.045))]
@fit(z=-.05)
def L_diningcar():
    # the back porch of a very hungry train
    GN='#1f5a48';CR_='#f8ecd0'
    # track
    for i in range(3):box(0,0,-.32+i*.32,2.2,.06,.16,'weather','#6a4c38',.015)
    for s in(-1,1):box(s*.62,.05,-.05,.07,.07,1.05,'steel',ST,.01)
    # underframe, buffers, wheels
    box(0,.24,-.08,2.2,.14,.94,'iron',IR,.03)
    for s in(-1,1):cyl(s*.62,.24,-.42,.2,.08,'iron','#4a4c56',rz=90,n=26);cyl(s*.8,.27,.34,.06,.14,'iron',IR,rx=90,n=14);cyl(s*.8,.27,.46,.12,.035,'steel',ST,rx=90,n=22)
    tube([(0,.24,.38),(0,.2,.5),(0,.28,.53)],.035,'iron','#6a6c78',8,sm=3)
    box(0,.38,.0,2.3,.05,1.0,'oak','#b8743a',.012)
    # end wall
    box(0,.43,-.42,2.2,1.45,.12,'gloss',GN,.03);[box(s*1.08,.43,-.4,.1,1.45,.18,'gloss','#17463a',.02) for s in(-1,1)]
    for y in(.62,1.02):[box(s*.7,y,-.352,.62,.02,.012,'gold',GO,.004) for s in(-1,1)]
    ext(0,.43,-.36,arch(.62,1.28),.05,'walnut','#7a4426',.012);ext(0,1.2,-.33,arch(.4,.4),.02,'emit','#ffdc90',.004);box(0,.55,-.335,.42,.5,.02,'walnut','#93573a',.01);sph(.23,1.05,-.32,.028,'brass',BR,n=8);[box(0,1.2+0*k,-.315,.015,.38,.01,'walnut','#7a4426',.003) for k in(0,)]
    for s in(-1,1):
        ext(s*.7,1.38,-.35,rrect(.5,.6,.06),.04,'brass',BR,.01);ext(s*.7,1.38,-.33,rrect(.42,.52,.04),.02,'emit','#ffdc90',.004)
        for k in(-1,1):grid(lambda u,v:(s*.7+k*(.21-.15*u*(1-.5*sin(v*pi))),1.62-.42*v,-.31+.012*sin(u*20)),8,6,'fabric','#c8302c',both=True)
        lathe(s*.7,1.13,-.29,[(0,0),(.05,0),(.02,.03),(.02,.08)],'brass',BR,12);lathe(s*.7,1.2,-.29,[(.09,0),(.04,.1),(0,.1)],'fabric','#f0b040',14)
    # roof with lantern top
    def rf(o,x0=1.24):return [(-x0,0),(x0,0)]+[(x0*cos(pi*i/14),.02+.26*sin(pi*i/14)+o) for i in range(0,15)]
    ext(0,1.86,-.08,rf(.04),.98,'gloss','#3a3a48',.03);ext(0,1.86,.42,rf(.0,1.2),.04,'gold',GO,.01);ext(0,1.885,.44,rf(-.03,1.1),.03,'gloss',GN,.006)
    txt('SECOND HELPINGS',0,1.925,.46,.1,'gold','#ffe08a',.015);[sph(1.2*cos(pi*i/12),1.88+.26*sin(pi*i/12),.45,.026,'emit','#ffe0a0',n=7) for i in range(13)]
    for s in(-1,1):cyl(s*1.1,.43,.38,.03,1.45,'brass',BR,n=12);[sph(s*1.1,y,.38,.045,'brass','#f0c860',n=10) for y in(.95,1.8)];tube([(s*1.1,1.6,.38),(s*.95,1.78,.38),(s*.75,1.86,.38)],.016,'brass',BR,6,sm=3)
    # railing
    for y,r in((.98,.026),(.56,.016)):tube([(-1.1,y,-.3),(-1.1,y,.4),(-.0,y,.46),(1.1,y,.4),(1.1,y,-.3)],r,'brass',BR,9,sm=1)
    for i in range(23):x=-1.05+i*.0955;z=.4+.06*(1-abs(x)/1.1);cyl(x,.43,z,.011,.55,'brass',BR,n=6) if abs(x)>.38 else 0
    for s in(-1,1):[cyl(s*1.1,.43,-.2+k*.14,.011,.55,'brass',BR,n=6) for k in range(4)]
    for k in range(4):[tor(s*(.5+.15*k),.88,.445-.012*k,.055,.008,'brass','#f0c860',rx=90,n=14,m=5) for s in(-1,1)]
    # round sign
    cyl(0,.76,.46,.37,.05,'gloss','#a82030',rx=90,n=40);tor(0,.76,.51,.36,.026,'brass',BR,rx=90,n=40,m=8);txt('PIE',0,.76,.51,.17,'gloss',CR_,.02);txt('EXPRESS',0,.64,.51,.075,'gloss','#f8d060',.014);ext(0,.99,.51,reg(5,.05,90,.02),.015,'gold',GO);[sph(sin(tau*k/16)*.32,.76+cos(tau*k/16)*.32,.515,.015,'emit','#ffe0a0',n=6) for k in range(16)]
    # lamps, steps, table with supper
    for s in(-1,1):
        with T(s*1.1,1.12,.44):cyl(0,-.04,0,.07,.03,'brass',BR,n=14);cyl(0,-.01,0,.055,.12,'emit',['#ff4a3a','#50e070'][s>0],n=14);lathe(0,.11,0,[(.075,0),(.03,.05),(0,.06)],'brass',BR,14)
        for k in range(3):box(s*(1.2+.07*k),.26-.11*k,.05,.12,.03,.42,'oak','#b8743a',.008)
    with T(.52,.43,.02):
        cyl(0,0,0,.02,.36,'brass',BR,n=8);cyl(0,0,0,.12,.02,'brass',BR,n=16);cyl(0,.36,0,.25,.02,'oak',WD,n=26);grid(lambda u,v:(sin(u*tau)*(.02+.26*v),.385-.12*max(0,v-.9)*10,cos(u*tau)*(.02+.26*v)),28,8,'fabric','#fffaf0');lathe(0,.39,0,[(0,0),(.1,0),(.13,.05),(.12,.06),(0,.075)],'bread','#d8944a',18);[bx(0,.445,0,.02,.012,.2,'bread','#f0c880',ry=a) for a in(0,60,120)];cup(-.15,.39,.1,.035);steam(0,.5,0,.5,n=3)
    with T(-.5,.43,.05,20):box(0,.2,0,.3,.05,.28,'leather','#a82030',.02);[cyl(a,.0,b,.014,.2,'walnut',DW,n=6) for a in(-.12,.12) for b in(-.1,.1)];box(0,.22,-.13,.3,.4,.04,'leather','#a82030',.02);catnap(0,.25,.0,.12,'#f0a04a','#fff2e0',0)
@fit(z=-.05)
def L_rooftop():
    # the water tower that is mostly soup
    BRK='#a8583e'
    box(0,0,-.05,2.6,.1,.95,'plaster','#8a8a92',.02)
    for i in range(12):
        for j in range(2):box(-1.2+i*.218+.05*(j%2),.1+j*.11,.36,.2,.1,.12,'brick',pick('#b0604a','#a05440','#c07054'),.012)
    box(0,.32,.36,2.62,.05,.18,'stone','#c8bca8',.015)
    # legs
    for x in(-.42,.42):
        for z in(-.34,.14):tube([(x*1.25,.1,z*1.1),(x,.88,z)],.032,'iron','#5a4a48',8)
    for z in(-.34,.14):[tube([(s*.5,.2,z*1.08),(-s*.43,.8,z)],.012,'steel',ST,5) for s in(-1,1)]
    for s in(-1,1):[tube([(s*.5,.2,-.36*k-.1*(k<0)*0),(s*.43,.8,.14 if k>0 else -.34)],.012,'steel',ST,5) for k in(1,)]
    cyl(0,.1,-.1,.05,.8,'copper',CU,n=12)
    # tank
    with T(0,.86,-.1):
        cyl(0,0,0,.66,.05,'weather','#6a4c38',n=28);n=26
        for k in range(n):
            a=tau*k/n
            if cos(a)>-.5:box(sin(a)*.585,.05,cos(a)*.585,.142,.82,.04,'weather',pick('#b88a5c','#a87a4e','#c49868'),.01,ry=math.degrees(a))
        cyl(0,.05,0,.57,.8,'weather','#7a5a3e',n=26)
        for y in(.14,.36,.58,.8):tor(0,y,0,.612,.013,'iron','#6a6c74',n=40,m=6);box(.33,y-.03,.52,.05,.06,.04,'iron',IR,.008,ry=32)
        lathe(0,.87,0,[(.74,-.03),(.72,.0),(.0,.46)],'copper','#4a9a88',18,hard=25);[tube([(sin(a)*.735,.875,cos(a)*.735),(0,1.34,0)],.014,'copper','#62b8a4',5) for a in [tau*k/18 for k in range(18)]];sph(0,1.35,0,.06,'copper','#62b8a4',n=12);tor(0,.85,0,.735,.02,'copper','#62b8a4',n=40,m=6)
        # ladder
        for s in(-1,1):tube([(.5+s*.07,-.72,.44-s*.04),(.45+s*.07,.86,.46-s*.045)],.012,'iron','#c8a030',5)
        [tube([(.43+.005*0,-.62+k*.16,.48),(.57,-.62+k*.16,.4)],.009,'iron','#c8a030',5) for k in range(9)]
        # tap dripping into a pot
        tube([(-.45,.1,.4),(-.5,.1,.52),(-.5,.0,.54)],.03,'brass',BR,8,sm=3);cyl(-.5,.13,.5,.012,.05,'brass',BR,n=6);box(-.5,.18,.5,.1,.018,.025,'gloss',RD,.006)
    lathe(-.52,.1,.2,[(0,0),(.11,0),(.13,.03),(.13,.16),(.145,.17)],'copper',CU,20);cyl(-.52,.22,.2,.125,.015,'syrup','#e87a2c',n=18);tube([(-.5,.84,.42),(-.51,.3,.26)],.008,'syrup','#e87a2c',5)
    # the big letters
    for i,ch in enumerate('EAT'):
        x=-.5+i*.5
        ext(x,.62+0,.0,[(0,0)]*0 or rrect(.02,.02,.004),.01,'iron',IR) if 0 else None
        txt(ch,x,1.0,.46,.44,'gloss','#d8302a',.09);txt(ch,x,1.0+.028,.51,.385,'emit','#ffe6a8',.012)
        for s in(-1,1):cyl(x+s*.12,.36,.43,.014,.66,'iron',IR,n=6)
    box(0,.97,.43,1.6,.03,.1,'iron',IR,.008);tube([(-.72,1.2,.42),(-.5,1.15,.35)],.014,'iron',IR,5);tube([(.72,1.2,.42),(.5,1.15,.35)],.014,'iron',IR,5)
    ext(.98,1.2,.42,[(-.12,-.05),(.04,-.05),(.04,-.13),(.22,.0),(.04,.13),(.04,.05),(-.12,.05)],.05,'gloss','#f0b820',.01,rz=-38);cyl(.92,.36,.42,.014,.8,'iron',IR,n=6);[sph(.92+.055*k,1.25-.043*k,.455,.017,'emit','#ffffff',n=6) for k in range(4)]
    # pigeons
    def pigeon(x,y,z,s,c,ry=0,hat=0):
        with T(x,y,z,ry,s=s):
            sph(0,.1,0,.085,'fabric',c,sx=.85,sy=.85,sz=1.35,n=14);sph(0,.19,.09,.05,'fabric',pick('#4a7a8a','#6a5a9a'),n=12);sph(0,.235,.105,.044,'fabric',c,n=10);cyl(0,.225,.14,.013,.04,'gloss','#f0a030',r2=.003,rx=95,n=6);eyes(0,.25,.135,.025,.01);[sph(s_*.065,.11,-.02,.07,'fabric','#b8bcc8',sx=.3,sy=.6,sz=1.3,n=8) for s_ in(-1,1)];box(0,.07,-.15,.08,.02,.1,'fabric','#5a5e6c',.006,rx=12);[cyl(s_*.03,0,.0,.006,.05,'gloss','#f08060',n=5) for s_ in(-1,1)]
            if hat:cyl(0,.27,.1,.04,.03,'fabric','#ffffff',n=12);blob(0,.32,.1,.05,'fabric','#ffffff',sy=.7,amp=.12,n=10)
    pigeon(-.95,.37,.36,1.25,'#8a90a4',25);pigeon(-1.18,.37,.34,1.15,'#a8acb8',-20,1);pigeon(-.5,1.44,.46,1.1,'#8a90a4',10);pigeon(.3,1.91,.18,1.1,'#d8d4cc',-30);pigeon(1.15,.37,.38,1.25,'#8a90a4',-30);pigeon(.5,1.44,.46,1.0,'#a8acb8',-25,1)
    # vents, skylight, tomato pots
    with T(1.05,.1,-.22):cyl(0,0,0,.1,.55,'steel',ST,n=16);sph(0,.66,0,.14,'steel',ST,sy=.85,n=18);[box(sin(a)*.12,.57,cos(a)*.12,.02,.18,.03,'steel','#8a8e98',.004,ry=math.degrees(a)) for a in [tau*k/12 for k in range(12)]]
    with T(-1.05,.1,-.15):box(0,0,0,.42,.3,.42,'brick','#a05440',.015);box(0,.3,0,.48,.05,.48,'stone','#c8bca8',.012);[(cyl(k*.1,.35,0,.07,.24,'clay','#c8683c',n=14),steam(k*.1,.62,0,.45,'#f0f0f4',3)) for k in(-1,1)]
    with T(.62,.1,.18):lathe(0,0,0,[(0,0),(.09,0),(.12,.16),(.13,.18),(.1,.18)],'clay','#c8683c',16);[leaf(rnd(-.04,.04),.15,rnd(-.04,.04),.22,.1,k*40,-rnd(45,80),'#4a9a3a') for k in range(10)];[sph(.09*sin(k*1.7),.24+.04*k,.08*cos(k*1.7),.035,'glaze','#e8382a',n=8) for k in range(5)]
def bisc(x,y,z,r,h,col='#d8a050',n=18,ic=None):
    """a round biscuit with a crimped edge"""
    m=n;pr=[];V=0
    lathe(x,y,z,[(r*.94,0),(r,h*.3),(r,h*.7),(r*.94,h),(0,h)],'bread',col,n,wob=.0)
    if ic:lathe(x,y+h*.8,z,[(r*1.0,0),(r*.97,h*.35),(r*.85,h*.5),(0,h*.5)],'cream',ic,n,hard=181)
@fit(z=-.06)
def L_biscuittin():
    # Castle Crumb, garrison of twelve
    B1='#dca654';B2='#c88a3c';CRM='#fff2d4';CH='#6a3a22'
    # the tin
    with T(0,0,-.06,sz=.42):cyl(0,0,0,1.3,.3,'gloss','#24508a',n=56,b=.03);cyl(0,.27,0,1.33,.05,'gold',GO,n=56);cyl(0,.32,0,1.25,.02,'food','#e8c890',n=52);[lathe(0,y,0,[(1.303,0),(1.303,.014)],'gold',GO,56) for y in(.05,.21)]
    for k in range(-5,6):a=rad(k*14);x,z=sin(a)*1.3,-.06+cos(a)*1.3*.42;flower(x,.14,z+.012,.06,'#f8f0dc','#e8483a',rx=0,ry=k*11,n=6)
    def tower(x,z,r,n,roof,h=.075):
        y=.33
        for i in range(n):bisc(x,y,z,r*(1 if i%2 else .97),h,[B1,B2][i%2] if i%4!=3 else CH,17);y+=h;cyl(x,y,z,r*.88,.02,'cream',CRM if i%3 else '#f8a8b8',n=14,cap=False);y+=.016
        bisc(x,y,z,r*1.14,h,B1,24);y+=h
        for k in range(8):a=tau*k/8;box(x+sin(a)*r*1.0,y-.01,z+cos(a)*r*1.0,r*.42,.09,r*.24,'food',CH if k%2 else '#8a5030',.012,ry=math.degrees(a))
        if roof:
            lathe(x,y+.03,z,[(r*.98,0),(r*.9,.04),(0,r*2.3)],'bread','#e0b068',18);[tube([(x+sin(a+t*s)*r*(.92-.9*t),y+.07+t*(r*2.3-.05),z+cos(a+t*s)*r*(.92-.9*t)) for t in(0,.33,.66,1)],.007,'bread','#b87838',4) for s in(-1,1) for a in [tau*k/7 for k in range(7)]];lathe(x,y+.03+r*1.45,z,[(r*.42,0),(r*.4,r*.2),(0,r*.95)],'cream',roof,14,hard=181);sph(x,y+.03+r*2.42,z,.035,'glaze','#e02a3a',n=10)
        return y
    tower(-.82,.02,.21,8,'#f8a8b8');tower(.82,.02,.21,8,'#a8e0c8');tower(-.3,-.36,.19,12,'#a8d0f8');tower(.3,-.36,.19,12,'#f8d878')
    # wafer walls
    def wafer(x,y,z,w,h,d,ry=0):
        with T(x,y,z,ry):
            box(0,0,0,w,h,d*.6,'cream','#f4c8a0',.008)
            for zz in(-1,1):box(0,0,zz*d*.34,w,h,d*.3,'bread','#e0b068',.008)
            for i in range(1,int(w/.085)):bx(-w/2+i*w/int(w/.085),.01,d*.49,.01,h-.02,.008,'bread','#b87838')
            for j in range(1,int(h/.085)):bx(0,j*h/int(h/.085),d*.49,w-.02,.01,.008,'bread','#b87838')
    for s in(-1,1):wafer(s*.5,.33,.02,.44,.62,.14)
    wafer(0,.33,-.3,.5,1.1,.12)
    for s in(-1,1):[box(s*(.34+k*.14),.95,.02,.09,.09,.16,'food',CH,.012) for k in range(3)]
    # gatehouse: a square biscuit with an arched hole, tea behind
    ext(0,.33,.06,[(-.36,0),(-.36,.94),(.36,.94),(.36,0)][::-1],.2,'bread',B1,.03,holes=[[(a,b+.03) for a,b in arch(.42,.6)]]);ext(0,.33,-.03,arch(.42,.62),.02,'food','#3a2016');n=11
    for i in range(n):a=pi*i/(n-1);dot(cos(a)*.27,.75+sin(a)*.27,.155,.032,'cream',CRM,rx=90,n=8)
    [dot(x,y,.162,.012,'bread','#8a5a28',rx=90,n=6) for x in(-.3,.3) for y in(.42,.54,.66)]
    for k in range(4):box(-.27+k*.18,1.26,.06,.11,.1,.22,'food',CH,.012)
    ext(0,1.15,.17,reg(5,.075,90,.035),.03,'gold',GO,.006)
    # lid drawbridge with chains
    with T(0,.385,.17,0,5,sz=.8):
        cyl(0,-.03,.24,.29,.04,'gloss','#24508a',n=40);tor(0,-.0,.24,.29,.022,'gold',GO,n=40,m=7);tor(0,.012,.24,.2,.01,'gold',GO,n=32,m=5);txt('CRUMBS',0,.012,.27,.062,'gloss','#f8f0dc',.012,rx=-90)
    for s in(-1,1):
        p=hang(0,0,1,1,0,0,9)
        for k in range(9):t=k/8;tor(s*(.2+.06*t),.98-.62*t,.18+.28*t,.026,.008,'gold',GO,rx=65,ry=90*(k%2),n=10,m=4)
    # flags, guards
    for x,z,y in((-.3,-.36,2.06),(.3,-.36,2.06)):pass
    cyl(0,1.4,-.3,.012,.62,'pine','#d8a868',n=6);grid(lambda u,v:(.012+.36*u,2.0-.24*v+.02*sin(u*7),-.3+.03*sin(u*7)),9,4,'fabric','#e8483a',both=True);cyl(.18,1.8,-.27,.06,.015,'bread',B1,rx=90,n=14)
    for x,z in((-.46,.42),(.46,.42)):
        with T(x,.33,z-.05):
            ext(0,.15,0,[(-.05,-.15),(-.012,-.15),(0,-.06),(.012,-.15),(.05,-.15),(.04,-.01),(.09,.01),(.09,.045),(.04,.05),(.055,.11),(.03,.155),(-.03,.155),(-.055,.11),(-.04,.05),(-.09,.045),(-.09,.01),(-.04,-.01)],.045,'bread','#b8703a',.012,back=True);[dot(q*.018,.255,.023,.008,'cream','#ffffff',rx=90,n=5) for q in(-1,1)];[dot(0,.13+q*.035,.023,.008,'glaze',RD,rx=90,n=5) for q in(0,1)];tube([(.1,.0,.01),(.1,.36,.01)],.007,'chrome','#f0f2f4',5);ext(.1,.4,.01,rrect(.045,.09,.02),.012,'chrome','#f0f2f4',.003,back=True)
    # crumbs, a mug of tea as the lake
    for i in range(14):blob(rnd(-1.3,1.3),.02,rnd(.4,.55),rnd(.015,.035),'bread',B2,amp=.2,n=7,seed=i)
    with T(1.36,0,.28):lathe(0,0,0,[(0,0),(.15,0),(.16,.02),(.16,.3),(.145,.3),(.14,.25),(0,.25)],'gloss','#e8483a',26);cyl(0,.24,0,.145,.015,'syrup','#a05a24',n=22);tube([(.15,.24,0),(.25,.2,0),(.24,.09,0),(.15,.06,0)],.02,'gloss','#e8483a',7,sm=4);[tube([(-.1,.18,.02),(-.13,.36,.06),(-.17,.4,.08)],.0001,'pine',WD) for k in range(0)];cyl(-.02,.25,.02,.09,.03,'bread',B1,n=18,rx=16)
    for i in range(3):bisc(-1.34+.03*(i%2),i*.06,.3,.15,.055,[B1,CH,B2][i],20)
@fit(z=-.05)
def L_stormdeck():
    # the weather is getting into the soup
    DK=('#a8743e','#98663a','#b88248');WV='#2a7a9a';FO='#f4fcff'
    with T(0,0,0,0,0,-2.5):
        for i in range(7):box(0,.05,-.42+i*.14,2.7,.1,.134,'oak',pick(*DK),.012)
        box(0,0,-.0,2.6,.06,1.0,'oak',DW,.01)
        # rail
        for i in range(12):
            x=-1.28+i*.233;lathe(x,.15,-.4,[(.03,0),(.05,.08),(.025,.16),(.045,.28),(.025,.42),(.03,.5)],'oak','#f0e4cc',10) if abs(x+.02)>.15 else 0
        box(0,.64,-.4,2.72,.07,.14,'oak','#8a4c28',.02)
        # mast
        cyl(.02,.1,-.3,.13,2.2,'oak','#c08a50',r2=.09,n=20);[tor(.02,y,-.3,.125-.02*(y/2),.018,'iron',IR,n=20,m=6) for y in(.4,.95,1.5,1.95)]
        cyl(-1.05,1.95,-.26,.05,2.14,'oak','#a8703c',rz=-90,n=12)
        for i in range(8):
            x=-1.02+i*.26;tube([(x+.26*q/6,1.82-.03*sin(pi*q/6),-.2) for q in range(7)],[.075,.125,.145,.125,.075],'fabric',['#f8f0dc','#d8483a'][i%2],14);tor(x,1.84,-.2,.095,.018,'fabric','#c8a868',rz=90,n=14,m=6);tube([(x,1.76,-.12),(x+.02,1.6-.03*(i%2),-.1)],.01,'fabric','#c8a868',4)
        for s in(-1,1):tube([(.02+s*.05,2.25,-.3),(s*1.22,.7,-.4)],.012,'fabric','#c8a868',5);tube([(.02+s*.05,2.2,-.3),(s*.85,.7,-.4)],.012,'fabric','#c8a868',5);[tube([(s*(1.2-.142*k)*1.0,.75+.18*k,-.395),(s*(.84-.1*k),.75+.18*k,-.395)],.008,'fabric','#d8b878',4) for k in range(7)]
        cyl(.02,2.28,-.3,.012,.16,'oak',WD,n=6);grid(lambda u,v:(.03+.34*u,2.44-.18*v+.03*sin(u*8),-.3+.03*cos(u*8)),9,4,'fabric','#1f2a4a',both=True)
        # bell on its bracket
        with T(.62,.1,.12):
            for s in(-1,1):box(s*.2,0,0,.06,.78,.08,'oak','#8a4c28',.012)
            box(0,.76,0,.54,.07,.1,'oak','#8a4c28',.015);lathe(0,.36,0,[(.2,0),(.17,.05),(.13,.2),(.1,.29),(.05,.34),(0,.35)],'brass',BR,26);tor(0,.37,0,.192,.014,'brass','#f0c860',n=26,m=6);sph(0,.34,0,.04,'iron',IR,n=9);tube([(0,.32,0),(.03,.16,.06),(.02,.06,.08)],.012,'fabric','#f0e4cc',6,sm=3);cyl(0,.7,0,.025,.07,'brass',BR,n=8);txt('LUNCH',0,.775,.055,.05,'gold',GO,.01)
        # lantern on the mast
        with T(.36,1.2,-.1):tube([(-.3,.34,-.15),(0,.38,0),(0,.3,0)],.014,'iron',IR,6,sm=3);cyl(0,0,0,.1,.03,'brass',BR,n=16);cyl(0,.03,0,.07,.18,'emit','#ffc860',n=16);[cyl(sin(a)*.085,.03,cos(a)*.085,.008,.18,'brass',BR,n=5) for a in [tau*k/6 for k in range(6)]];lathe(0,.21,0,[(.11,0),(.05,.08),(.02,.1)],'brass',BR,16)
        # ropes, barrel, soup pot sliding
        for k in range(4):tor(1.12,.12+.035*k,.28,.17-.012*k,.02,'fabric',pick('#d8b878','#c8a868'),n=24,m=7)
        with T(.0,.1,.3,0,0,9):lathe(0,0,0,[(0,0),(.17,0),(.185,.03),(.185,.2),(.2,.21)],'iron','#3a4a5a',24);cyl(0,.18,0,.18,.02,'syrup','#e88a30',n=22);[tor(s*.2,.14,0,.04,.012,'iron','#3a4a5a',rx=90,n=12,m=5) for s in(-1,1)];tube([(-.12,.2,.02),(-.24,.16,.08),(-.26,-.0,.1)],[.06,.045,.06],'syrup','#e88a30',8,sm=3);tube([(.05,.2,0),(.2,.42,.02)],.012,'oak',OK,6)
    # the wave: slices of water, each a little shorter than the one behind
    def wave(k):
        o=[(-1.42,0),(-1.44,.5),(-1.4,1.0),(-1.28,1.45),(-1.04,1.8),(-.72,1.98),(-.4,1.94),(-.17,1.74),(-.08,1.46),(-.14,1.2),(-.22,1.36),(-.34,1.52),(-.52,1.56),(-.7,1.42),(-.8,1.16),(-.8,.86),(-.7,.56),(-.5,.32),(-.2,.17),(.1,.1),(.1,0)]
        p=np.array(o);q=[]
        for i in range(len(p)-3 if 0 else len(p)):
            a_,b_,c_,d_=p[max(i-1,0)],p[i],p[min(i+1,len(p)-1)],p[min(i+2,len(p)-1)]
            for t in(0,.5):q.append(tuple(.5*((2*b_)+(-a_+c_)*t+(2*a_-5*b_+4*c_-d_)*t*t+(-a_+3*b_-3*c_+d_)*t**3)))
        return [(-1.42+(x+1.42)*(1-.09*k)+.02*k,max(0,y)*(1-.13*k)) for x,y in q[:-1]]
    for k,(z,c,d) in enumerate(((-.2,'#1f6a90',.34),(.06,'#2f8fb0',.2),(.24,'#58b8cc',.18))):
        w=wave(k);ext(0,.08,z,w,d,'gloss',c,.03)
        for i in range(9,17):sph(w[i][0],.08+w[i][1],z+d*.3,rnd(.07,.115)*(1-.1*k),'cream',FO,n=9)
        for i in range(17,21):sph(w[i][0]+.0,.08+w[i][1]-.02,z+d*.3,rnd(.06,.1),'cream',FO,n=9)
        for j in range(3):
            u=.10+.09*j;tube([(w[i][0]+(w[40-i][0]-w[i][0])*u if 0 else w[i][0]+u*(1-.0*i),.08+w[i][1]*(1-.04*j)-u*.35*(i>8),z+d/2+.004) for i in range(2,12)],[.006,.016,.006],'gloss','#c8f0f4',5)
    for i in range(16):sph(rnd(-1.35,-.2),rnd(.6,1.9),rnd(.2,.5),rnd(.015,.04),'water' if i%2 else 'cream','#d8f8ff',n=7)
    blob(-.85,.12,.34,.36,'cream',FO,sy=.2,sz=.45,amp=.3,f=3,n=20);[sph(rnd(-1.25,-.45),.17,rnd(.2,.46),rnd(.05,.1),'cream',FO,n=9) for i in range(12)]
    with T(-.62,.95,.42,-20,0,34):blob(0,0,0,.13,'glaze','#f08a4a',sx=1.7,sy=.8,sz=.55,amp=.02,n=16);ext(-.24,0,0,[(.05,0),(-.1,.11),(-.05,0),(-.1,-.11)],.03,'glaze','#e8702c',.008,back=True);eyes(.12,.03,.05,.0,.025);ext(0,.1,0,[(-.08,0),(.06,0),(-.05,.08)],.02,'glaze','#e8702c',.005,back=True)
def bone(a,b,r,k=1.6,col='#f4e6c4'):
    a=np.array(a,float);b=np.array(b,float);tube([a,(a+b)/2,b],[r,r*.75,r],'plaster',col,8);d=(b-a)/np.linalg.norm(b-a);n=np.cross(d,[0,0,1]);n/=np.linalg.norm(n)+1e-6
    for p in(a,b):[sph(*(p+n*s*r*.7),r*k*.72,'plaster',col,n=8) for s in(-1,1)]
@fit(z=-.05)
def L_dinodig():
    # a very old lunch guest, half dug out
    BN='#f4e6c4';SA='#c8965a'
    blob(0,.05,-.05,1.38,'sandst',SA,sy=.2,sz=.42,amp=.16,f=2,n=36,flat=-.03)
    ext(-.1,0,-.46,[(-1.3,0),(1.3,0),(1.25,.7),(.8,1.0),(.3,.86),(-.2,1.05),(-.8,.8),(-1.2,.9)],.2,'rock','#a8683c',.05);[tube([(-1.35+.25*k,y+.03*sin(k*1.7),-.345) for k in range(11)],.03,'rock',c,6) for y,c in((.35,'#d8a060'),(.55,'#8a5030'),(.73,'#e0b070'))]
    # spine: tail left, up the neck on the right
    S=[(-1.25,.3,.12),(-1.0,.48,.05),(-.7,.68,-.02),(-.35,.84,-.06),(0,.88,-.06),(.32,.82,-.04),(.52,.95,.0),(.64,1.25,.04),(.66,1.6,.08),(.6,1.88,.13)]
    q=[];P_=np.array(S)
    for i in range(27):t=i/26*9;j=min(int(t),8);f=t-j;a,b,c,d=[P_[min(max(j+k,0),9)] for k in(-1,0,1,2)];q.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    tube(q,.028,'plaster','#d8c498',7)
    for i,p in enumerate(q):
        r=.045+.05*math.exp(-((i-10)/6)**2) if i<19 else .056;sph(*p,r,'plaster',BN,sy=.9,n=9)
        if i<26:d=q[i+1]-p;ang=math.degrees(math.atan2(d[1],d[0]))
        ext(p[0]-.0,p[1],p[2],[(-r*.45,r*.5),(r*.45,r*.5),(r*.15,r*1.9),(-r*.25,r*1.8)],.03,'plaster',BN,.006,rz=ang,back=True)
    # ribs
    for i in range(7):
        x=-.42+i*.12;y=.86-.02*abs(i-3);w=.24+.09*sin(pi*(i+.6)/7.2)
        for s in(-1,1):tube([(x,y,-.06),(x+.01,y-.02,-.06+s*w*.75),(x+.03,y-.25,-.06+s*w),(x+.05,y-.48,-.06+s*w*.72)],[.03,.028,.024,.014],'plaster',BN,7,sm=4)
    # legs and hips
    bone((-.52,.72,.12),(-.6,.36,.3),.045);bone((-.6,.36,.3),(-.5,.1,.34),.036);[bone((-.5,.12,.36),(-.56+.06*k,.09,.5),.018) for k in range(3)];blob(-.5,.76,.0,.17,'plaster',BN,sz=1.3,amp=.1,n=14)
    bone((.36,.74,.16),(.5,.62,.4),.038);bone((.5,.62,.4),(.72,.92,.44),.03)
    # spoon held up
    with T(.76,.98,.45,-10,0,-14):tube([(0,-.22,0),(0,.3,0)],.02,'steel','#e8ecf0',8);sph(0,.42,0,.1,'steel','#e8ecf0',sy=1.35,sz=.35,n=16);[bone((-.03,.0+.05*k,.02),(.05,.0+.05*k,.035),.013) for k in range(3)]
    # skull, with a napkin and a grin
    with T(.58,2.0,.14,-58,4):
        sph(0,.02,.0,.15,'plaster',BN,sx=.95,sy=.9,sz=1.15,n=18);tube([(0,.03,.06),(0,.0,.22),(0,-.02,.4),(0,-.03,.5)],[.13,.115,.125,.085],'plaster',BN,14,sm=3);sph(0,-.02,.49,.105,'plaster',BN,sx=1.1,sy=.75,n=14);tube([(0,-.1,.02),(0,-.15,.2),(0,-.15,.42),(0,-.13,.5)],[.07,.075,.09,.06],'plaster','#e0cfa4',12,sm=3)
        for s in(-1,1):
            sph(s*.105,.1,.1,.062,'plaster','#fffaf0',n=12);sph(s*.125,.115,.145,.034,'gloss','#241a18',n=9);sph(s*.12,.135,.172,.011,'gloss','#ffffff',n=5);tube([(s*.05,.17,.12),(s*.13,.185,.1)],.016,'plaster',BN,6);dot(s*.045,.045,.52,.018,'paint','#5a4030',rx=30)
            for k in range(6):bx(s*(.105-.004*k),-.105,.2+.055*k,.02,.04,.026,'plaster','#fffaf0')
        ext(0,.15,-.02,[(-.07,0),(.06,0),(-.06,.1)],.03,'plaster',BN,.006,ry=90,back=True)
    grid(lambda u,v:(.61+(.05+.13*v)*sin((u-.5)*3.6)*1.05,1.72-.3*v,.1+.09+.07*cos((u-.5)*3.6)+.05*v),9,5,'fabric','#d8302c',both=True,flip=True);tor(.63,1.74,.1,.075,.02,'fabric','#d8302c',rx=12,n=16,m=6)
    # scaffold
    for x in(.96,1.36):[cyl(x,0,z,.02,1.62,'pine','#d8a860',n=7) for z in(-.3,.1)]
    for y in(.62,1.22):[box(1.16,y,-.3+k*.135,.56,.03,.12,'pine',pick('#d8a868','#c08a50'),.006) for k in range(4)]
    tube([(.96,.1,.12),(1.36,.6,.12)],.013,'pine','#b87c44',5);tube([(1.36,.66,.12),(.96,1.2,.12)],.013,'pine','#b87c44',5);[tube([(.94,y,.12),(1.38,y,.12)],.013,'pine','#b87c44',5) for y in(.6,1.2,1.58)]
    for x in(1.08,1.24):cyl(x,0,.24,.015,.68,'pine','#c89050',n=6,rx=-8)
    [cyl(1.08,.1+k*.13,.235-.019*k,.011,.16,'pine','#c89050',rz=-90,n=6) for k in range(5)]
    with T(1.24,1.25,-.05):lathe(0,0,0,[(0,0),(.08,0),(.1,.14),(.105,.14),(.085,.02)],'steel',ST,16);tube([(-.02,.05,0),(-.08,.26,.03)],.012,'oak',OK,6);[tube([(.03,.08,0),(.05,.24,.02)],.01,'oak',WD,5)]
    lathe(1.05,.65,.02,[(0,0),(.055,0),(.06,.12),(.03,.15)],'gloss','#e8483a',14);cyl(1.05,.8,.02,.035,.04,'gloss','#f8f0e0',n=12)
    # string grid, sign, tools
    for s in(-1.3,-.2):cyl(s,.05,.5,.014,.26,'pine','#e8b060',n=5)
    tube([(-1.3,.28,.5),(-.2,.28,.5)],.005,'fabric','#ffffff',4)
    with T(-1.08,.08,.36,14):cyl(0,0,0,.018,.5,'pine',WD,n=6);ext(0,.52,.02,rrect(.5,.22,.03),.03,'pine','#d8a868',.008);txt('DIG IN',0,.475,.035,.1,'paint','#7a2c1c',.012)
    with T(.2,.12,.48,30,-70):cyl(0,-.24,0,.018,.2,'gloss','#d8302c',n=8);cyl(0,-.05,0,.008,.08,'steel',ST,n=5);ext(0,.12,0,[(-.07,-.08),(.07,-.08),(0,.12)],.012,'steel',ST,.003,back=True)
    with T(-.15,.12,.42,-60,-75):cyl(0,-.15,0,.016,.18,'pine','#d8a868',n=7);box(0,.03,0,.07,.04,.03,'steel',ST,.006);box(0,.07,0,.065,.08,.025,'straw','#f0dca0',.008)
    for x,z,r in((-.9,.42,.09),(.9,.44,.08),(.55,.5,.05),(-.35,.52,.05)):blob(x,.05,z,r,'rock','#a8683c',amp=.25,n=9,seed=int(x*9))
@fit(z=-.04)
def L_chocolate():
    # where the chocolate comes from
    CH='#6a3820';CD='#4a2414';ML='#8a4c2a'
    # cliff made of blocks
    for j,(n,w0) in enumerate(((7,1),(7,1),(6,1),(5,1),(4,1))):
        for i in range(n):
            x=(i-(n-1)/2)*.36;y=j*.34
            if abs(x)<.4 and j>0 and j<4:continue
            z=-.32+rnd(-.02,.02);box(x,y,z,.35,.33,.34,'glaze',pick(CH,CD,ML),.03);box(x,y+.05,z+.175,.24,.23,.02,'glaze',pick(CH,ML),.012)
    box(0,.3,-.4,.86,1.1,.2,'glaze',CD,.03)
    # the fall
    def fl(u,v):
        w=.35+.05*v;x=(u-.5)*2*w;r=.015*sin(u*26+v*2)+.01*sin(u*61)
        if v<.2:q=v/.2;return(x,1.52-.03*q,-.44+.36*q+r*.3)
        q=(v-.2)/.8;return(x,1.49-1.32*q,-.08+.1*math.sqrt(q)+.05*q+r)
    grid(fl,48,18,'glaze','#7a4022',flip=True)
    for i in range(9):x=-.33+i*.083;tube([fl((x/.8+.5),v) for v in(.12,.25,.45,.7,.95)],[.03,.022,.03],'glaze',pick('#8a4a28','#6a361c','#9a5a34'),7)
    for i in range(16):sph(rnd(-.42,.42),.2+rnd(0,.05),.1+rnd(0,.12),rnd(.04,.09),'glaze',pick('#9a5a34','#b87850'),sy=.8,n=9)
    # pool
    with T(0,0,.08,sz=.38):lathe(0,0,0,[(1.24,0),(1.3,.05),(1.3,.16),(1.24,.2),(1.18,.17),(1.18,.1)],'bread','#d8a050',50);cyl(0,.08,0,1.2,.06,'glaze','#7a4022',n=48);[tor(0,.14,.1,q,.012,'glaze','#9a5a34',n=40,m=4) for q in(.55,.75,.95)]
    # paddle wheel at the right
    with T(.8,.78,.12):
        for z in(-.13,.13):tor(0,0,z,.48,.028,'oak','#c88a4c',rx=90,n=40,m=7);[box(0,-.46,z,.045,.92,.035,'oak','#a8683c',.008,rz=k*45) if 0 else None for k in range(4)]
        for k in range(8):
            with T(0,0,0,0,0,k*45):
                for z in(-.13,.13):box(0,.03,z,.045,.46,.035,'oak','#a8683c',.008)
                box(0,.4,0,.03,.18,.3,'oak','#e0a864',.01);box(.045,.5,0,.1,.025,.3,'oak','#c88a4c',.008);blob(.03,.45,0,.055,'glaze','#7a4022',sz=2,amp=.1,n=8,seed=k) if k in(1,2,3,7) else 0
        cyl(0,0,-.26,.05,.52,'iron',IR,rx=90,n=14);cyl(0,0,.25,.075,.03,'brass',BR,rx=90,n=16)
    for s in(-1,1):tube([(.8+s*.3,.05,.34),(.8,.8,.34)],.03,'oak',DW,7);tube([(.8+s*.3,.05,-.1),(.8,.8,-.12)],.03,'oak',DW,7)
    # pipes pour in from both sides, one with a tap
    tube([(-1.36,.1,-.2),(-1.36,1.7,-.2),(-1.2,2.05,-.2),(-.75,2.05,-.18),(-.55,1.9,-.14)],.085,'copper',CU,14,sm=4);cyl(-.52,1.77,-.13,.12,.09,'brass',BR,rz=28,n=20);tube([(-.52,1.8,-.12),(-.46,1.6,-.1),(-.4,1.5,-.12)],[.06,.09],'glaze','#8a4a28',9,sm=2);[tor(-1.36,y,-.2,.095,.02,'brass',BR,n=18,m=6) for y in(.35,1.0,1.6)]
    tube([(1.3,1.9,-.25),(.9,1.98,-.22),(.55,1.86,-.18)],.075,'copper',CU,13,sm=4);cyl(.53,1.74,-.17,.11,.09,'brass',BR,rz=-28,n=20);tube([(.53,1.78,-.16),(.44,1.6,-.12),(.38,1.5,-.12)],[.05,.08],'glaze','#f4e0c0',9,sm=2);tube([(1.3,.0,-.25),(1.3,1.9,-.25)],.075,'copper',CU,13);[tor(1.3,y,-.25,.085,.02,'brass',BR,n=18,m=6) for y in(.4,1.1,1.75)]
    with T(-1.36,.8,-.06):cyl(0,0,-.05,.03,.1,'brass',BR,rx=90,n=9);tor(0,0,.06,.11,.02,'gloss',RD,rx=90,n=22,m=7);[tube([(-.11*cos(a),-.11*sin(a),.06),(.11*cos(a),.11*sin(a),.06)],.012,'gloss',RD,5) for a in(0,1.05,2.1)]
    cyl(-1.36,1.28,-.12,.1,.05,'brass',BR,rx=90,n=22);cyl(-1.36,1.28,-.07,.082,.006,'paper','#f8f0dc',rx=90,n=20);box(-1.36,1.28,-.06,.012,.07,.005,'paint',RD,.001,rz=-40)
    ext(0,1.9,-.2,rrect(.8,.26,.06),.06,'food','#fff0d8',.015);txt('MOO-FREE?',0,1.845,-.165,.11,'glaze',CH,.02) if 0 else txt('NO DIVING',0,1.86,-.165,.09,'glaze',CH,.02);[cyl(s*.3,1.62,-.24,.02,.2,'oak',WD,n=6) for s in(-1,1)]
    # things people dropped in
    def berry(x,y,z,r,rz=0):
        with T(x,y,z,0,0,rz):lathe(0,0,0,[(0,0),(r*.5,r*.2),(r*.95,r*1.0),(r*.8,r*1.5),(0,r*1.6)],'glaze','#e02a30',14,hard=181);[leaf(0,r*1.55,0,r*.9,r*.5,k*72,-18,'#4a9a3a',n=2) for k in range(5)];[dot(sin(a)*r*.9,r*(.8+.35*(k%2)),cos(a)*r*.9,.008,'food','#f8e070',ry=math.degrees(a),rx=80,n=4) for k,a in enumerate((-1,-.5,0,.5,1))]
    berry(-.62,.1,.34,.1,24);berry(-.35,.12,.42,.08,-20);berry(-.95,.1,.3,.09,-12);[cyl(x,.1,z,.06,.09,'cream',c,n=14,b=.018,rz=t) for x,z,c,t in((-.75,.18,'#ffffff',10),(.2,.44,'#f8c0d0',-14),(-.1,.46,'#ffffff',8),(.42,.4,'#ffffff',20))]
    duck(-.98,.12,.05,.0001) if 0 else None
    with T(-1.05,0,.44,20):lathe(0,0,0,[(0,0),(.1,0),(.13,.16),(.14,.16),(.115,.03)],'steel',ST,18);cyl(0,.12,0,.12,.02,'glaze','#7a4022',n=16);tube([(.02,.1,.02),(.12,.36,.06),(.18,.38,.08)],.013,'steel',ST,6,sm=3)
    with T(1.25,0,.42):cyl(0,0,0,.11,.2,'gloss','#f8f0e0',n=18);cyl(0,.2,0,.1,.03,'glaze','#7a4022',n=16);[cyl(.04*sin(k*2),.22,.04*cos(k*2),.03,.04,'cream','#ffffff',n=8) for k in range(3)];tor(.12,.1,0,.05,.015,'gloss','#f8f0e0',rx=90,n=14,m=5)
@fit(z=-.05)
def L_airplane():
    # the front end of a mail plane, and tea is served
    RB='#d8402c';C='#f8ecd0'
    Y=1.18
    with T(0,Y,-.1):
        # nose
        lathe(0,0,-.5,[(.74,0),(.76,.2),(.72,.42),(.66,.56)],'gloss',C,48,rx=90,hard=181);lathe(0,0,.02,[(.68,0),(.72,.05),(.72,.3),(.66,.38),(.56,.4)],'gloss',RB,48,rx=90,hard=181);lathe(0,0,.42,[(.56,0),(.52,-.06),(.5,-.2)],'gloss','#a82c1c',44,rx=90,hard=181);cyl(0,0,.18,.52,.02,'iron','#33353e',rx=90,n=40)
        tor(0,0,.04,.70,.02,'chrome','#f0f2f4',rx=90,n=48,m=7)
        for k in range(9):
            with T(0,0,.26,0,0,k*40):
                cyl(0,.2,0,.07,.27,'steel','#8a8e98',n=12);[cyl(0,.24+.035*q,0,.095,.014,'steel',ST,n=14) for q in range(6)];cyl(0,.46,0,.05,.03,'brass',BR,n=10);tube([(.05,.2,.04),(.05,.44,.05)],.012,'copper',CU,5)
        cyl(0,0,.2,.19,.16,'iron','#4a4e5a',rx=90,n=26);lathe(0,0,.34,[(.13,0),(.14,.06),(.1,.17),(.04,.23),(0,.24)],'gloss',RB,28,rx=90,hard=181)
        for k in range(3):
            with T(0,0,.44,0,0,k*120+22):ext(0,0,0,[(-.05,.05),(.05,.05),(.095,.4),(.085,.78),(.04,.92),(-.03,.92),(-.075,.76),(-.07,.4)],.045,'walnut','#a8683c',.014,ry=10,back=True);ext(0,0,.003,[(.087,.74),(.04,.924),(-.03,.924),(-.077,.74)],.05,'gloss','#f8d040',.014,ry=10)
        # cockpit
        lathe(0,.5,-.2,[(.5,0),(.49,.13)],'gloss',C,36);lathe(0,.63,-.2,[(.47,0),(.36,.2)],'emit','#9adcff',36);lathe(0,.83,-.2,[(.39,-.02),(.38,.03),(.24,.11),(0,.14)],'gloss',RB,36,hard=60);tor(0,.63,-.2,.485,.024,'chrome','#f0f2f4',n=40,m=7)
        for k in range(12):a=tau*(k+.5)/12;tube([(sin(a)*.475,.63,-.2+cos(a)*.475),(sin(a)*.375,.83,-.2+cos(a)*.375)],.018,'gloss',C,6)
        [eyes(0,0,0,0,0) for q in range(0)]
        # wings and struts
        for s in(-1,1):
            ext(s*1.0,-.14,-.2,[(-.4,-.05),(.36,-.035),(.41,.0),(.36,.045),(-.4,.07)] if s>0 else [(.4,-.05),(-.36,-.035),(-.41,.0),(-.36,.045),(.4,.07)],.55,'gloss',RB,.03,rz=s*4);box(s*1.05,-.105+.02,-.02,.46,.03,.14,'gloss',C,.008,rz=s*4);sph(s*1.38,-.08,.02,.04,'emit',['#ff5a4a','#5aff7a'][s>0],n=9)
            tube([(s*.42,-.55,-.1),(s*.6,-.95,.02)],[.055,.045],'gloss',C,9);wheel(s*.64,-Y+.2,.04,.2,.13);ext(s*.64,-Y+.3,.02,[(.24*cos(pi*q/10),.17*sin(pi*q/10)) for q in range(11)],.2,'gloss',RB,.03)
            cyl(s*.3,-.5,-.1,.035,.36,'steel',ST,rx=70,n=9)
        txt('BUTTER',-.0,-.0,.0,.001,'gloss',RB) if 0 else None
    for s in(-1,1):ext(s*.55,Y+.56,.0,reg(5,.09,90,.04),.02,'gold',GO,.004,rx=-30,ry=s*36) if 0 else None
    # scarf on the tail of the wind, flag
    tube([(0,2.1,-.3),(0,2.3,-.3)],.012,'chrome','#f0f2f4',6);sph(0,2.32,-.3,.03,'gloss',RD,n=8)
    # drinks trolley
    with T(1.12,0,.28,-14):
        box(0,.12,0,.42,.6,.32,'steel','#c8ccd4',.02);[box(0,.17+k*.18,.165,.36,.15,.012,'steel','#e4e8ec',.01) for k in range(3)];[box(0,.28+k*.18,.178,.12,.02,.02,'chrome','#f0f2f4',.006) for k in range(3)];box(0,.72,0,.48,.03,.38,'steel','#e4e8ec',.012);[box(0,.75,s*.17,.46,.05,.015,'steel',ST,.005) for s in(-1,1)];[(cyl(a,.03,b,.045,.03,'rubber','#26262c',rz=-90,n=12)) for a in(-.17,.15) for b in(-.12,.12)];tube([(.22,.7,-.1),(.32,.86,-.1),(.32,.86,.1),(.22,.7,.1)],.016,'gloss',RD,7)
        for i,c in enumerate(('#e8a030','#e84a5a','#58b860')):cyl(-.14+i*.09,.75,-.07,.035,.18,'glassd',c,n=12);cyl(-.14+i*.09,.93,-.07,.015,.06,'glassd',c,n=8);cyl(-.14+i*.09,.99,-.07,.018,.02,'brass',BR,n=8)
        teapot(.12,.75,-.02,.075,'#f8f4ea','#3a7ab0');[cup(-.12+.13*k,.75,.1,.036,'#f8f4ea') for k in range(2)];loaf(.14,.75,.12,.045,'#d09048',1.2,20,1)
    # mail sacks and a wheel chock of cheese
    with T(-1.15,0,.3,16):
        blob(0,.2,0,.24,'fabric','#d8c090',sy=.95,amp=.08,n=18,flat=-.82);tor(0,.42,0,.07,.016,'fabric','#a8683c',n=14,m=5);lathe(0,.42,0,[(.06,0),(.13,.1),(.1,.09)],'fabric','#d8c090',12,wob=.1);ext(0,.2,.235,rrect(.26,.15,.02),.03,'paper','#f8f0dc',.006);txt('PIES',0,.165,.255,.07,'paint',RB,.008);[box(-.22+.1*k,.0+.0,.22+.03*k,.2,.02,.14,'paper',pick('#f8f0dc','#f0d8b0'),.004,ry=k*30) for k in range(2)]
    ext(-.38,.0,.3,[(-.13,0),(.13,0),(.13,.12)],.14,'food','#f8c848',.01);ext(.38,.0,.3,[(-.13,0),(.13,0),(-.13,.12)],.14,'food','#f8c848',.01)
@fit(z=-.04)
def L_icepalace():
    # a sleigh for one very cold king of puddings
    I='#bfe6fa';I2='#e4f6ff';SL='#dfe8f2'
    for i in range(10):blob(-1.25+i*.28,.02,-.02+.14*sin(i*2),rnd(.2,.32),'snow','#f4faff',sy=.32,amp=.15,n=14,seed=i)
    # spires behind
    for x,h,r,rz in((0,2.35,.17,0),(-.3,1.95,.14,6),(.3,2.0,.14,-6),(-.6,1.5,.13,12),(.6,1.6,.13,-12),(-.86,1.1,.11,18),(.88,1.2,.11,-18)):
        with T(x,.1,-.42,20,0,rz):lathe(0,0,0,[(r,0),(r*1.05,h*.78-.1),(0,h-.1)],'gloss' if 0 else 'ice',pick('#9ad4f8','#c0e4fc','#b0c8fa'),6,hard=5);lathe(0,0,0,[(r*.45,0),(r*.42,h*.7),(0,h*.85)],'emit','#4a9ae0',6,hard=5) if abs(x)<.5 else 0
    # runners
    for z in(-.2,.36):
        tube([(-1.1,.34,z),(-1.22,.2,z),(-1.0,.09,z),(.9,.09,z),(1.2,.2,z),(1.22,.42,z),(1.06,.5,z),(.98,.38,z)],.03,'chrome',SL,9,sm=5);[tube([(x,.09,z),(x*.92,.36,z*.8)],.022,'chrome',SL,7) for x in(-.7,-.1,.5)]
    # body: a swan boat of ice, open on top
    def hull(o):
        def f(u,v):
            a=(u-.5)*pi*1.0;y=.34+v*(.34+.34*abs(2*u-1)**2.4+(.16 if u>.75 else 0)*(u-.75)*4);r=.55+.45*sin(v*pi/2);return((sin(a)*(1.0*r-o)),y,.08+cos(a)*(.44*r-o))
        return f
    def ov(o,d):
        def f(u,v):a=u*tau;r=(.62+.38*sin(v*pi/2));s=sin(a);up=.30+.16*max(0,s)**2+.26*max(0,-s)**2;return(s*(.96*r-o),.32+d+up*v*1.0,.08+cos(a)*(.4*r-o))
        return f
    grid(ov(0,0),48,9,'gloss',I);grid(ov(.05,.03),48,9,'gloss','#8ac8ee',flip=True);tube([ov(.02,.02)(i/48,1) for i in range(48)],.03,'chrome',SL,8,closed=True);cyl(0,.4,.08,.7,.02,'velvet','#2a4a9a',n=30) if 0 else None
    # seat
    with T(.12,.44,.02,sz=.62):cyl(0,0,0,.72,.12,'velvet','#2f55b0',n=40,b=.05)
    ext(.12,.5,-.3,[(-.42,0),(.42,0),(.46,.5),(.3,.72),(.12,.7),(0,.86),(-.12,.7),(-.3,.72),(-.46,.5)],.1,'velvet','#2f55b0',.04);ext(.12,.48,-.34,[(-.48,0),(.48,0),(.53,.52),(.34,.8),(.13,.77),(0,.97),(-.13,.77),(-.34,.8),(-.53,.52)],.08,'ice',I2,.02);[dot(.12+x,.5+y,-.25,.024,'chrome','#f4f8ff',rx=90) for x in(-.25,0,.25) for y in(.2,.42)];ext(.12,1.22,-.24,reg(6,.08,90,.035),.03,'emit','#c8f0ff',.004)
    for s in(-1,1):box(.12+s*.44,.55,-.05,.12,.2,.42,'velvet','#24458f',.05);sph(.12+s*.44,.77,.12,.06,'ice',I2,n=12)
    with T(.02,.68,.0,14,-20,8):box(0,-.1,0,.3,.28,.11,'fabric','#f4f8ff',.05);ext(0,.04,.06,reg(6,.07,90,.03),.01,'fabric','#5a9ae0',.002)
    # swan's neck and head at the left, wings along the side
    tube([(-.72,.5,.1),(-.98,.72,.1),(-1.0,1.05,.1),(-.8,1.32,.1),(-.82,1.62,.1),(-1.04,1.74,.12),(-1.2,1.64,.14)],[.2,.15,.11,.09,.085,.1,.08],'gloss',I2,16,sm=5);sph(-1.1,1.7,.13,.12,'gloss',I2,sx=1.2,n=18);cyl(-1.2,1.67,.14,.055,.2,'glaze','#f0a040',r2=.012,rz=106,n=10);eyes(-1.14,1.75,.225,.0,.022);sph(-1.2,1.71,.14,.045,'gloss','#2a3a5a',n=9)
    lathe(-1.05,1.8,.12,[(.075,0),(.09,.05),(.07,.04)],'gold',GO,12);[cyl(-1.05+sin(tau*k/6)*.08,1.84,.12+cos(tau*k/6)*.08,.02,.08,'gold',GO,r2=.003,n=6) for k in range(6)]
    for j in range(3):
        for k in range(7):
            with T(-.52+.13*k+.05*j,.5+.09*j+.012*k,.47-.03*j,0,-8+j*4,-70+k*7+j*4):sph(0,.16,0,.17-.012*j,'gloss',[I2,I,'#f4fbff'][(j+k)%3],sx=.36,sy=1.25,sz=.22,n=11)
    # reins of candy, ice-cream passenger, crystals
    tube([(-1.0,1.5,.2),(-.7,1.1,.4),(-.3,.95,.3)],.014,'velvet','#c8302c',6,sm=4)
    with T(.42,.56,.16):lathe(0,0,0,[(0,0),(.09,0),(.03,.05),(.04,.09),(.15,.2),(.16,.26),(.14,.26)],'glass','#ffffff',20);[sph(q[0],q[1],q[2],.085,'cream',c,n=14) for q,c in(((-.06,.26,.03),'#f8b0c8'),((.07,.26,.03),'#fff4d8'),((0,.36,0),'#b0e8d0'))];sph(0,.46,0,.03,'glaze','#e02a30',n=8);cyl(.07,.3,-.04,.018,.2,'bread','#d89a50',rz=-20,n=8)
    for x,z,h in((-1.36,.3,.34),(-1.24,.42,.2),(1.3,.36,.4),(1.16,.44,.22),(1.4,.2,.26)):lathe(x,.0,z,[(h*.2,0),(h*.21,h*.7),(0,h)],'ice',pick('#9ad4f8','#c0c8fc'),6,hard=5,rz=rnd(-14,14))
    for k in range(5):x=-.55+k*.28;ext(x,.24,.45,reg(6,.055,90,.022),.012,'emit','#e0f8ff',.003) if 0 else None
    for s in(1,):cyl(1.06,.46,.34,.012,.5,'chrome',SL,n=6);cyl(1.06,.92,.34,.07,.02,'chrome',SL,n=12);cyl(1.06,.94,.34,.055,.14,'emit','#a0e4ff',n=12);lathe(1.06,1.08,.34,[(.08,0),(0,.09)],'chrome',SL,12)
def chase(pts,r=.028,cols=('#ffe08a','#ff8a6a')):
    for i,p in enumerate(pts):dot(*p,r,'emit',cols[i%len(cols)],rx=90,n=8,sy=1.3)
def coin(x,y,z,r=.05,ry=0,rx=0,rz=0,col=GO):
    with T(x,y,z,ry,rx,rz):lathe(0,0,0,[(r*.96,0),(r,.007),(r*.92,.014),(r*.7,.011),(0,.013)],'gold',col,10,hard=181)
def cherry(x,y,z,r):
    for s in(-1,1):sph(x+s*r*.62,y-r*.4,z,r*.55,'glaze','#e02030',sz=.7,n=12);tube([(x+s*r*.62,y+r*.05,z),(x+s*r*.3,y+r*.55,z),(x+r*.1,y+r*.95,z)],r*.07,'leaf','#4a8a2a',5)
    ext(x+r*.4,y+r*.85,z,[(-r*.35,0),(0,r*.18),(r*.35,0),(0,-r*.18)],.015,'leaf','#5aa83a',.003)
def L_casino():
    # one enormous fruit machine, three cherries deep
    RV='#b81c30';PU='#4a1f6a'
    box(0,0,-.1,1.75,.16,.86,'walnut',DW,.03);box(0,.16,-.12,1.6,.62,.76,'gloss',RV,.06);box(0,.74,-.02,1.72,.07,1.0,'gold',GO,.025)
    box(0,.8,-.2,1.6,.92,.56,'gloss',RV,.05);[box(s*.8,.16,-.12,.09,1.58,.8,'gold',GO,.03) for s in(-1,1)]
    # reels
    box(0,.88,.06,1.34,.72,.08,'gold',GO,.03);box(0,.93,.095,1.24,.62,.03,'paint','#1c1220',.01)
    for i in range(3):
        x=(i-1)*.405;grid(lambda u,v:(x-.185+.37*u,1.24+.3*sin((v-.5)*2.6)/sin(1.3),-.02+.15*cos((v-.5)*2.6)),3,14,'paper','#fffaf0',flip=False)
        cherry(x,1.23,.155,.13)
        for y,k in((1.47,1),(1.0,-1)):
            t=(i+(k>0)*1)%3
            if t==0:sph(x,y,.085,.075,'glaze','#f8d030',sx=1.3,sy=.7,sz=.5,n=12)
            elif t==1:sph(x,y,.085,.07,'glaze','#f08a20',sy=.8,sz=.5,n=12)
            else:ext(x,y,.1,reg(5,.08,90,.035),.03,'gold',GO,.006)
    for i in range(2):box((i-.5)*.405,.93,.11,.03,.62,.05,'gold',GO,.008)
    box(0,1.225,.185,1.26,.012,.01,'emit','#ff4a3a',.002);[ext(s*.655,1.23,.15,[(0,-.05),(0,.05),(-s*.08,0)],.03,'emit','#ff5a4a',.004) for s in(-1,1)]
    # crown
    ext(0,1.7,-.18,[(-.86,0),(.86,0),(.86,.2),(.74,.3),(.6,.36),(.42,.56),(0,.68),(-.42,.56),(-.6,.36),(-.74,.3),(-.86,.2)],.34,'gloss',PU,.04);ext(0,1.7,.0,[(-.8,.04),(.8,.04),(.8,.18),(.7,.26),(.56,.32),(.39,.51),(0,.62),(-.39,.51),(-.56,.32),(-.7,.26),(-.8,.18)],.03,'gold',GO,.01)
    ext(0,1.73,.02,[(-.74,.03),(.74,.03),(.74,.14),(.66,.22),(.52,.28),(.36,.45),(0,.55),(-.36,.45),(-.52,.28),(-.66,.22),(-.74,.14)],.02,'gloss',PU,.004)
    txt('JACKPOT',0,1.79,.035,.17,'emit','#ffe48a',.03);txt('JAM',0,2.02,.035,.13,'gloss','#ff9ab8',.02)
    o=[(-.8,.04),(.8,.04),(.8,.18),(.7,.26),(.56,.32),(.39,.51),(0,.62),(-.39,.51),(-.56,.32),(-.7,.26),(-.8,.18)];pp=[]
    for a,b in zip(o[1:],o[2:]):m=max(1,round(math.dist(a,b)/.085));pp+=[(a[0]+(b[0]-a[0])*k/m,1.7+a[1]+(b[1]-a[1])*k/m,.02) for k in range(m)]
    chase(pp,.026);chase([(s*.8,.24+k*.105,.285) for s in(-1,1) for k in range(14)],.026);sph(0,2.41,-.18,.07,'emit','#ff5a4a',n=12);cyl(0,2.33,-.18,.09,.04,'gold',GO,n=16)
    # button shelf
    for i,(c,t) in enumerate((('#38b858','GO'),('#f0b020','HOLD'),('#3a8ae0','NUDGE'),('#e8402c','EAT'))):
        with T(-.54+i*.36,.82,.3,0,-62):box(0,-.055,-.01,.29,.13,.05,'emit',c,.02);txt(t,0,-.022,.018,.055,'paint','#2a1424',.01,'crumb-bold')
    cyl(.72,.81,.2,.06,.02,'brass',BR,n=16);box(.72,.83,.2,.07,.004,.012,'paint','#1c1220',.001)
    # belly art and tray
    ext(0,.5,.265,rrect(1.3,.4,.06),.03,'gold',GO,.01);ext(0,.5,.28,rrect(1.22,.33,.05),.02,'gloss','#2a1a4a',.004);txt('CRUMBS ONLY',0,.46,.292,.075,'gold','#ffe08a',.012)
    box(0,.17,.42,1.0,.05,.3,'gold',GO,.02);[box(s*.5,.17,.42,.05,.16,.3,'gold',GO,.02) for s in(-1,1)];box(0,.17,.56,1.05,.15,.05,'gold',GO,.02)
    for i in range(38):coin(rnd(-.42,.42),.22+.13*lm.R.random()*(1),.42+rnd(-.09,.09),.045,rnd(0,90),rnd(-28,28),rnd(-28,28))
    for i in range(20):s=pick(-1,1);coin(s*rnd(.55,1.25),.006+.012*(i%3),rnd(.3,.54),.045,0,rnd(0,8) )
    tube([(0,.72,.29),(0,.55,.42),(0,.3,.44)],.001,'gold',GO,4) if 0 else None
    # the arm
    cyl(.84,.95,-.12,.13,.1,'gold',GO,rz=-90,n=26);tube([(.92,.95,-.12),(1.04,.95,-.12),(1.12,1.2,-.05),(1.16,1.62,.0)],.035,'chrome','#f0f2f4',10,sm=4);sph(1.17,1.7,.0,.115,'gloss','#e8302c',n=18)
    # stools and a stack of coins, a velvet post
    with T(-1.22,0,.12):cyl(0,0,0,.18,.03,'gold',GO,n=22);cyl(0,.03,0,.03,.5,'gold',GO,n=10);cyl(0,.5,0,.2,.05,'gold',GO,n=24);lathe(0,.55,0,[(.19,0),(.21,.04),(.18,.09),(0,.1)],'velvet',PU,24);[coin(.02*sin(k*2),.65+.015*k,.02*cos(k*3),.055) for k in range(6)];catnap(-.02,.0,.32,.0001) if 0 else None
    with T(1.24,0,.2):lathe(0,0,0,[(0,0),(.14,0),(.18,.22),(.2,.25),(.17,.25),(0,.2)],'gloss','#f8f0e0',20);[blob(rnd(-.1,.1),.25+rnd(0,.12),rnd(-.1,.1),.055,'food',pick('#fff4d0','#f8e0a0'),amp=.4,f=5,n=8,seed=k) for k in range(16)];[box(sin(rad(a))*.17,.03,cos(rad(a))*.17,.035,.19,.01,'gloss','#e8302c',.003,ry=a,rx=11) for a in range(-80,81,32)]
@fit(z=-.05)
def L_backstage():
    # the moon is on a rope and somebody left the swing out
    WDk='#8a5a36'
    box(0,2.2,-.3,2.9,.09,.12,'iron',IR,.02);[box(s*1.38,0,-.38,.09,2.25,.09,'iron',IR,.015) for s in(-1,1)];[box(s*1.38,0,-.3,.12,.06,.6,'iron',IR,.015) for s in(-1,1)]
    # flats
    ext(-.8,.02,-.42,[(-.52,0),(.6,0),(.6,1.5),(.35,1.72),(.05,1.6),(-.2,1.78),(-.52,1.62)],.05,'paint','#3a4a9a',.01);[ext(-.8+x,y,-.38,reg(5,r_,90,r_*.42),.02,'gold',GO,.004) for x,y,r_ in((-.35,1.38,.08),(-.05,1.2,.05),(.3,1.5,.06),(.42,1.12,.05))]
    ext(.86,.02,-.44,[(-.5,0),(.5,0),(.5,1.1),(.38,1.1),(.38,1.35),(.22,1.55),(.06,1.35),(.06,1.0),(-.1,1.0),(-.1,1.65),(-.25,1.88),(-.4,1.65),(-.4,1.15),(-.5,1.15)],.05,'paint','#f0a8b8',.01);[ext(.86+x,y,-.4,arch(.1,.17,6),.02,'paint','#7a3a5a',.004) for x,y in((-.25,1.42),(.22,1.12),(-.25,.95),(.3,.7),(0,.7))];[tube([(.86+x-.13,y,-.41),(.86+x+.13,y,-.41)],.035,'cream','#fff6ee',7) for x,y in((-.25,1.66),(.22,1.36))]
    def cloud(x,y,z,s,c='#f4f6ff'):
        ext(x,y,z,[(px*s,py*s) for px,py in[(-.5,0),(.5,0),(.56,.1),(.5,.2),(.38,.22),(.33,.35),(.18,.4),(.05,.33),(-.05,.45),(-.22,.46),(-.33,.35),(-.34,.22),(-.48,.2),(-.56,.1)]],.05,'paint',c,.01);tube([(x+px*s,y+py*s,z+.028) for px,py in((-.4,.09),(-.2,.13),(0,.08),(.2,.13),(.4,.09))],.012,'paint','#a8b4e0',5,sm=3)
    # the moon, a wooden crescent with a sleepy eye
    MX,MY,MZ=-.05,1.42,-.12
    o=[(.62*cos(rad(a)),.62*sin(rad(a))) for a in range(-128,129,8)];cr=[(-.0+(.62*cos(rad(a))),.62*sin(rad(a))) for a in range(52,309,8)];inn=[(.27+.5*cos(rad(a)),.5*sin(rad(a))) for a in range(282,77,-8)]
    with T(MX,MY,MZ,0,0,14):
        ext(0,0,0,cr+inn,.16,'gloss','#f8d868',.04);[cyl(x,y,.07,r_,.02,'gloss','#e8bc40',rx=90,n=16) for x,y,r_ in((-.42,-.24,.05),(-.32,.36,.045),(-.52,.12,.03),(-.2,-.46,.035))]
        shut(-.36,.1,.1,.065,w=.2);sph(-.28,-.08,.08,.05,'gloss','#f0a878',sz=.4,n=10);tube([(-.4,-.13,.09),(-.34,-.18,.1),(-.27,-.17,.09)],.012,'rubber','#7a4a20',6,sm=2)
        cyl(-.02,.63,0,.02,.1,'fabric','#f4ecd8',n=6) if 0 else None
        lathe(.12,.56,0,[(.13,0),(.1,.1),(.0,.34)],'fabric','#5a6ad0',14,rz=-52,hard=181);sph(.4,.78,0,.045,'fabric','#ffffff',n=9)
    tube([(-.2,2.2,-.24),(-.22,2.02,-.14)],.014,'fabric','#e8d8b0',6);tube([(.35,2.2,-.24),(.3,1.94,-.14)],.014,'fabric','#e8d8b0',6)
    # the swing, hung under the moon
    for s in(-1,1):
        tube([(.0+s*.3,2.2,.02),(.0+s*.28,.72,.18)],.013,'fabric','#f0e4c4',6);[flower(s*.295,1.0+.22*k,.165-.022*k,.045,pick('#f07ab0','#fff0f4','#f8c848'),ry=s*20,rx=-20) for k in range(5)]
    box(0,.68,.18,.72,.045,.24,'oak','#c8844a',.012);cathead(0,.96,.2,.15,'#a8a0c0','#f8f4ff',8);blob(0,.79,.16,.14,'fabric','#a8a0c0',sy=.85,amp=.03,n=14);[tube([(s*.06,.74,.24),(s*.07,.73,.36),(s*.07,.6,.38)],.04,'fabric','#a8a0c0',8,sm=3) for s in(-1,1)];[tube([(s*.1,.84,.2),(s*.22,.92,.2),(s*.28,1.0,.16)],.03,'fabric','#a8a0c0',7,sm=3) for s in(-1,1)];tor(0,.85,.19,.09,.025,'fabric','#f07ab0',n=14,m=6)
    cloud(-.78,.0,.12,1.0);cloud(.82,.0,.08,.9,'#ffe8f0');box(-.78,0,.02,.3,.02,.3,'pine',WDk,.005)
    # hanging star, sandbags, spotlight
    tube([(.92,2.2,-.2),(.92,1.98,-.12)],.008,'fabric','#f4ecd8',5);ext(.92,1.8,-.12,reg(5,.2,90,.085),.05,'gold',GO,.015);tube([(-1.0,2.2,-.2),(-1.0,2.05,-.12)],.008,'fabric','#f4ecd8',5);ext(-1.0,1.93,-.12,reg(5,.14,90,.06),.04,'gold',GO,.012)
    for s,x in((1,1.3),(-1,-1.3)):tube([(x,2.2,-.2),(x,1.1 if s>0 else 1.3,-.18)],.01,'fabric','#c8a868',5);blob(x,1.0 if s>0 else 1.2,-.18,.12,'fabric','#a87c50',sy=1.25,amp=.08,n=14)
    with T(1.22,0,.28,-52):
        [tube([(0,.45,0),(sin(rad(a))*.24,0,cos(rad(a))*.24)],.018,'iron',IR,7) for a in(0,120,240)];cyl(0,.4,0,.022,.42,'iron',IR,n=8)
        with T(0,.95,0,0,-18):lathe(0,0,-.2,[(0,0),(.12,.02),(.15,.12),(.18,.38),(.2,.4),(.16,.39)],'iron','#33353f',24,rx=90);cyl(0,0,.17,.155,.015,'emit','#fff0b0',rx=90,n=24);[box(0,s*.21-.0,.2,.3,.012,.16,'iron','#33353f',.004,rx=-s*18) for s in(-1,1)];[box(s*.21,-.14,.2,.012,.28,.16,'iron','#33353f',.004,ry=s*18) for s in(-1,1)]
    # chair for the director, clapper, paint pots
    with T(-1.18,0,.36,26,s=.92):
        [tube([(s*.17,.0,.13),(s*.17,.38,-.13)],.014,'oak',OK,6) for s in(-1,1)];[tube([(s*.17,.0,-.13),(s*.17,.38,.13)],.014,'oak',OK,6) for s in(-1,1)];box(0,.36,0,.36,.025,.28,'fabric','#c8302c',.008);[box(s*.18,.36,-.12,.025,.42,.025,'oak',OK,.005) for s in(-1,1)];box(0,.62,-.12,.38,.16,.02,'fabric','#c8302c',.006);txt('CHEF',0,.665,-.105,.07,'paint','#f8f0e0',.008)
        box(0,.39,.03,.2,.15,.02,'paint','#26262e',.004,rx=-60);
    for x,z,c in((.42,.46,'#e8483a'),(.58,.42,'#3a8ac8'),(-.42,.48,'#f0c030')):cyl(x,0,z,.07,.13,'steel',ST,n=16);cyl(x,.12,z,.062,.015,'glaze',c,n=14);tube([(x+.02,.12,z),(x+.08,.3,z-.04)],.01,'pine','#d8a868',5)
def L_pinball():
    # a pinball table with the lid off
    BL='#2a2a6a';PK='#ff5aa8'
    # cabinet: a sloping field between two rails
    A=math.degrees(math.atan2(.52,.92))
    ext(0,0,0,[(-.52,0),(.55,0),(.55,.42),(-.52,.98)][::1],2.1,'gloss','#d8304a',.03,ry=-90,back=True) if 0 else None
    P=[(.5,0),(.5,.42),(-.5,.98),(-.5,0)]
    for x,w,c in((-1.02,.12,'#c82844'),(1.24,.12,'#c82844')):ext(x,0,0,[(-z,y+(.1 if y>0 else 0)) for z,y in P],w,'gloss',c,.03,ry=90,back=True)
    box(.11,0,.46,2.3,.4,.1,'gloss','#c82844',.03);box(.11,.38,.46,2.34,.05,.13,'chrome','#f0f2f4',.015)
    with T(0,.70,0,0,29.2):
        box(.11,-.05,0,2.14,.05,1.16,'gloss',BL,.01)
        # painted field
        ext(0,.002,.05,[(.62*cos(tau*k/40),.42*sin(tau*k/40)) for k in range(40)],.006,'gloss','#4a3a9a',.001,rx=-90);ext(0,.004,.05,reg(12,.42,90,.28),.01,'gloss','#f0a030',.001,rx=-90);[ext(-.78+.12*0,.006,-.3+k*.16,[(-.06,-.04),(.06,-.04),(0,.05)],.01,'emit','#5affc8',.001,rx=-90) for k in range(4)]
        [ext(-.3+k*.15,.008,.36,rrect(.1,.05,.02),.01,'emit',['#ffe070','#ff8a5a'][k%2],.001,rx=-90) for k in range(5)]
        # bumpers: cupcakes that push back
        for x,z,r,c,c2,t in((-.4,-.16,.21,'#ff5aa8','#fff4f8','50'),(.18,-.3,.21,'#48c8f0','#f4fcff','100'),(.12,.13,.19,'#f8c030','#fffaf0','25')):
            cyl(x,0,z,r*.8,.09,'plastic','#f8f4ec',n=26);tor(x,.1,z,r*.82,.028,'emit',c,n=28,m=7);cyl(x,.1,z,r*.6,.08,'chrome','#f0f2f4',n=20);lathe(x,.17,z,[(r*.9,0),(r*1.05,.03),(r*.95,.09),(r*.6,.13),(0,.14)],'gloss',c,28,hard=60);cyl(x,.29,z,r*.62,.015,'gloss',c2,n=24);txt(t,x,.302,z+.045,.1,'gloss','#c82844',.014,rx=-90);chase([],.01)
            [sph(x+sin(tau*k/10)*r*.92,.235,z+cos(tau*k/10)*r*.92,.02,'emit','#fff4c0',n=6) for k in range(10)]
        # posts, slingshots and flippers
        for s in(-1,1):
            ext(s*.52+.0,.05,.3,[(0,-.12),(s*.2,.14),(s*.2,-.02)] if s>0 else [(0,-.12),(-.2,-.02),(-.2,.14)],.09,'gloss','#f8f4ec',.015,rx=-90);tube([(s*.52,.05,.42),(s*.72,.05,.16)],.022,'rubber','#ff5a4a',7)
            with T(s*.36,.06,.47,s*14):tube([(0,0,0),(-s*.27,0,.02)],[.058,.03],'gloss','#f8c030',12);sph(0,0,0,.06,'gloss','#f8c030',n=12);cyl(0,.03,0,.03,.03,'gloss','#c82844',n=12)
        for x,z in((-.72,.0),(-.62,-.38),(.5,-.05),(.56,-.4),(-.1,-.44)):cyl(x,0,z,.03,.11,'gloss','#f8f4ec',n=10);tor(x,.07,z,.034,.014,'rubber','#ff5a4a',n=12,m=6)
        tube([(-.92,.06,.3),(-.92,.06,-.35),(-.7,.06,-.52),(.5,.06,-.53),(.72,.06,-.42)],.022,'chrome','#f0f2f4',8,sm=4)
        # wire ramp
        for o in(-.05,.05):tube([(-.86+o,.05,.2),(-.86+o,.24,-.1),(-.6,.32,-.36+o),(-.1,.32,-.42+o),(.35,.2,-.45+o)],.012,'chrome','#f0f2f4',6,sm=5)
        sph(-.14,.09,.34,.085,'chrome','#f4f6f8',n=20);sph(-.84,.17,.03,.0001,'chrome','#ffffff',n=6) if 0 else None
        # the lane and the giant plunger
        box(.76,0,.0,.05,.14,1.1,'chrome','#f0f2f4',.012);sph(.97,.09,-.02,.085,'chrome','#f4f6f8',n=20)
        q=[(.97+.075*sin(t*tau*7/70),.09+.075*cos(t*tau*7/70),.12+.4*t/70) for t in range(71)];tube(q,.015,'steel','#d8dce4',7);cyl(.97,.09,.08,.085,.05,'steel',ST,rx=90,n=20);cyl(.97,.09,.1,.028,.55,'chrome','#f0f2f4',rx=90,n=12)
    cyl(1.0,.40,.46,.085,.05,'chrome','#f0f2f4',rx=90,n=20) if 0 else None
    sph(.97,.36,.62,.12,'gloss','#e8302c',n=20)
    # back glass
    box(.11,.86,-.47,2.3,1.34,.2,'gloss','#c82844',.04);box(.11,.95,-.365,2.14,1.16,.03,'gold',GO,.012);box(.11,.98,-.35,2.06,1.1,.03,'gloss',BL,.008)
    for k in range(14):
        a=rad(k*tau*0+k*13+5);ext(.11,1.12,-.335,[(.12*cos(a-.05),.12*sin(a-.05)),(1.0*cos(a-.045)*(1),min(.92,1.0*sin(a-.045))),(1.0*cos(a+.045),min(.92,1.0*sin(a+.045))),(.12*cos(a+.05),.12*sin(a+.05))],.01,'gloss',['#6a3ab0','#3a4ab0'][k%2],.001)
    txt('TILT',.11,1.5,-.32,.42,'emit','#ff6a5a',.05);txt('TILT',.125,1.49,-.332,.42,'gloss','#ffe48a',.02)
    for i,ch in enumerate('009950'):box(-.36+i*.188,1.2,-.32,.16,.2,.03,'paint','#1a1018',.01);txt(ch,-.36+i*.188,1.235,-.3,.13,'emit','#ffb040',.01,'crumb-bold')
    # a pancake and a fried egg either side
    cyl(-.72,1.3,-.33,.13,.03,'bread','#d8944a',rx=90,n=22);box(-.72,1.27,-.295,.07,.06,.02,'food','#f8e070',.008);blob(.93,1.3,-.32,.13,'cream','#fffaf0',sz=.15,amp=.2,n=16);sph(.93,1.31,-.3,.05,'glaze','#f8a820',sz=.5,n=10)
    chase([(-.93+k*.148,2.13,-.34) for k in range(15)]+[(s*1.0+.11,1.02+.11*k,-.34) for s in(-1,1) for k in range(10)],.026);ext(.11,2.2,-.47,[(-.5,0),(.5,0),(.38,.14),(.12,.12),(0,.24),(-.12,.12),(-.38,.14)],.16,'gold',GO,.02);sph(.11,2.36,-.42,.045,'emit','#ff5a4a',n=9)
    # coin door
    box(.0,.06,.505,.5,.28,.02,'steel','#8a8e98',.012);[(box(k*.12,.18,.52,.09,.09,.015,'emit','#ff8a3a',.006),box(k*.12,.215,.53,.012,.045,.006,'paint','#1a1018',.002)) for k in(-1,1)];txt('1 CRUMB',0,.09,.518,.05,'paint','#f8f4ec',.006,'crumb-bold');[cyl(s*.98+.11,.22,.505,.045,.03,'gloss','#f8c030',rx=90,n=14) for s in(-1,)]
@fit(z=-.05)
def L_carnival():
    # one very proud carousel pony
    C1='#d8344a';C2='#fff2dc';TE='#2a9aa0'
    with T(0,0,0,sz=.62):cyl(0,0,-.05,1.15,.1,'gloss',TE,n=44,b=.02);cyl(0,.1,-.05,1.1,.1,'gloss',C1,n=44,b=.02);cyl(0,.2,-.05,1.06,.03,'oak','#c8844a',n=44)
    for k in range(-6,7):a=rad(k*13.5);sph(sin(a)*1.12,.15,-.03+cos(a)*1.12*.62,.028,'emit',['#ffe08a','#ff9a7a'][k%2],n=8)
    for k in range(-5,6):a=rad(k*15);ext(sin(a)*1.16,.05,-.03+cos(a)*1.16*.62,reg(4,.045,90),.012,'gold',GO,.002,ry=math.degrees(math.atan2(sin(a)*.62,cos(a))))
    # canopy
    n=16
    with T(0,.02,-.24,sx=.88,sz=.47):
        for k in range(n):
            c=[C1,C2][k%2];a0=tau*k/n
            grid(lambda u,v:(sin(a0+u*tau/n)*(1.24-1.2*v**.85),1.88+.44*v**1.25+.0,cos(a0+u*tau/n)*(1.24-1.2*v**.85)),5,7,'fabric',c)
            grid(lambda u,v:(sin(a0+u*tau/n)*(1.24+.03*v),1.9-(.1+.1*sin(pi*u))*v,cos(a0+u*tau/n)*(1.24+.03*v)),7,3,'fabric',[C2,C1][k%2],both=True,flip=True)
            sph(sin(a0)*1.27,1.83,cos(a0)*1.27,.032,'emit','#ffe08a',n=8);sph(sin(a0+tau/n/2)*1.28,1.72,cos(a0+tau/n/2)*1.28,.022,'gold',GO,n=6)
        tor(0,1.9,0,1.24,.028,'gold',GO,n=48,m=7);cyl(0,1.8,0,1.18,.06,'gloss','#a82438',n=40)
    sph(0,2.35,-.24,.075,'gold',GO,n=14);cyl(0,2.4,-.24,.012,.14,'gold',GO,n=6);ext(.1,2.48,-.24,[(-.1,-.06),(.12,0),(-.1,.06)],.015,'fabric',TE,.003,back=True)
    # posts
    for x,z in((-.8,-.42),(.8,-.42),(-.94,.02),(.94,.02)):
        cyl(x,.23,z,.032,1.6,'gold',GO,n=10);q=[(x+.036*sin(t*.9),.25+1.55*t/50,z+.036*cos(t*.9)) for t in range(51)];tube(q,.012,'gloss',C1,5);sph(x,.27,z,.06,'gold',GO,n=10)
    # back mirror with a pie in the middle
    box(0,.23,-.46,1.3,1.5,.06,'gloss',TE,.02);ext(0,1.02,-.42,[(.5*cos(tau*k/28),.62*sin(tau*k/28)) for k in range(28)],.03,'gold',GO,.01);ext(0,1.02,-.4,[(.43*cos(tau*k/28),.55*sin(tau*k/28)) for k in range(28)],.02,'chrome','#cfe4f0',.004);[flower(s*.54,y,-.41,.07,pick('#f8a0c0','#f8d048'),rx=0) for s in(-1,1) for y in(.4,1.65)]
    # the pony
    cyl(-.02,.23,.27,.03,1.72,'gold','#ffd868',n=10);tube([(-.02+.036*sin(t*.8),.25+1.66*t/60,.27+.036*cos(t*.8)) for t in range(61)],.011,'gold',GO,5)
    with T(-.02,.9,.28,0,0,4):
        W='#fdf6ea';M='#f07aa8'
        blob(0,0,0,.3,'fabric',W,sx=1.38,sy=.86,sz=.72,amp=.03,n=24);tube([(.28,.06,0),(.44,.24,0),(.54,.44,0)],[.2,.16,.13],'fabric',W,16,sm=3)
        with T(.6,.5,0,0,0,-28):sph(0,0,0,.155,'fabric',W,sx=1.15,n=18);sph(.17,-.02,0,.105,'fabric','#f8d8c8',sx=1.2,sy=.92,n=14);[sph(.0+.03,.05,s*.125,.03,'gloss','#17131c',n=8) for s in(-1,1)];[dot(.265,.02,s*.05,.012,'rubber','#b8706a',rz=-80,n=5) for s in(-1,1)];tube([(.17,-.09,.09),(.22,-.08,.075)],.008,'rubber','#b8706a',4);[ext(-.05,.11,s*.09,[(-.05,0),(.05,0),(-.01,.15)],.03,'fabric',W,.008,back=True) for s in(-1,1)];tube([(.09,.12,.1),(.1,-.0,.135),(.09,-.1,.1)],.013,'leather',C1,5,sm=2);tube([(.09,.0,.135),(-.1,-.05,.15),(-.3,-.25,.16)],.013,'leather',C1,5,sm=3);[ext(.02,.17,s*.0,[(-.03,0),(.0,.2),(.03,.0)],.03,'gold',GO,.006) for s in(1,)]
        for k in range(9):t=k/8;sph(.52-.34*t-.02,.62-.42*t+.03,.05*(-1)**k,.085-.02*t,'fabric',[M,'#f8a8c8'][k%2],n=10)
        for k in range(5):tube([(-.38,.08,(k-2)*.02),(-.58,.14,(k-2)*.035),(-.68,-.08-.03*k,(k-2)*.05),(-.62,-.3+.04*k,(k-2)*.06)],[.035,.05,.012],'fabric',[M,'#f8a8c8'][k%2],7,sm=4)
        for x,s,p in((.26,1,[(.26,-.1),(.5,-.22),(.44,-.46)]),(.24,-1,[(.24,-.1),(.42,-.32),(.56,-.5)]),(-.28,1,[(-.28,-.1),(-.36,-.34),(-.52,-.5)]),(-.26,-1,[(-.26,-.1),(-.22,-.36),(-.34,-.56)])):tube([(a,b,s*.12) for a,b in p],[.105,.07,.06],'fabric',W,12,sm=3);a,b=p[-1];sph(a,b,s*.12,.078,'gloss',TE,sy=.75,n=10)
        # saddle
        grid(lambda u,v:(-.2+.42*u,.0+.285*cos((v-.5)*3.0)*(1+.06*(2*u-1)**2),.27*sin((v-.5)*3.0)),9,14,'velvet',C1,both=True,flip=True);[tube([(x,.0+.29*cos((q/10-.5)*3.0),.275*sin((q/10-.5)*3.0)) for q in range(11)],.015,'gold',GO,5) for x in(-.2,.22)];ext(.01,.06,.265,reg(5,.08,90,.035),.02,'gold',GO,.004,rx=-14);[flower(.36+.03*k,.02-.09*k,.17,.045,pick('#f8d048','#48b8d8','#f07aa8'),rx=-10) for k in range(3)]
        lathe(-.1,.27,0,[(.12,0),(.13,.03),(.08,.05)],'leather','#8a4a2c',16)
    # popcorn cart bits
    with T(.76,.23,.34):lathe(0,0,0,[(0,0),(.09,0),(.13,.24),(.12,.24),(0,.2)],'gloss',C2,16);[box(sin(rad(a))*.112,.02,cos(rad(a))*.112,.025,.21,.008,'gloss',C1,.002,ry=a,rx=9) for a in range(-80,81,40)];[blob(rnd(-.07,.07),.24+rnd(0,.08),rnd(-.07,.07),.045,'food',pick('#fff4d0','#f8e0a0'),amp=.4,f=5,n=8,seed=k) for k in range(11)]
    with T(-.8,.23,.3):[cyl(.05*sin(k*2.1),0,.05*cos(k*2.1),.008,.42+.05*k,'pine','#fff4e0',n=5) for k in range(3)];[sph(.05*sin(k*2.1)+.03*(k-1),.48+.06*k,.05*cos(k*2.1),.1,'glaze' if k==1 else 'fabric',['#f8a8d0','#d8302c','#a0d8f8'][k],n=12) for k in range(3)];cyl(0,0,0,.09,.12,'gloss',TE,n=14)
@fit(z=-.06)
def L_rainbow():
    # a slide with a lunch at the end of it
    CO=('#e83a3a','#f58a2a','#f8d430','#48b850','#3a8ae0','#8a52c8')
    # centreline: from the top cloud at left, over and down to the pot at right
    def ctr(t):
        # t 0..1
        a=rad(158-158*t*1.0);return(-.12+1.02*cos(a)*(1.0),.42+1.62*max(0,sin(a))**.8 if a>0 else .42,-.28+.34*t)
    n=34
    for i,c in enumerate(CO):
        r1=1.0-i*.085
        def f(u,v):
            a=rad(172-172*u);q=(1.16-.083*(i+v));return(-.08+q*cos(a)*1.02,.32+q*1.72*sin(a),-.12+.26*u*u-.12*(1-u))
        grid(f,n,2,'gloss',c,flip=True)
        def g(u,v):p=f(u,0 if v<.5 else 0);return(p[0],p[1],p[2]-.22+.22*v)
    # top skin: a wide sliding surface in bands across the depth
    for i,c in enumerate(CO):
        def h(u,v):a=rad(172-172*u);q=1.16+.0;return(-.08+q*cos(a)*1.02,.32+q*1.72*sin(a)+.004,-.12+.26*u*u-.12*(1-u)-.42+.42*(i+v)/6)
        grid(h,n,2,'gloss',CO[5-i] if 0 else c,flip=True)
    for z in(0,-.42):
        q=[]
        for k in range(36):u=k/35;a=rad(172-172*u);q.append((-.08+1.18*cos(a)*1.02,.32+1.18*1.72*sin(a)+.015,-.12+.26*u*u-.12*(1-u)+z))
        tube(q,.034,'gloss','#fff8f0',8)
    # back wall of the arch
    def cl(x,y,z,s,seed=0,c='#fdfcff'):
        for k,(a,b,d,r) in enumerate(((0,.1,0,.2),(-.2,.06,.02,.15),(.2,.06,.02,.16),(-.1,.2,-.03,.15),(.11,.21,-.02,.14),(-.33,.02,.03,.1),(.33,.02,.03,.1),(.02,.04,.12,.14))):blob(x+a*s,y+b*s,z+d*s,r*s,'cream',c,amp=.06,n=14,seed=seed+k)
    cl(-1.18,.12,.0,1.15,1);cl(-.95,0,.26,.9,3,'#f4f2ff');cl(-1.3,.0,.2,.7,5)
    cl(.02,2.1,-.34,.62,7,'#ffffff') if 0 else None
    # pot of gold: a stew pot
    with T(1.08,0,.14):
        lathe(0,.05,0,[(0,0),(.2,0),(.33,.12),(.36,.27),(.3,.42),(.34,.47),(.36,.5),(.32,.52),(.28,.46)],'iron','#33303e',32);[cyl(.2*sin(rad(a)),0,.2*cos(rad(a)),.04,.1,'iron','#33303e',n=8) for a in(0,120,240)];[tor(s*.36,.36,0,.07,.018,'iron','#4a4658',rx=90,n=16,m=6) for s in(-1,1)]
        cyl(0,.4,0,.29,.06,'gold',GO,n=26);[coin(rnd(-.2,.2),.46+rnd(0,.1)*(1),rnd(-.2,.2),.065,rnd(0,180),rnd(-40,40),rnd(-40,40)) for k in range(44)];[coin(rnd(-.1,.1),.58+rnd(0,.05),rnd(-.1,.1),.065,rnd(0,180),rnd(-40,40),rnd(-40,40)) for k in range(12)];ext(0,.25,.35,[(-.03,-.09),(.03,-.09),(.03,.02),(.05,.06),(.0,.1),(-.05,.06),(-.03,.02)],.02,'gold',GO,.004,rx=6) if 0 else txt('YUM',0,.25,.36,.11,'gloss','#fff4d0',.025)
        sph(.0,.68,.02,.09,'glaze','#e8302c',n=12) if 0 else None
    for i in range(20):coin(.75+rnd(-.3,.75),.004+.012*(i%3),.42+rnd(-.05,.12),.055,0,rnd(-6,6))
    # riders: a plush bun mid-slide
    a=rad(62);x,y,z=-.08+1.18*cos(a)*1.02,.32+1.18*1.72*sin(a),-.12+.08-.24
    with T(x,y+.02,z+.06,14,0,-50):
        blob(0,.13,0,.14,'fabric','#f8f0f4',sy=1.05,amp=.03,n=16);sph(.02,.33,.02,.12,'fabric','#f8f0f4',n=16);[tube([(s*.05-.01,.42,0),(s*.07-.05,.58,0),(s*.08-.12,.66,.0)],[.035,.045,.02],'fabric','#f8f0f4',8,sm=3) for s in(-1,1)];eyes(.03,.35,.12,.045,.016);sph(.03,.315,.14,.015,'gloss','#e8708a',n=6);[tube([(s*.1,.22,.02),(s*.24,.36,.02)],.035,'fabric','#f8f0f4',7) for s in(-1,1)];[tube([(s*.06+.04,.05,.06),(s*.07+.2,.05,.12)],.04,'fabric','#f8f0f4',8) for s in(-1,1)];tor(0,.22,.01,.09,.022,'fabric','#3a8ae0',n=14,m=6)
    # ladder to the top cloud, sign, sun
    for s in(-1,1):tube([(-1.36+s*.09,.0,.0-.3),(-1.12+s*.09,1.12,-.42)],.016,'pine','#fff4e0',6)
    [tube([(-1.45+.24*k/8,.14*k+.06,-.3-.012*k),(-1.27+.24*k/8,.14*k+.06,-.3-.012*k)],.012,'pine','#fff4e0',5) for k in range(8)]
    with T(-.05,.0,-.28):
        # sun between the arch, a fried egg
        blob(0,.95,0,.36,'cream','#fffaf0',sz=.18,amp=.18,f=2.2,n=26);sph(0,.96,.05,.19,'glaze','#f8a820',sz=.6,n=20);[ext(.33*sin(rad(b)),.95+.33*cos(rad(b)),-.02,[(-.05,0),(.05,0),(0,.16)],.03,'gold',GO,.006,rz=-b) if 0 else None for b in range(0,360,45)];[shut(s_*.07,.98,.165,.028,up=True,w=.22) for s_ in(-1,1)];tube([(-.045,.91,.16),(0,.885,.165),(.045,.91,.16)],.009,'rubber','#8a4a10',5,sm=2);cyl(0,0,0,.03,.62,'pine','#fff4e0',n=8);[flower(.12*sin(k*2),.06,.1*cos(k*2)+.05,.07,pick('#f07ab0','#f8d048','#8ad0f0')) for k in range(5)]
    with T(-.55,0,.42,10):cyl(0,0,0,.018,.42,'pine','#fff4e0',n=6);ext(0,.46,.02,[(-.22,-.08),(.16,-.08),(.25,0),(.16,.08),(-.22,.08)],.03,'gloss','#f07ab0',.008);txt('WHEE',-.02,.425,.037,.075,'gloss','#ffffff',.012)
    cl(.55,.0,-.3,.55,9,'#ffffff')
JB=('#e8302c','#f58a2a','#f8d430','#48b850','#3a8ae0','#8a52c8','#f07ab0','#fff4e8')
def bean(x,y,z,r,c,ry=0,rx=0,rz=0):
    with T(x,y,z,ry,rx,rz):lathe(0,-r*1.35,0,[(0,0),(r*.88,r*.5),(r*1.02,r*1.35),(r*.88,r*2.2),(0,r*2.7)],'glaze',c,6,hard=181)
def rbean(x,y,z,r):bean(x,y,z,r,pick(*JB),rnd(0,180),rnd(0,180),rnd(0,180))
@fit(z=-.05)
def L_jellybean():
    # a tree that grows gumball machines
    RD_='#e0342f'
    blob(0,.0,-.02,1.2,'leaf' if 0 else 'moss','#7ac04a',sy=.12,sz=.42,amp=.12,n=30,flat=0)
    # trunk: a machine
    with T(0,.06,-.04):
        lathe(0,0,0,[(.46,0),(.48,.04),(.4,.1),(.31,.2),(.29,.62),(.34,.72),(.42,.78),(.42,.84),(0,.84)],'gloss',RD_,36);tor(0,.8,0,.425,.022,'chrome','#f0f2f4',n=36,m=7);tor(0,.06,0,.47,.02,'chrome','#f0f2f4',n=36,m=7)
        ext(0,.46,.295,rrect(.32,.34,.05),.05,'chrome','#e8ecf2',.015);cyl(0,.5,.31,.095,.04,'chrome','#f0f2f4',rx=90,n=20);box(0,.415,.35,.035,.17,.04,'chrome','#c8ccd4',.012,rz=30);txt('1c',.0,.33,.32,.06,'gloss',RD_,.01,'crumb-bold')
        ext(0,.17,.36,arch(.2,.15,8),.09,'chrome','#e8ecf2',.015);ext(0,.18,.41,arch(.14,.11,8),.01,'paint','#2a1a1c',.002);[rbean(rnd(-.09,.09),.1+rnd(0,.05),.5+rnd(-.05,.04),.04) for k in range(7)]
        for a in(-70,70):tube([(sin(rad(a))*.4,.03,cos(rad(a))*.3),(sin(rad(a))*.75,.0,cos(rad(a))*.45)],[.09,.03],'gloss',RD_,9)
    # globes on branches
    def globe(x,y,z,r,n,cap=RD_):
        [None for k in range(0)]
        for k in range(n):
            t=(k+.5)/n;h=1-1.55*t;q=math.sqrt(max(0,1-h*h));a=k*2.39996
            if cos(a)<-.45 and h<.3:continue
            yy=-h*1.0;yy=max(-.93,min(.42,-1+1.42*(1-t)**.0*(k%n)/n*1.0)) if 0 else -.92+1.3*(1-t)
            q=math.sqrt(max(0,1-yy*yy))*.84
            rbean(x+sin(a)*q*r,y+yy*r*.88,z+cos(a)*q*r,r*.17 if r<.3 else r*.125)
        m=int(n*.45)
        for k in range(m):a=k*2.4;q=math.sqrt((k+.5)/m)*.78;rbean(x+sin(a)*q*r,y+.36*r+rnd(-.03,.05),z+cos(a)*q*r,r*.17 if r<.3 else r*.125)
        sph(x,y,z,r*.74,'food','#c86a5a',n=12,sy=.85) if 0 else sph(x,y-.12*r,z,r*.68,'glaze','#d85a6a',n=12,sy=.8)
        sph(x,y,z,r*1.03,'glass','#e8f8ff',n=26);lathe(x,y+r*.88,z,[(r*.5,0),(r*.46,r*.14),(r*.2,r*.26),(r*.12,r*.3),(0,r*.4)],'gloss',cap,20);tor(x,y+r*.88,z,r*.5,r*.05,'chrome','#f0f2f4',n=22,m=6);lathe(x,y-r*1.12,z,[(r*.2,0),(r*.5,r*.14),(r*.56,r*.26)],'gloss',cap,20)
    globe(0,1.42,-.04,.47,80)
    for s,(x,y,z,r) in((-1,(-.98,1.38,.02,.27)),(1,(.98,1.46,.02,.27)),(-1,(-.66,1.98,-.22,.2)),(1,(.68,2.02,-.22,.2))):
        if r>.25:tube([(s*.26,.72,-.04),(s*.6,.78,0),(s*.92,.92,.02),(x,y-r*1.05,z)],[.09,.06,.05],'gloss',RD_,10,sm=5)
        else:tube([(s*.42,1.0,-.3),(s*.6,1.3,-.34),(x,y-r*1.0,z)],[.06,.045,.04],'gloss',RD_,9,sm=4)
        globe(x,y,z,r,28,['#3a8ae0','#48b850'][s>0] if r>.25 else ['#f8b820','#f07ab0'][s>0])
    # leaves of candy and dangling beans
    for s in(-1,1):
        for k in range(12):t=k/11;x=s*(.32+.62*t);y=.75+.18*t;leaf(x,y,rnd(-.05,.1),rnd(.17,.25),.11,s*rnd(10,150),-rnd(-10,60),pick('#58b848','#7ad058','#48a868'),.6)
        for k in range(4):x=s*(.45+.16*k);y=.68+.05*k;l=.12+.07*(k%2);tube([(x,y,.05),(x,y-l,.07)],.006,'leaf','#4a8a34',4);bean(x,y-l-.05,.07,.042,JB[(k*2+(s>0))%8],0,0,12)
    for k in range(10):leaf(.1*sin(k*.63*1),1.93,-.04+.1*cos(k*.63),.24,.13,k*36,-25,pick('#58b848','#7ad058'),.5)
    # spilled beans, scoop, bag
    for i in range(32):s=pick(-1,1);x=s*(.35+abs(rnd(0,.95)));rbean(x,.1+.03*(i%2)-.05*max(0,abs(x)-.7),.3+rnd(-.08,.18),.042)
    with T(-1.08,.02,.3,22):lathe(0,0,0,[(0,0),(.16,0),(.19,.12),(.17,.34),(.2,.38),(.18,.38),(.15,.33)],'paper','#f8f0dc',18,wob=.05);[rbean(rnd(-.1,.1),.34+rnd(0,.07),rnd(-.1,.1),.045) for k in range(12)];ext(0,.2,.185,rrect(.2,.12,.03),.02,'gloss',RD_,.004);txt('SEEDS',0,.175,.197,.05,'gloss','#ffffff',.008,'crumb-bold')
    with T(1.1,.05,.36,-30,14):tube([(0,.06,-.02),(0,.08,.2)],.022,'chrome','#e8ecf2',8);sph(0,.06,-.14,.11,'chrome','#e8ecf2',sy=.6,sz=1.2,n=14);[rbean(rnd(-.05,.05),.13,-.14+rnd(-.07,.07),.035) for k in range(5)]
@fit(z=-.03)
def L_volcanolair():
    # world domination, thin crust
    G1='#3a3a48';G2='#565868';RDk='#c82a24'
    box(0,0,-.1,2.7,.1,.96,'iron','#2a2a34',.02);[bx(-1.32+i*.11,.02,.385,.055,.07,.01,'paint','#e8c030' if i%2 else '#1c1c22') for i in range(25)]
    # screen wall
    box(0,1.02,-.46,2.7,1.26,.12,'iron',G1,.04);box(0,1.09,-.39,2.5,1.12,.03,'chrome','#8a8e9c',.012);box(0,1.12,-.375,2.43,1.05,.02,'emit','#0c2a3a',.004)
    for k in range(1,12):bx(-1.2+.2*k,1.13,-.362,.005,1.03,.004,'emit','#1c5a6a')
    for k in range(1,6):bx(0,1.12+.175*k,-.362,2.4,.005,.004,'emit','#1c5a6a')
    def pizza(x,y,pts,s=1,seed=0):
        from shapely.geometry import Polygon,Point
        p=[(a*s,b*s) for a,b in pts];ext(x,y,-.345,p,.04,'bread','#d8944a',.012);po=Polygon(p);q=po.buffer(-.028*1);q=max(q.geoms,key=lambda g:g.area) if q.geom_type!='Polygon' else q
        ext(x,y,-.328,list(q.simplify(.004).exterior.coords)[:-1],.03,'glaze','#f8c848',.006);bb=q.bounds;m=0;done=[]
        for t in range(400):
            a,b=rnd(bb[0],bb[2]),rnd(bb[1],bb[3])
            if q.buffer(-.028).contains(Point(a,b)) and all((a-c)**2+(b-d)**2>.0052 for c,d in done):
                done.append((a,b));cyl(x+a,y+b,-.315,.032,.012,'food','#c8342a',rx=90,n=10) if len(done)%3 else (ext(x+a,y+b,-.31,reg(3,.026),.008,'leaf','#4a9a3a',.002,rz=len(done)*40))
            if len(done)>13:break
    pizza(-.78,1.72,[(-.34,.2),(-.1,.26),(.14,.24),(.28,.1),(.18,.0),(.1,-.08),(.0,-.16),(-.08,-.12),(-.16,.0),(-.32,.06)]);pizza(-.56,1.37,[(-.1,.13),(.08,.14),(.18,.03),(.08,-.1),(.0,-.24),(-.07,-.1),(-.13,.02)])
    pizza(.06,1.86,[(-.12,.05),(.0,.13),(.14,.1),(.14,-.02),(.02,-.08),(-.1,-.07)]);pizza(.08,1.5,[(-.18,.14),(.02,.18),(.18,.12),(.2,.0),(.1,-.1),(.05,-.26),(-.05,-.2),(-.06,-.03),(-.18,.02)]);pizza(.62,1.8,[(-.3,.12),(-.05,.26),(.3,.22),(.44,.1),(.32,-.05),(.16,-.12),(.08,-.22),(-.02,-.1),(-.14,-.16),(-.24,-.03)]);pizza(.92,1.34,[(-.15,.04),(.0,.12),(.14,.06),(.16,-.06),(.02,-.12),(-.14,-.08)])
    for x,y in((-.78,1.78),(.1,1.5),(.72,1.86)):tor(x,y,-.29,.1,.01,'emit','#ff4a3a',rx=90,n=24,m=5);[box(x+a,y+b-.02 if a==0 else y+b-.005,-.29,.01 if a==0 else .05,.05 if a==0 else .01,.006,'emit','#ff4a3a',.001) for a,b in((0,.1),(0,-.11),(.1,0),(-.1,0))]
    txt('MOZZARELLA PLAN',.34,1.145,-.355,.05,'emit','#5affc8',.006,'crumb-bold');tube([(-.78,1.78,-.285),(-.3,2.05,-.28),(.1,1.5,-.285)],.007,'emit','#ffb040',4,sm=6)
    [sph(-1.26+.42*k,2.24,-.4,.04,'emit',['#ff4a3a','#ffb040'][k%2],n=8) for k in range(7)]
    # oven of doom in the middle of the console
    ext(0,.1,.0,[(-.6,0),(.6,0),(.6,.5),(.44,.86),(-.44,.86),(-.6,.5)],.66,'iron',G2,.05);ext(0,.16,.34,arch(.78,.6),.06,'iron','#23232c',.015);ext(0,.2,.36,arch(.64,.5),.05,'emit','#ff6a1a',.004);[bx(0,.26+.13*k,.395,.6-.1*(k>2),.015,.015,'steel',ST) for k in range(3)];n=9
    for i in range(n):
        a=pi*i/(n-1);x,y=cos(a)*.38,.45+sin(a)*.36 if i not in() else 0;lathe(cos(a)*.35,.42+sin(a)*.3,.37,[(.035,0),(0,.1)],'steel','#e8e4d8',7,rz=math.degrees(a)+90,hard=181)
    with T(0,.29,.4):cyl(0,.0,0,.2,.025,'bread','#d8944a',n=22,rx=18);cyl(0,.022,.007,.17,.012,'glaze','#f8b838',n=20,rx=18);[cyl(.1*sin(k*1.26),.034-.1*cos(k*1.26)*.3,.1*cos(k*1.26),.03,.01,'food','#c8342a',rx=18,n=8) for k in range(5)]
    [tube([(s*.44,.9,-.2),(s*.5,1.02,-.22),(s*.5,1.1,-.3)],.05,'copper',CU,10) for s in(-1,1)]
    # consoles
    for s in(-1,1):
        with T(s*.95,.1,-.02,-s*8):
            ext(0,0,0,[(-.34,0),(.34,0),(.34,.5),(-.34,.72)],.66,'iron',G1,.03,ry=90,back=True) if s<0 else ext(0,0,0,[(-.34,0),(.34,0),(.34,.5),(-.34,.72)],.66,'iron',G1,.03,ry=90,back=True)
            with T(0,.62,0,0,18):
                box(0,-.012,0,.58,.02,.58,'iron','#23232c',.006)
                if s<0:[box(-.21+.105*i,.01,-.2+.1*j,.075,.03,.07,'emit',pick('#ff4a3a','#ffc040','#5aff8a','#5ac8ff','#f8f4e8'),.01) for i in range(5) for j in range(3)];[(bx(-.18+.12*i,.01,.16,.02,.012,.16,'paint','#0c0c10'),box(-.18+.12*i,.015,.12+.06*(i%3),.06,.04,.03,'gloss',RDk,.008)) for i in range(4)]
                else:
                    cyl(0,.01,-.02,.2,.06,'paint','#e8c030',n=30);[bx(sin(tau*k/10)*.17,.066,-.02+cos(tau*k/10)*.17,.03,.006,.07,'paint','#1c1c22',ry=36*k+30) for k in range(10)];cyl(0,.07,-.02,.14,.04,'chrome','#e8ecf2',n=26);lathe(0,.11,-.02,[(.12,0),(.12,.06),(.09,.1),(0,.115)],'gloss','#f02a24',28,hard=60);txt('DO NOT',0,.014,.25,.055,'paint','#f8f4e8',.008,'crumb-bold',rx=-90)
            ext(0,.22,.345,rrect(.44,.22,.03),.02,'iron','#23232c',.006);[cyl(-.12+.24*k,.22,.35,.07,.02,'paper','#f8f4dc',rx=90,n=18) for k in(0,1)] if s<0 else txt('00:12',0,.165,.355,.12,'emit','#ff5a3a',.012,'crumb-bold');[box(-.12+.24*k,.22,.375,.01,.055,.005,'paint',RDk,.001,rz=-40+70*k) for k in(0,1)] if s<0 else 0
    # throne-side cat and lava jars
    for s in(-1,1):
        with T(s*1.24,.1,.38 if s<0 else .36):cyl(0,0,0,.1,.05,'iron',IR,n=16);cyl(0,.05,0,.08,.4,'glass','#ffe0c0',n=18);cyl(0,.05,0,.07,.14,'emit','#ff5a1a',n=14);[sph(.02*sin(k*2),.24+.08*k,.02*cos(k*2),.035-.006*k,'emit','#ff8a3a',n=8) for k in range(3)];cyl(0,.45,0,.1,.05,'iron',IR,n=16)
    with T(.0,.96,.06):box(0,-.02,0,.5,.05,.34,'velvet','#7a1a3a',.025);catnap(-.03,.03,.02,.15,'#fbf8f2','#ffffff',0)
@fit(z=-.04)
def L_grandfinale():
    # the cup, the cake, the whisk
    ext_=0
    for i,(w,h,d,c) in enumerate(((2.3,.12,.96,'#a8243c'),(1.7,.12,.8,'#c8304a'),(1.2,.13,.68,'#e8e0d0'))):box(0,[0,.12,.24][i],-.06,w,h,d,'velvet' if i<2 else 'marble',c,.025);box(0,[0,.12,.24][i]+h-.03,-.06+d/2,w,.03,.02,'gold',GO,.006)
    txt('BEST BRAWL',0,.262,.29,.08,'gloss','#24408a',.02);[ext(s*.7,.175,.35,reg(5,.06,90,.025),.02,'gold',GO,.004) for s in(-1,0,1)]
    for s,t in((-1,'2'),(1,'3')):txt(t,s*.98,.015,.43,.08,'gold',GO,.012)
    with T(0,.37,-.08,sx=1.17,sz=1.08,sy=1.02):
        lathe(0,0,0,[(.3,0),(.31,.05),(.22,.09),(.1,.16),(.075,.24),(.12,.29),(.075,.34),(.12,.4),(.32,.5),(.47,.68),(.53,.88),(.56,.98),(.59,1.0),(.56,1.03),(.5,.98),(.44,.8)],'gold',GO,48,hard=50)
        for k in range(16):a=tau*k/16;tube([(sin(a)*r,y,cos(a)*r) for r,y in((.13,.405),(.325,.505),(.475,.685),(.525,.84))],[.012,.022,.01],'gold','#ffd868',5,sm=2)
        for s in(-1,1):tube([(s*.5,.92,0),(s*.78,.98,0),(s*.86,.76,0),(s*.66,.56,0),(s*.44,.6,0)],[.045,.055,.04],'gold',GO,11,sm=6);tube([(s*.66,.56,0),(s*.76,.5,0),(s*.72,.42,0),(s*.65,.46,0)],[.035,.015],'gold',GO,8,sm=3);sph(s*.8,1.0,0,.05,'gold',GO,n=10)
        ext(0,.74,.475,reg(5,.16,90,.068),.05,'gold','#ffe08a',.016,rx=14);[sph(x,.94,z,.028,'glaze',c,n=8) for x,z,c in[(sin(rad(a))*.555,cos(rad(a))*.555,['#e8304a','#3a8ae0','#48b850'][k%3]) for k,a in enumerate(range(-80,81,20))]]
        # cake
        y=.92
        for i,(r,h,c,c2) in enumerate(((.47,.22,'#f8b0c8','#fff8f0'),(.34,.2,'#fff2dc','#e8405a'),(.22,.17,'#a8dcf0','#fff8f0'))):
            cyl(0,y,0,r,h,'cream',c,n=36,b=.03);m=int(r*24)
            for k in range(m):a=tau*k/m;sph(sin(a)*r,y+.02,cos(a)*r,.034,'cream','#fffaf4',n=7) if i else 0;tube([(sin(a)*r*.99,y+h-.02,cos(a)*r*.99),(sin(a)*r*1.03,y+h-.05-.05*(k%2),cos(a)*r*1.03)],[.035,.024],'cream',c2,6)
            tor(0,y+h-.012,0,r*.97,.028,'cream',c2,n=30,m=6);nn=int(r*17)
            for k in range(nn):a=tau*(k+.5)/nn;rr=(r+[.34,.22,.1][i])/2;sph(sin(a)*rr,y+h+.025,cos(a)*rr,.034,'glaze',['#e02838','#f8b820'][i%2],n=8) if i<2 else 0
            y+=h
        # whisk, standing on its handle
        with T(0,y-.02,0,18,0,-6):
            cyl(0,0,0,.036,.24,'gold',GO,r2=.03,n=14);[tor(0,.05+j*.05,0,.037,.007,'gold','#ffe08a',n=14,m=5) for j in range(4)]
            for k in range(4):
                a=pi*k/4;tube([(0,.23,0)]+[(sin(t)*.17*cos(a),.23+.2*(1-cos(t)),sin(t)*.17*sin(a)) for t in [pi*j/12 for j in range(1,12)]]+[(0,.63,0)],.011,'gold',GO,6);tube([(0,.23,0)]+[(-sin(t)*.17*cos(a),.23+.2*(1-cos(t)),-sin(t)*.17*sin(a)) for t in [pi*j/12 for j in range(1,12)]]+[(0,.63,0)],.011,'gold',GO,6)
            sph(0,.4,0,.05,'emit','#fff0b0',n=10)
    # firework fountains
    for s in(-1,1):
        for x,z,h,c in((.98,-.25,1.35,('#ffe08a','#ff8a5a')),(1.22,.12,1.0,('#ff9ad8','#8ae0ff'))):
            x*=s;y0=.12 if abs(x)<1.1 else 0;lathe(x,y0,z,[(.1,0),(.1,.03),(.075,.06),(.055,.3),(.07,.32)],'gloss',['#3a4ab8','#e8405a'][abs(x)>1.1],16);[tor(x,y0+.12+.09*k,z,.07-.004*k,.012,'gold',GO,n=16,m=5) for k in range(2)]
            for k in range(11):
                a=k*2.4;w=.05+.014*k;hh=h*(1-.045*k);tube([(x,y0+.3,z),(x+sin(a)*w*.6,y0+.3+hh*.55,z+cos(a)*w*.5),(x+sin(a)*w*1.25,y0+.3+hh*.68,z+cos(a)*w*.9),(x+sin(a)*w*1.8,y0+.3+hh*.5,z+cos(a)*w*1.2)],[.009,.016,.004],'emit',c[k%2],5,sm=4);ext(x+sin(a)*w*1.8,y0+.3+hh*.5,z+cos(a)*w*1.2,reg(4,.04,90,.013),.01,'emit',c[(k+1)%2],.002)
    # ribbons, confetti and gifts
    for s in(-1,1):tube([(s*.52,1.42,.02),(s*.7,1.2,.32),(s*.62,.8,.36),(s*.8,.5,.36),(s*.72,.34,.36)],[.03,.035,.02],'velvet',['#e8405a','#3a8ae0'][s>0],8,sm=5)
    for i in range(46):
        x=rnd(-1.25,1.25);z=rnd(.3,.52);y=.242 if abs(x)<.8 and z<.33 else .122 if abs(x)<1.13 and z<.41 else .003;bx(x,y,z,.04,.006,.025,'paper',pick('#e8405a','#f8c830','#3a8ae0','#48b850','#f8a0d0'),ry=rnd(0,180))
    for x,z,w,c,c2 in((-.98,.27,.24,'#3a8ae0','#f8d048'),(.98,.27,.22,'#48b850','#fff4e8')):box(x,.12,z,w,w*.85,w,'gloss',c,.015);box(x,.12,z,w*.2,w*.86,w*1.02,'gloss',c2,.004);box(x,.12,z,w*1.02,w*.86,w*.2,'gloss',c2,.004);[tor(x+s*.045,.12+w*.9,z,.045,.014,'gloss',c2,rx=70,ry=s*30,n=12,m=5) for s in(-1,1)]

def _trim(f):
    """keep every landmark inside its place: 2.8 wide, 2.46 tall, 1.13 deep, front at .55, feet on the floor"""
    def g():
        f();A=np.concatenate([v for L in P.values() for v,_,_,_ in L]);lo=A.min(0);hi=A.max(0);w=hi-lo;k=min(1,2.8/w[0],2.46/hi[1]);q=min(1,max(.8,1.13/(w[2]*k)));K=np.array([k,k*max(1,min(1.09,1.95/(hi[1]*k))),k*q]);z0,z1=lo[2]*K[2],hi[2]*K[2];dz=min(0,.55-z1) if z1>.55 else max(0,min(.55-z1,-.6-z0));dx=-(lo[0]+hi[0])/2*k if abs(lo[0]+hi[0])>.16 else 0
        for L in P.values():
            for i,(V,N,F,C) in enumerate(L):
                V=V*K+[dx,0,dz];V[:,1]=np.maximum(V[:,1],0);N=N/K;L[i]=(V,N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9),F,C)
    return g
for _k in [k for k in list(globals()) if k.startswith('L_')]:globals()[_k]=_trim(globals()[_k])
