from lm import *
# Landmarks, second set: one big funny centrepiece for each kitchen. Produced by Jack Orville Rose Jr
BR='#d8a838';GO='#f0b830';ST='#c4c8ce';CU='#d07a48';WD='#9a6236';DW='#5e3820';CR='#f2e6cf';RD='#c8302c';IR='#3a3c44'
CH='#f0f2f4';TN='#d8a868'
class T:
    def __init__(self,*a,**k):self.m=mat(*a,**k)
    def __enter__(self):stack.append(stack[-1]@self.m)
    def __exit__(self,*a):stack.pop()
def bulbs(pts,r=.03,c=('#ffd98a',),n=8):
    for i,p in enumerate(pts):sph(*p,r,'emit',c[i%len(c)],n=n)
def arcp(cx,cy,cz,r,a0,a1,n=16,ry=None):
    """points of an upright arc, degrees from the right going up"""
    ry=r if ry is None else ry;return [(cx+r*cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*sin(math.radians(a0+(a1-a0)*i/n)),cz) for i in range(n+1)]
def ringp(cx,cy,cz,rx,rz,n,a0=0):return [(cx+rx*sin(a0+tau*i/n),cy,cz+rz*cos(a0+tau*i/n)) for i in range(n)]
def flame(x,y,z,s,c=('#ff5208','#ffb01c')):
    pr=[(0,0),(.22,.08),(.32,.28),(.24,.55),(.1,.82),(0,1)]
    lathe(x,y,z,[(a*s,b*s) for a,b in pr],'emit',c[0],9,hard=181);lathe(x,y,z+.17*s,[(a*s*.6,b*s*.62) for a,b in pr],'emit',c[1],8,hard=181)
def fire(x,y,z,w,h,n=9,d=.12):
    for i in range(n):
        t=(i+.5)/n*2-1;flame(x+t*w/2,y,z+(R.random()-.5)*d,h*(1-.5*abs(t))*R.uniform(.75,1.1))
def puff(x,y,z,r,col='#fbfbff',n=5,fam='snow'):
    blob(x,y,z,r,fam,col,amp=.1,n=14,seed=x*3)
    for i in range(n):a=tau*i/n;blob(x+cos(a)*r*.85,y+sin(a)*r*.45,z+.2*r,r*R.uniform(.5,.7),fam,col,amp=.1,n=12,seed=i)
def cup(x,y,z,s=1,col='#fff4f0',rim='#e87a9a',liq='#9a5424',ry=0,saucer=True):
    with T(x,y,z,ry,s=s):
        if saucer:lathe(0,0,0,[(0,0),(.09,0),(.16,.03),(.155,.036),(.08,.014),(0,.014)],'gloss',col,20);y0=.014
        else:y0=0
        lathe(0,y0,0,[(0,0),(.05,0),(.055,.012),(.085,.05),(.105,.12),(.098,.12),(.09,.1),(0,.1)],'gloss',col,20);lathe(0,y0+.098,0,[(.09,.004),(0,.004)],'syrup',liq,16);tor(0,y0+.12,0,.1015,.006,'gloss',rim,n=20,m=6);tor(.115,y0+.07,0,.032,.01,'gloss',col,rx=90,n=14,m=6)
def tiles(fn,nu,nv,cols,fam='gloss',gap=.1,h=.012,sg=1,pick=None,skip=None,shift=False,jit=.06):
    """little raised tiles over a bent face fn(u,v)"""
    for j in range(nv):
        for i in range(nu):
            if skip and skip(i,j):continue
            o=.5 if shift and j%2 else 0;q=[np.array(fn(((i+a+o)/nu)%1.00001 if shift else (i+a)/nu,(j+b)/nv),float) for a,b in((gap/2,gap/2),(1-gap/2,gap/2),(1-gap/2,1-gap/2),(gap/2,1-gap/2))]
            m=sum(q)/4;n=np.cross(q[1]-q[0]+q[2]-q[3],q[3]-q[0]+q[2]-q[1])*sg;L=np.linalg.norm(n)
            if L<1e-9:continue
            n/=L;V=[p+n*h+(m-p)*.06 for p in q]+q;N=[n]*4+[n+(p-m)/(np.linalg.norm(p-m)+1e-9)*1.6 for p in q];N=[a/np.linalg.norm(a) for a in N];F=[(0,1,2),(0,2,3)]
            for k in range(4):F+=[(4+k,4+(k+1)%4,(k+1)%4),(4+k,(k+1)%4,k)]
            if sg<0:F=[(a,c,b) for a,b,c in F]
            add(V,N,F,fam,cols[(pick(i,j) if pick else R.randrange(len(cols)))%len(cols)],jit=jit)
def bow(x,y,z,s,col,rz=0,fam='velvet'):
    with T(x,y,z,rz=rz,s=s):
        for k in(-1,1):
            tube([(0,0,0),(k*.1,.07,.01),(k*.19,.06,.0),(k*.19,-.05,0),(k*.09,-.05,.01),(0,0,0)],[.02,.035,.04,.04,.035,.02],fam,col,7,sm=3);tube([(0,0,.01),(k*.06,-.1,.02),(k*.12,-.22,.0)],[.018,.03,.034],fam,col,7,sm=3)
        sph(0,0,.02,.038,fam,col,n=10)
def barrel(x,y,z,r,h,col='#b07840',hoop='iron',hc=IR,n=14,top=True,ry=0):
    with T(x,y,z,ry):
        for i in range(n):
            a0=tau*i/n;V=[];
            def f(u,v):
                a=a0+tau/n*(.03+.94*u);q=r*(.84+.16*sin(pi*v));return(sin(a)*q,h*v,cos(a)*q)
            grid(f,3,7,'oak',col,jit=.12)
        for v in(.1,.3,.7,.9):tor(0,h*v,0,r*(.85+.16*sin(pi*v)),.014,hoop,hc,n=28,m=6)
        if top:cyl(0,h*.96,0,r*.83,.02,'oak',col,n=24)
        else:lathe(0,h*.7,0,[(r*.82,h*.3),(r*.8,0)],'oak','#7a4c26',24)
def sign(t,x,y,z,w,h,size,col='#c89050',tc='#5e2a1a',ry=0,rx=0,rz=0,fam='oak',font='dough'):
    w=max(w,len(t)*size*1.12+size*.8)
    with T(x,y,z,ry,rx,rz):ext(0,0,0,rrect(w,h,min(w,h)*.2),.04,fam,col,.01,back=True);txt(t,0,-size*.5,.028,size,'paint',tc,.014,font)
def eyes(x,y,z,s,gap=.5,col='#17121c'):
    for k in(-1,1):sph(x+k*gap*s,y,z,s*.16,'gloss',col,n=10);sph(x+k*gap*s-.04*s,y+.06*s,z+.13*s,s*.05,'gloss','#ffffff',n=6)
def gore(fn,n,m,cols,fam='fabric',k=4,**kw):
    for i in range(n):grid(lambda u,v:fn((i+u)/n,v,u),k,m,fam,cols[i%len(cols)],jit=.02,**kw)

def cap(x,y,z,Rr,t0,amp,k,col,fam='glaze',sy=1,off=.05,nu=48,nv=8,seed=0,sz=1):
    """sauce poured over a ball, with drips; t0 = how far down it reaches, radians"""
    def f(u,v):
        a=tau*u+pi;e=t0+amp*(sin(a*k+seed)*.6+sin(a*(k//2+1)+seed*2)*.4);t=e*v;q=Rr*(1+off*(1-v**5)+off*.7*max(0,1-abs(v-.86)*6));return(q*sin(t)*sin(a),q*cos(t)*sy,q*sin(t)*cos(a)*sz)
    with T(x,y,z):grid(f,nu,nv,fam,col,flip=True)
def crys(x,y,z,r,h,col,rx=0,rz=0,ry=0,fam='glassd',tip=.35,n=6):
    V=[];N=[];F=[]
    def tr(*p):
        p=[np.array(q,float) for q in p];m=np.cross(p[1]-p[0],p[2]-p[0]);m/=np.linalg.norm(m)+1e-9;b=len(V);V.extend(p);N.extend([m]*len(p));F.extend([(b,b+i,b+i+1) for i in range(1,len(p)-1)])
    h1=h*(1-tip)
    for i in range(n):
        a,b=tau*i/n,tau*(i+1)/n;A=(r*.8*sin(a),0,r*.8*cos(a));B=(r*.8*sin(b),0,r*.8*cos(b));C=(r*sin(b),h1,r*cos(b));D=(r*sin(a),h1,r*cos(a));tr(A,B,C,D);tr(D,C,(r*.12,h,0))
    add(V,N,F,fam,col,mat(x,y,z,ry,rx,rz),jit=.1)
def lolly(x,y,z,r,h,c1,c2,rz=0,rx=0,ry=0,stick='#fffaf0'):
    with T(x,y,z,ry,rx,rz):
        cyl(0,0,0,.022*(r/.2)**.5,h,'paper',stick,n=10);cyl(0,h+r*.8,-r*.16,r,r*.32,'glaze',c1,rx=90,n=30,b=r*.09)
        tube([(r*.9*(i/40)*cos(i/40*tau*2.6),h+r*.8+r*.9*(i/40)*sin(i/40*tau*2.6),r*.165) for i in range(3,41)],[r*.05,r*.1,r*.1],'glaze',c2,7)
def ruffle(x,y,z,r0,r1,h,k,col,fam='leaf',nu=84,sz=1,sag=.05):
    with T(x,y,z,sz=sz):grid(lambda u,v:(sin(tau*u+pi)*(r0+(r1-r0)*v+.02*v*sin(tau*u*k*1.7)),h*v*sin(tau*u*k)-sag*v*v+.03*v,cos(tau*u+pi)*(r0+(r1-r0)*v+.02*v*sin(tau*u*k*1.7))),nu,4,fam,col,flip=True)
def L_tearoom():
    # a gilded birdcage as tall as a wardrobe, home to a three-storey tea set
    with T(0,0,-.08,sz=.62):
        cyl(0,0,0,1.02,.1,'paint','#f6e8ee',n=44,b=.02);cyl(0,.1,0,.96,.1,'gold',GO,n=44,b=.02);cyl(0,.2,0,.9,.03,'paint','#8fd0c0',n=40)
        def P(a,t):
            if t<.6:return(sin(a)*.9,.22+1.25*t/.6,cos(a)*.9)
            q=(t-.6)/.4*pi/2;return(sin(a)*.9*cos(q)**.8 if q<pi/2 else 0,1.47+.68*sin(q),cos(a)*.9*cos(q)**.8 if q<pi/2 else 0)
        for i in range(24):
            a=tau*(i+.5)/24;d=abs((a+pi)%tau-pi)
            if d<.62:tube([P(a,.62+.38*j/9) for j in range(10)],.017,'gold',GO,6)
            else:tube([P(a,.0)]+[P(a,.6)]+[P(a,.6+.4*j/10) for j in range(1,11)],.017,'gold',GO,6)
        for y in(.26,.86,1.47):
            if y>1:tor(0,y,0,.9,.03,'gold',GO,n=48,m=8)
            else:tube([(sin(q)*.9,y,cos(q)*.9) for q in [.66+(tau-1.32)*j/40 for j in range(41)]],.024,'gold',GO,8)
        for i in range(24):a=tau*(i+.5)/24;sph(sin(a)*.93,1.47,cos(a)*.93,.034,'gold','#ffd868',n=8)
    # door left open
    with T(.56,.24,.36,62):
        tube([(0,0,0),(.52,0,0),(.52,.95,0),(.26,1.2,0),(0,.95,0)],.022,'gold',GO,7,closed=True,sm=4);[tube([(x,0,0),(x,1.08,0)],.012,'gold',GO,6) for x in(.13,.26,.39)];tor(.5,.55,0,.05,.012,'gold','#ffd868',rx=90,n=14,m=6)
    lathe(0,2.13,-.08,[(.14,0),(.1,.06),(.05,.08),(.07,.13),(0,.18)],'gold',GO,20);tor(0,2.36,-.08,.08,.018,'gold',GO,rx=90,n=20,m=7);bow(0,2.17,.06,1.35,'#e8508a')
    # the tea stand
    lathe(0,.23,-.02,[(.56,0),(.52,.1),(.5,.4),(0,.42)],'fabric','#f6b8cc',36,wob=.05);[tor(0,.64,-.02,.5,.022,'fabric','#fff6f8',n=36,m=6)]
    for y,r in((.68,.52),(1.06,.38),(1.4,.25)):lathe(0,y,-.02,[(0,-.01),(r*.7,-.01),(r,.035),(r*.98,.045),(r*.7,.012),(0,.012)],'gloss','#fff8f4',36);tor(0,y+.04,-.02,r,.01,'gold',GO,n=36,m=6)
    cyl(0,.66,-.02,.03,.76,'gold',GO,n=12)
    for i in range(5):a=-1.25+i*.625;cup(sin(a)*.37,.69,-.02+cos(a)*.37,.82,['#fff4f0','#cfe8f8','#fff0b8','#d8f0d0','#f4d8f0'][i],['#e87a9a','#4a8ac8','#e8a030','#5aa86a','#a86ac8'][i],ry=math.degrees(a)*.6-20)
    for i in range(9):
        a=tau*i/9+.2;c=['#f49ac0','#a8dca0','#f8dc80'][i%3]
        with T(sin(a)*.26,1.075,-.02+cos(a)*.26):cyl(0,0,0,.075,.03,'bread',c,n=14);cyl(0,.03,0,.068,.02,'cream','#fff6ea',n=14);cyl(0,.05,0,.075,.035,'bread',c,n=14,b=.015)
    with T(0,1.41,-.02):
        lathe(0,0,0,[(0,0),(.1,0),(.17,.07),(.18,.14),(.13,.23),(.08,.25)],'gloss','#f27aa4',28);lathe(0,.245,0,[(.085,0),(.07,.03),(.02,.05),(.03,.075),(0,.1)],'gloss','#fff4f0',18);tube([(.15,.08,0),(.25,.12,0),(.29,.24,0)],[.04,.025,.02],'gloss','#f27aa4',9,sm=4);tube([(-.14,.2,0),(-.25,.2,0),(-.24,.08,0),(-.14,.06,0)],.018,'gloss','#fff4f0',8,sm=4)
        for i in range(8):a=tau*i/8;sph(sin(a)*.18,.12,cos(a)*.18,.02,'gloss','#fff4f0',n=8)
    # roses climbing one side, two plush finches
    pts=[(-.95+.05*sin(i*1.3),.2+i*.16,.12+.03*cos(i)) for i in range(9)];tube(pts,.016,'leaf','#4a8a34',6,sm=3)
    for i,p in enumerate(pts):
        [leaf(*p,.13,.08,i*70+k*130,-30,'#5a9a40') for k in(0,1)]
        if i%2:blob(p[0],p[1],p[2]+.05,.065,'fabric',['#e8447a','#f8a0c0'][i//2%2],amp=.2,f=5,n=12,seed=i)
    for x,z,c,ry in((-.5,.18,'#5ab4e8',25),(.46,.22,'#f8c840',-30)):
        with T(x,2.0 if x<0 else 2.03,z-.14,ry):sph(0,0,0,.095,'fabric',c,sy=.95,n=14);sph(0,.1,.03,.07,'fabric',c,n=12);cyl(0,.1,.09,.02,.045,'gloss','#f08a28',r2=.002,rx=90,n=8);eyes(0,.125,.085,.07,.5);sph(0,-.02,.05,.07,'fabric','#fff6ea',n=10);leaf(0,.02,-.06,.16,.07,180,-20,c,.1,fam='fabric')
    for s in(-1,1):
        with T(s*1.18,0,.22):lathe(0,0,0,[(0,0),(.1,0),(.15,.2),(.16,.2),(.16,.24),(.13,.24),(.12,.2),(0,.2)],'gloss','#8fd0c0',20);cyl(0,.2,0,.02,.3,'bark','#7a5a40',n=8);blob(0,.58,0,.19,'moss','#5a9a40',amp=.08,n=16);[sph(.19*sin(k*2.4)*cos(k),.58+.17*sin(k*1.7),.19*abs(cos(k*2.4))*.9,.03,'fabric','#f8a0c0',n=8) for k in range(9)]

def L_lemonade():
    # a hand squeezer the size of a rowing boat, pouring straight into the barrel
    Y='#f8cc2c';G='#6ab43c'
    for s in(-1,1):cyl(s*1.22,0,-.34,.045,2.02,'paint','#fff6e4',n=14);sph(s*1.22,2.42,-.42,.06,'gloss',Y,n=14)
    for i in range(12):
        x0=-1.3+i*2.6/12;c=[Y,'#fffaf0'][i%2]
        grid(lambda u,v:(x0+u*2.6/12,2.38-.42*v**1.3,-.46+.52*v),3,7,'fabric',c,both=True,jit=.01);x=x0+1.3/12;ext(x,1.96,.06,[(-1.3/12,0),(1.3/12,0)]+[(1.3/12*cos(pi*k/8),-.1*sin(pi*k/8)) for k in range(1,8)],.012,'fabric',c,.003,back=True)
    box(0,2.36,-.44,2.64,.05,.06,'paint','#fff6e4',.015)
    box(0,1.62,-.38,2.4,.07,.06,'paint','#fff6e4',.015)
    # squeezer
    with T(-.12,1.22,.02,0,-14):
        lathe(0,-.3,0,[(.05,0),(.2,.03),(.34,.16),(.39,.3),(.42,.32),(.42,.36),(.37,.36),(.32,.18),(0,.1)],'gloss',G,34);[sph(.16*sin(a),-.275,.16*cos(a),.022,'paint','#2f5a1c',n=8) for a in [k*tau/8 for k in range(8)]]
        sph(0,.04,0,.36,'glaze',Y,sy=.7,n=30);lathe(0,.03,0,[(.365,0),(.365,.03),(.33,.035)],'cream','#fff8d8',34)
        with T(-.42,.08,0,rz=13):
            lathe(.42,.08,0,[(.4,0),(.42,.02),(.4,.12),(.3,.24),(.14,.31),(0,.32)],'gloss',G,34);box(.98,.14,0,.66,.07,.15,'gloss',G,.03);tube([(.72,.18,0),(1.0,.18,0),(1.62,.18,0)],[.07,.07,.085],'rubber','#f4f0e4',14);tor(1.68,.18,0,.05,.018,'chrome',CH,n=16,m=6)
        for z in(-.1,.1):cyl(-.44,.03,z-.03,.075,.06,'chrome',CH,rx=90,n=18)
        cyl(-.44,.03,-.16,.03,.32,'chrome',CH,rx=90,n=12);box(-.36,-.05,0,.2,.1,.12,'gloss',G,.03);box(.6,-.02,0,.5,.07,.15,'gloss',G,.03);tube([(.72,.015,0),(1.0,.015,0),(1.55,.0,0)],[.07,.07,.085],'rubber','#f4f0e4',14)
    # stand that carries it
    for x in(-.62,1.0):box(x,0,-.2,.14,1.36 if x>0 else 1.24,.14,'oak',TN,.02);box(x,0,-.2,.34,.08,.5,'oak',TN,.02)
    tube([(1.0,1.33,-.2),(1.0,1.36,0),(1.0,1.33,.1)],.035,'iron',IR,9,sm=3);tube([(-.62,1.22,-.2),(-.58,1.24,-.1),(-.55,1.24,.0)],.05,'iron',IR,9,sm=3)
    # juice and barrel
    for k in range(6):a=k*tau/6;tube([(-.12+.13*sin(a),.95,.02+.13*cos(a)),(-.12+.1*sin(a),.82,.05+.1*cos(a)),(-.12+.05*sin(a),.68,.08+.05*cos(a))],[.02,.024,.03],'syrup','#ffd838',7)
    barrel(-.12,0,.08,.46,.74,'#c08848',n=16,top=False);cyl(-.12,.6,.08,.375,.05,'syrup','#ffd838',n=28);[tor(-.12,.655,.08,q,.012,'syrup','#fff0a0',n=24,m=6) for q in(.1,.2)]
    for x,z in((-.3,.25),(.1,.2)):
        cyl(x,.65,z,.09,.02,'glaze',Y,n=16,rx=8);cyl(x,.67,z,.075,.006,'cream','#fff3b0',n=16,rx=8)
    cyl(-.12,.24,.5,.04,.1,'brass',BR,rx=90,n=14);cyl(-.12,.14,.59,.028,.12,'brass',BR,n=12);cyl(-.12,.27,.58,.014,.08,'brass',BR,n=8);box(-.12,.34,.58,.14,.03,.03,'gloss',RD,.012)
    cyl(-.12,0,.62,.07,.13,'glass','#ffffff',r2=.085,n=18);cyl(-.12,.005,.62,.062,.08,'syrup','#ffd838',r2=.07,n=16)
    # crates of lemons and cups
    for cx in(-1.0,.78):
        with T(cx,0,.3,8 if cx<0 else -10):
            for s in(-1,1):[box(0,.02+k*.12,s*.2,.6,.1,.025,'pine','#d8a868',.008) for k in range(3)];[box(s*.29,.02+k*.12,0,.025,.1,.4,'pine','#c89858',.008) for k in range(3)]
            for i in range(17):
                x=-.21+(i%5)*.105;z=-.12+(i//5%3)*.12;y=.33 if i<15 else .43
                if i>=15:x=(i-15.5)*.13;z=.02
                with T(x,y+.02*R.random(),z,R.random()*180):sph(0,0,0,.07,'glaze',Y,sx=1.25,n=12);sph(.085,0,0,.02,'glaze',Y,n=6)
    for i in range(4):[leaf(-1.0+.12*i-.15,.42,.34,.12,.07,i*90,-30,'#5a9a40')]
    sign('LEMONADE',0,2.18,.02,1.34,.24,.13,'#3f8a2c','#fff6d0',rx=-20,fam='paint')

def cookie(x,y,z,r,k=0,rx=0,ry=0,rz=0,col='#d09048'):
    with T(x,y,z,ry,rx,rz):
        blob(0,r*.17,0,r,'bread',col,sy=.24,amp=.06,f=3,n=12,seed=k)
        for i in range(6):a=i*2.4+k;q=r*.75*((i+.6)/7)**.5;sph(sin(a)*q,r*.33,cos(a)*q,r*.14,'glaze','#4a2414',n=6)
def L_cookiefactory():
    # stamp, bake, roll away: the cookie press with its own conveyor
    with T(-.06,0,0,s=.93):
        RE='#e04a3a';TE='#3aa8a0'
        for x in(-1.1,1.1):[box(x,0,z,.1,.5,.1,'steel',ST,.015) for z in(-.24,.34)]
        box(0,.44,.05,2.7,.16,.74,'paint',TE,.04);box(0,.6,.05,2.62,.025,.6,'rubber','#2c2e38',.01)
        for s in(-1,1):cyl(s*1.31,.52,-.25,.1,.6,'steel',ST,rx=90,n=20)
        for i in range(21):box(-1.27+i*.127,.622,.05,.02,.008,.58,'rubber','#50535f',.003)
        for i in range(9):cyl(-1.12+i*.28,.52,.42,.045,.02,'brass',BR,rx=90,n=14)
        # press
        for s in(-1,1):box(s*.56-.1,.55,-.18,.2,1.35,.34,'paint',RE,.04);cyl(s*.34-.1,.75,.0,.035,1.1,'chrome',CH,n=14)
        box(-.1,1.78,-.14,1.5,.36,.5,'paint',RE,.07);box(-.1,1.72,-.12,1.4,.05,.5,'chrome',CH,.015)
        cyl(-.1,1.28,.03,.13,.5,'chrome',CH,n=24);[tor(-.1,1.34+k*.08,.03,.135,.018,'steel',ST,n=24,m=6) for k in range(4)]
        box(-.1,1.14,.0,.86,.12,.42,'steel',ST,.03);cyl(-.1,1.0,.05,.25,.14,'brass',BR,n=32);ext(-.1,1.0,.05,reg(5,.2,90,.1),.04,'brass','#ffd868',rx=90)
        with T(-.1,.63,.05):
            blob(0,.03,0,.25,'dough','#ecca88',sy=.22,amp=.03,n=22);ext(0,.09,0,reg(5,.17,90,.085),.02,'dough','#d8a860',rx=-90)
        txt('COOKIE-O-MATIC',-.1,1.91,.115,.1,'paint','#fff6e4',.02)
        # hopper with dough
        lathe(-.4,2.12,-.14,[(.1,0),(.12,.05),(.27,.26),(.28,.3),(.25,.3)],'steel',ST,24);blob(-.4,2.4,-.14,.23,'dough','#ecca88',sy=.5,n=16)
        for i in range(3):cyl(.1+i*.18,2.12,-.14,.05,.03,'chrome',CH,n=14);sph(.1+i*.18,2.19,-.14,.05,'emit',['#ff5a4a','#ffd048','#6ae06a'][i],n=12)
        # dials and lever
        with T(.66,1.2,.02):
            box(0,0,0,.3,.46,.2,'paint','#fff2d8',.04)
            for k,(x,y,r,c) in enumerate(((0,.31,.1,'#e04a3a'),(-.07,.13,.055,'#3aa8a0'),(.07,.13,.055,'#f0b030'))):cyl(x,y,.1,r,.025,'chrome',CH,rx=90,n=22);cyl(x,y,.122,r*.82,.008,'paper','#ffffff',rx=90,n=20);box(x+.2*r,y,.132,r*.14,r*.7,.006,'paint',c,.002,rz=-40+k*60)
            for k in range(3):box(-.08+k*.08,.03,.1,.045,.035,.03,'emit',['#6ae06a','#ffd048','#ff5a4a'][k],.008)
        tube([(-.84,1.4,-.1),(-1.0,1.42,-.05),(-1.05,1.72,.0)],.03,'chrome',CH,9,sm=4);sph(-1.05,1.78,.0,.075,'gloss','#ffd048',n=16);cyl(-.8,1.4,-.17,.08,.16,'steel',ST,rx=90,n=18)
        # dough balls in, cookies out
        for i in range(3):blob(-1.18+i*.3,.68,.05+.06*(i%2),.095,'dough','#ecca88',sy=.8,amp=.1,n=14,seed=i)
        k=0
        for x in(.42,.68,.94,1.2):
            for z in(-.1,.2):cookie(x+.03*(z>0),.632,z,.12,k,ry=k*50);k+=1
        # tin and the pile
        with T(1.45,0,.3):
            cyl(0,0,0,.24,.3,'gloss','#3a6ac8',n=32);[ext(sin(a)*.24,.15,cos(a)*.24,reg(5,.05,90,.022),.012,'gloss','#ffd868',ry=math.degrees(a)) for a in(-1.2,-.6,0,.6,1.2)];tor(0,.3,0,.24,.012,'chrome',CH,n=32,m=6)
            for i in range(8):a=i*2.4;q=.13*(i%4>0);cookie(sin(a)*q,.27+i*.022,cos(a)*q,.12,i,rx=R.uniform(-25,25),rz=R.uniform(-25,25))
        cookie(1.36,.36,.25,.12,3,rz=-70);cookie(1.15,0,.52,.11,5);cookie(-.95,.0,.48,.12,8,rx=6)
        for s in range(12):cyl(-.6+R.random()*1.6,0,.42+R.random()*.1,.012+.015*R.random(),.01,'bread','#c88a48',n=6)
        # rolling pin on hooks, oven mitt
        with T(-1.02,.28,.42,rz=6):cyl(-.2,0,.03,.05,.4,'oak',TN,rz=-90,n=14);cyl(-.28,0,.03,.02,.56,'oak',WD,rz=-90,n=10)

def L_cereal():
    # breakfast for a giant: a bowl, a spoon and a box that will not stop pouring
    cs=['#f04a5a','#f8b030','#58b8f0','#7ac850','#c878e0','#ff8ab0']
    with T(.35,0,-.02,sz=.72):
        lathe(0,0,0,[(0,0),(.42,0),(.44,.07),(.4,.1),(.62,.25),(.8,.52),(.86,.78),(.82,.8),(.77,.76),(.7,.62),(0,.62)],'gloss','#3a78d8',48)
        for v,r in((.42,.735),(.5,.785)):tor(0,v,0,r,.016,'gloss','#ffffff',n=48,m=7)
        for i in range(18):a=tau*i/18;sph(sin(a)*.84,.66,cos(a)*.84,.045,'gloss','#ffd848',n=10)
        lathe(0,.7,0,[(.76,.0),(.4,.02),(0,.02)],'cream','#fffaf0',44)
        for i in range(46):
            a=i*2.39996;q=.7*((i+.5)/46)**.5;tor(sin(a)*q,.73+.025*R.random(),cos(a)*q,.068,.031,'bread',cs[i%6],n=11,m=7,rx=R.uniform(-28,28),rz=R.uniform(-28,28))
        [tor(sin(i)*.45*i/14,.79+.02*(i%3),cos(i)*.45*i/14,.068,.031,'bread',cs[(i*5+1)%6],n=11,m=7,rx=R.uniform(-60,60),rz=R.uniform(-50,50)) for i in range(14)]
    # spoon
    with T(.62,.74,.1,20,0,-38):
        tube([(0,0,0),(0,.35,0),(0,.9,.0),(0,1.3,-.03),(0,1.52,-.0)],[.03,.032,.036,.07,.06],'chrome',CH,12,sm=4);ext(0,1.38,.045,[(-.0,.09),(-.06,.02),(0,-.09),(.06,.02)],.015,'gold',GO)
    # tower of boxes
    def cbox(x,y,z,w,h,d,c,t,ry=0,rz=0,rx=0,open_=False):
        with T(x,y,z,ry,rx,rz):
            box(0,0,0,w,h,d,'card',c,.015);box(0,h*.62,d/2,w*.88,h*.26,.012,'paint','#fff6e4',.004);txt(t,0,h*.62+h*.13-.05*w/.6,d/2+.012,.1*w/.6,'paint',RD if c!=RD else '#3a4ab8',.01)
            for i in range(3):tor((i-1)*w*.24,h*.32+.03*(i%2),d/2+.02,w*.09,w*.04,'bread',cs[i+(c<'#8')],rx=90,n=14,m=7)
            box(0,h*.06,d/2,w*.5,h*.08,.01,'paint','#ffd848',.003)
    cbox(-.98,0,-.12,.74,.82,.34,'#f07028','LOOPS',6);cbox(-1.0,.82,-.12,.66,.7,.3,'#58b868','O-BITS',-8)
    # the pouring box on top
    with T(-.82,1.86,-.08,0,0,-64):
        w,h,d=.56,.82,.28
        for s in(-1,1):box(0,-h/2,s*(d/2-.01),w,h,.02,'card','#e03a5a',.006);box(s*(w/2-.01),-h/2,0,.02,h,d,'card','#c82a4a',.006);
        box(0,-h/2,0,w,.02,d,'card','#c82a4a',.006);box(0,h/2-.14,0,w*.9,.02,d*.9,'bread','#f8b030',.006)
        for s in(-1,1):grid(lambda u,v:((u-.5)*w,h/2+.14*v,s*(d/2+.1*v)),3,3,'card','#f8d8b0',both=True)
        ext(0,.12,d/2,reg(12,.26,90,.2),.015,'paint','#ffd848');txt('LOOPS',0,.075,d/2+.012,.095,'paint','#e03a5a',.012);[tor((i-1)*.15,-.2,d/2+.01,.055,.025,'bread',cs[i],rx=90,n=14,m=7) for i in range(3)]
    for i in range(34):
        t=(i+.5)/34;x=-.4+.72*t+.0;y=2.05+.12*t-1.32*t*t;sp=.06+.12*t;tor(x+R.uniform(-sp,sp),y+R.uniform(-sp,sp)*.8,-.05+R.uniform(-sp,sp),.066,.03,'bread',cs[R.randrange(6)],n=11,m=7,rx=R.random()*180,rz=R.random()*180)
    for i in range(16):x=R.uniform(-1.3,1.4);tor(x,.032,.42+R.random()*.13 if abs(x-.35)<.7 else R.uniform(.15,.5),.066,.031,'bread',cs[i%6],n=11,m=7)
    # milk bottle and a splash
    with T(1.36,0,-.2):lathe(0,0,0,[(0,0),(.17,0),(.18,.04),(.18,.5),(.08,.72),(.08,.82),(.1,.84),(.1,.88),(0,.88)],'gloss','#fffdf6',28);cyl(0,.88,0,.1,.05,'foil','#58b8f0',n=20);box(0,.18,.17,.22,.2,.03,'paint','#58b8f0',.01);txt('MILK',0,.245,.188,.065,'paint','#ffffff',.01)
    lathe(.95,0,.4,[(.2,0),(.17,.018),(0,.022)],'cream','#fffaf0',24,wob=.2)

def L_picnic():
    # lunch is leaving: a picnic basket under its own balloon, with sandwiches for ballast
    cs=['#e8483a','#fff4e0','#f8b838','#fff4e0','#3aa0c8','#fff4e0']
    with T(0,1.36,-.06,sz=.66):
        def f(u,v,w):
            a=tau*u;t=v*pi*.93+pi*.07;r=.98*max(0,sin(t))**.85*(1.0 if t>1.4 else .72+.28*t/1.4);b=1+.035*sin(pi*w);return(sin(a)*r*b,.52-.56*cos(t),cos(a)*r*b)
        gore(f,18,18,cs,k=5)
        lathe(0,-.09,0,[(.19,0),(.215,.08)],'fabric','#c8302c',30);tor(0,-.09,0,.19,.018,'fabric','#f8b838',n=30,m=6)
        for i in range(18):
            a=tau*(i+.5)/18;ext(sin(a)*1.0,.3,cos(a)*1.0,[(-.13,.09),(.13,.09),(0,-.13)],.012,'fabric',cs[(i*2)%6] if i%3 else '#f8b838',.003,ry=math.degrees(a),rx=16,back=True)
        tor(0,.4,0,1.0,.016,'fabric','#c8302c',n=54,m=6)
    sph(0,2.44,-.06,.05,'gloss','#f8b838',n=12)
    # basket
    W,D,H0,H=.52,.32,.2,.72
    def side(u,h):
        q=u*4;k=int(q)%4;t=q-int(q);c=[(-W,D),(W,D),(W,-D),(-W,-D)];a,b=c[k],c[(k+1)%4];fl=1+.12*h;return((a[0]+(b[0]-a[0])*t)*fl,H0+h*H,(a[1]+(b[1]-a[1])*t)*fl-.02)
    for k in range(4):
        n=[16,10,16,10][k];
        for j in range(9):
            for i in range(n):
                p=np.array(side((k+(i+.5)/n)/4,(j+.5)/9));L=(2*W if k%2==0 else 2*D)/n;o=.018 if (i+j)%2 else 0
                q=[0,90,180,270][k];nx,nz=[(0,1),(1,0),(0,-1),(-1,0)][k]
                with T(p[0]+nx*o,p[1]-.04,p[2]+nz*o,q):grid(lambda u,v:((u-.5)*L*1.12,v*.082,.02*sin(pi*u)+.012*sin(pi*v)),3,3,'straw',['#d8a050','#c88c40'][(i+j)%2])
    box(0,H0+.02,-.02,1.0,H-.06,.6,'fabric','#f4e2bc',.02)
    tube([side((k+ (0 if m==0 else .5))/4,1.0) for k in range(4) for m in(0,1)],.045,'straw','#a86c30',9,closed=True);tube([side(k/4+.001,0.0) for k in range(4)],.04,'straw','#a86c30',9,closed=True)
    grid(lambda u,v:((u-.5)*1.12,H0+H+.055+.01*sin(u*30)-.0*v,-.02+(v-.5)*.7),14,4,'fabric','#fff4e0')
    for i in range(14):
        x=-.52+i*.08;grid(lambda u,v:(x+(u-.5)*.082,H0+H+.05-.2*v-.05*abs(sin(i*1.0))*v,.345+.045*sin(min(1,v*3)*pi/2)+.012*sin(i*1.7)),2,4,'fabric',[RD,'#fff4e0'][i%2],both=True)
    for sx in(-1,1):
        for sz in(-1,1):tube([(sx*W*1.08,H0+H,sz*D*1.05-.02),(sx*.18,1.31,sz*.1-.06)],.014,'straw','#e8d0a0',6)
    # burner
    for s in(-1,1):tube([(s*.2,.95,-.05),(s*.16,1.12,-.05)],.016,'iron',IR,6)
    cyl(0,1.05,-.05,.13,.05,'brass',BR,n=20);cyl(0,1.1,-.05,.07,.05,'copper',CU,r2=.1,n=18);flame(0,1.12,-.05,.24)
    # food in the basket
    for i,(x,z,rz) in enumerate(((-.36,-.05,14),(-.27,.0,6))):
        with T(x,.92,z,0,-8,rz):blob(0,.17,0,.24,'bread','#d8944a',sx=.27,sz=.27,amp=.03,n=14);[box(0,.05+k*.09,.06,.07,.012,.01,'bread','#f4dcb0',.003,rz=25) for k in range(4)]
    for i in range(3):sph(.27+i*.1,1.0,.1-.05*i,.075,'glaze',['#e03a30','#7ac040','#e03a30'][i],n=14)
    lathe(.4,.95,-.14,[(0,0),(.05,0),(.055,.16),(.025,.22),(.025,.28),(0,.28)],'glassd','#7a2a4a',14)
    cyl(.02,.88,.12,.14,.09,'food','#f8c840',n=22);ext(.02,.965,.12,[(0,0)]+[(.13*cos(pi*k/20),.13*sin(pi*k/20)) for k in range(0,9)],.012,'food','#fff0a8',rx=-90);cyl(-.02,.88,-.18,.08,.12,'syrup','#d82848',n=16);cyl(-.02,1.0,-.18,.085,.03,'fabric',RD,n=16);cyl(.2,.88,-.2,.07,.1,'syrup','#f0a020',n=16);cyl(.2,.98,-.2,.075,.03,'fabric','#fff4e0',n=16)
    # sandwich sandbags
    def sand(x,y,z,s,ry,k):
        with T(x,y,z,ry,s=s):
            tri=[(-.16,.0),(.16,.0),(0,.22)]
            for j,(c,d,z0,f) in enumerate((('#f0d8a8',.05,-.055,'bread'),('#7ac040',.022,-.02,'leaf'),(['#f8c0b0','#f8d040','#e05a4a'][k%3],.026,.004,'food'),('#f0d8a8',.05,.045,'bread'))):ext(0,-.22,z0,[(a*(1+.08*(j%3>0)),b-.015*(j%3>0)) for a,b in tri],d,f,c,.01,back=True)
            tube([(0,-.02,0),(0,.13,0)],.012,'straw','#e8d0a0',6);tor(0,-.02,0,.03,.01,'straw','#e8d0a0',rx=90,n=10,m=5)
    for i,x in enumerate((-.42,-.14,.14,.42)):sand(x,.74-.04*(i%2),.42,1.05,0,i)
    for s in(-1,1):sand(s*.64,.72,.02,1.05,s*90,s+1);sand(s*.63,.7,-.2,1.0,s*90,s+2)
    # blanket and leftovers, stakes
    n=9
    for i in range(n*2):
        for j in range(5):
            c=[[RD,'#f0988c'],['#f0988c','#fff4e0']][i%2][j%2];x0=-1.22+i*2.44/(n*2);z0=-.5+j*.21;grid(lambda u,v:(x0+u*.1356,.012+.008*sin(x0*9+u)+.006*sin(z0*11),z0+v*.21),2,2,'fabric',c,flip=True,jit=.01)
    for s in(-1,1):tube([(s*W*1.1,.85,.2),(s*1.0,.35,.3),(s*1.18,.05,.34)],.012,'straw','#e8d0a0',6);cyl(s*1.18,0,.34,.02,.16,'oak',WD,n=8)
    with T(-.95,.02,.12):
        lathe(0,0,0,[(0,0),(.17,0),(.2,.03),(.16,.015),(0,.015)],'gloss','#58b8d8',24);blob(0,.05,0,.13,'food','#f0c040',sy=.5,amp=.1,n=14);[sph(.08*sin(k*2),.1,.08*cos(k*2),.03,'glaze','#7ac040',n=8) for k in range(4)]
    with T(.95,.02,-.1):cyl(0,0,0,.13,.3,'gloss','#f8b838',n=22);cyl(0,.3,0,.09,.08,'chrome',CH,n=18);tor(.14,.17,0,.07,.016,'gloss','#f8b838',rx=90,n=14,m=6)
    cup(.72,.02,.38,.75,'#fff4e0',RD,'#e8a030')

def L_pizzeria():
    # a mosaic oven like a glowing beetle and a tower of boxes that should have fallen last week
    with T(0.08,0,-.1,s=.9):
        X=-.42
        with T(X,0,-.1,sz=.78):
            lathe(0,0,0,[(.92,0),(.92,.62)],'brick','#b8583c',40);[box(sin(a)*.93,.02,cos(a)*.93,.12,.56,.03,'brick','#d8785a',.01,ry=math.degrees(a)) for a in [tau*i/22 for i in range(22)] if cos(a)>-.2 and abs(sin(a))>.42]
            lathe(0,.62,0,[(.98,0),(1.0,.03),(.98,.08),(.8,.09)],'marble','#f2ece0',44)
            lathe(0,.7,0,[(.83*cos(t),1.05*sin(t)) for t in [pi/2*i/10 for i in range(11)]],'plaster','#e8dcc4',40)
            def dome(u,v):t=v*1.32;a=u*tau;return(sin(a)*.84*cos(t),.71+1.07*sin(t),cos(a)*.84*cos(t))
            C=['#1f7a8c','#2aa0a8','#e8b83a','#d84a34','#f4ead4','#184a68']
            def pk(i,j):return 3 if j in(2,) else 2 if j in(1,3) else [0,1,5,1][((i+j)//2)%4] if (i+j*2)%7 else 4
            def sk(i,j):a=(i+.5)/40*tau;return cos(a)>.72 and j<6
            for j in range(13):
                n=40 if j<8 else 26 if j<11 else 14
                tiles(lambda u,v:dome(u,(j+v)/13),n,1,C,gap=.14,h=.018,pick=lambda i,_:pk(i,j),skip=lambda i,_:sk(int(i*40/n),j))
        cyl(X,1.72,-.14,.13,.6,'copper',CU,n=20);cyl(X,2.3,-.14,.19,.05,'copper',CU,n=20);lathe(X,2.35,-.14,[(.19,0),(.0,.1)],'copper',CU,20)
        # mouth
        n=13
        for i in range(n):
            a=pi*(i+.5)/n
            with T(X+cos(a)*.42,.98+sin(a)*.4,.5,rz=math.degrees(a)-90):box(0,-.07,0,.1,.15,.22,'brick',['#d8785a','#c4644a'][i%2],.012)
        for s in(-1,1):[box(X+s*.42,.71+k*.095,.5,.15,.09,.22,'brick',['#d8785a','#c4644a'][k%2],.012) for k in range(3)]
        ext(X,.71,.44,arch(.72,.66),.1,'paint','#3a1a14',.01);box(X,.68,.52,.98,.05,.24,'stone','#cabfae',.015)
        fire(X,.74,.53,.56,.46,7,.04);[tube([(X-.2+k*.12,.75,.5),(X-.05+k*.12,.76,.58)],.03,'bark','#6a4a34',7) for k in range(3)]
        with T(X+.02,.735,.62):cyl(0,0,0,.17,.02,'bread','#d89848',n=24);cyl(0,.018,0,.145,.012,'food','#f0b840',n=22);[cyl(.085*sin(k*1.3),.028,.085*cos(k*1.3),.032,.008,'glaze','#c83a28',n=10) for k in range(5)]
        # wood store under the oven
        ext(X,.04,.62,arch(.66,.5),.03,'paint','#2c1a16');[tube([(X-.24+(i%5)*.12,.1+(i//5)*.115,.6),(X-.24+(i%5)*.12,.1+(i//5)*.115,.67)],.052,'oak',R.choice(['#c89a62','#b88850']),9) for i in range(13)]
        # leaning tower of pizza boxes
        y=0;x=.98;B=['#f4ead4','#e8d4b0','#f8f0e0']
        for i in range(17):
            x+=.006+.0035*i*(1 if i<11 else -.6);w=.62-.004*i;rz=0
            with T(x,y,.02+.02*sin(i*2),R.uniform(-7,7),0,-min(3.5,i*.35)):
                box(0,0,0,w,.105,w,'card',B[i%3],.012);box(0,.012,w/2,w*.96,.05,.008,'paint',[RD,'#3a8a48'][i%3==1],.002)
                if i%2==0:txt('PIZZA',0,.022,w/2+.006,.036,'paint','#fff6e4',.006)
            y+=.107
        with T(x,y,.0,6,0,-6):
            w=.56;box(0,0,0,w,.08,w,'card','#f4ead4',.01);cyl(0,.07,0,.25,.03,'bread','#d89848',n=30);cyl(0,.095,0,.215,.012,'food','#f4c048',n=28)
            for k in range(9):a=k*2.4;q=.17*((k+.5)/9)**.5;cyl(sin(a)*q,.105,cos(a)*q,.038,.01,'glaze','#c83a28',n=12)
            [leaf(.1*sin(k*2+1),.115,.1*cos(k*2+1),.07,.05,k*100,-10,'#4a9a3a') for k in range(4)]
            with T(0,.08,-w/2,0,-112+90):box(0,0,0,w,w*.9,.02,'card','#f8f0e0',.006);txt('MAMMA!',0,.2,.012,.075,'paint',RD,.01)
        # peel, basil pot, flour sack
        with T(X-1.06,0,.18,0,-8,-4):cyl(0,0,0,.022,1.35,'oak',TN,n=10);ext(0,1.55,0,rrect(.4,.46,.12),.025,'oak',TN,back=True)
        with T(.44,0,.5):lathe(0,0,0,[(0,0),(.09,0),(.13,.17),(.145,.17),(.145,.2),(.11,.2),(0,.17)],'clay','#c86a44',18);[leaf(0,.18,0,.17,.1,k*47,-60+(k%3)*14,'#4a9a3a') for k in range(9)]
        for i in range(3):sph(.62+i*.1,.05,.5-.05*(i%2),.055,'glaze','#e03a28',n=12)

def L_sushibar():
    # the good ship Sticky Rice
    with T(-.02,0,-.02,s=.92):
        WC='#c8894a'
        for s in(-1,1):
            ext(s*.72,0,-.02,[(-.26,0),(.26,0),(.2,.07),(.1,.12),(.12,.34),(-.12,.34),(-.1,.12),(-.2,.07)],.6,'walnut',DW,.02)
        box(0,.06,-.02,1.5,.07,.1,'walnut',DW,.015)
        def hull(t,h,off=0):
            w=(max(0,1-abs(t)**2.6))**.62*.5+.015;y0=.24+.1*abs(t)**3;y1=.72+.42*max(0,t)**3+.3*max(0,-t)**4;L=1.12+.2*h
            return(t*L,y0+(y1-y0)*h,(w*(.45+.55*h**.6)+off))
        for s in(-1,1):
            for j in range(5):
                grid(lambda u,v:(lambda p:(p[0],p[1],s*p[2]-.03))(hull(u*2-1,(j+v)/5,.012*(1-v))),34,3,'oak',['#c8894a','#b87a3e'][j%2],flip=s<0,both=j==4)
            tube([(lambda p:(p[0],p[1]+.01,s*p[2]-.03))(hull(-1+2*i/30,1)) for i in range(31)],.035,'walnut','#7a4426',8)
        grid(lambda u,v:(lambda p:(p[0]*.97,.66+.25*max(0,u*2-1)**4+.12*max(0,1-u*2)**4,(v*2-1)*p[2]*.97-.03))(hull(u*2-1,.85)),30,5,'pine','#e0b078',flip=True)
        # prow curl and stern
        tube([(1.28,1.1,-.03),(1.42,1.34,-.03),(1.36,1.52,-.03),(1.24,1.46,-.03),(1.29,1.38,-.03)],[.06,.05,.045,.04,.03],'walnut','#7a4426',10,sm=5)
        # mast and sail with a fish on it
        cyl(-.12,.66,-.22,.04,1.72,'oak',WD,n=14);sph(-.12,2.4,-.22,.06,'gold',GO,n=12);[cyl(-.82,y,-.2,.024,1.4,'oak',WD,rz=-90,n=10) for y in(1.06,2.24)]
        grid(lambda u,v:(-.12+(u-.5)*1.3*(1-.04*sin(v*pi)),1.07+v*1.17,-.18+.2*sin(u*pi)*sin(v*pi)**.7),18,14,'fabric','#fff4dc',both=True)
        for k in(-1,1):grid(lambda u,v:(-.12+k*.36+(u-.5)*.16,1.07+v*1.17,-.172+.2*sin((.5+k*.277+(u-.5)*.12)*pi)*sin(v*pi)**.7),4,14,'fabric','#e04a3a')
        with T(-.12,1.64,.05):
            ext(0,0,0,[(.26*cos(a),.15*sin(a)) for a in [tau*i/20 for i in range(20)]],.02,'fabric','#3a78b8');ext(-.3,0,0,[(.09,0),(-.1,.14),(-.05,0),(-.1,-.14)],.02,'fabric','#3a78b8');sph(.15,.04,.015,.028,'gloss','#ffffff',n=8);sph(.155,.04,.036,.014,'gloss','#17121c',n=6);[tube(arcp(-.02-k*.09,0,.014,.07,-50,50,5),.008,'fabric','#fff4dc',5) for k in range(2)]
        for x in(-1.1,1.1):tube([(-.12,2.3,-.22),(x,.95+.1*(x>0),-.1)],.009,'straw','#e8d0a0',5)
        # cargo
        def nig(x,y,z,c,ry=0,st=True,s=1):
            with T(x,y,z,ry,s=s):
                for i in range(26):R_=R.random();blob(R.uniform(-.13,.13),.02+.06*R.random(),R.uniform(-.055,.055),.03,'dough','#fffaf0',sx=1.4,amp=.05,n=7,seed=i)
                blob(0,.05,0,.1,'dough','#fff6e8',sx=1.5,sy=.6,sz=.8,amp=.05,n=14);f=lambda u,v:((u-.5)*.42,.125+.02*sin(v*pi)-.09*abs(2*u-1)**3,(v-.5)*.19);grid(f,12,6,'glaze',c,flip=True);grid(lambda u,v:tuple(np.array(f(u,v))-np.array([0,.03,0])*(1-abs(2*v-1)**6)*(1-abs(2*u-1)**8)),12,6,'glaze',c)
                if st:[grid(lambda u,v:((q+(u-.5)*.018-.03*(v*2-1)**2*0+.03*(v-.5)),.131+.02*sin(v*pi)-.09*abs(2*((q+(u-.5)*.018+.03*(v-.5))/.42))**3,(v-.5)*.185),2,6,'glaze','#ffe0c8',flip=True) for q in(-.13,-.065,0,.065,.13)]
        def maki(x,y,z,c,r=.095,rx=0,rz=0,ry=0):
            with T(x,y,z,ry,rx,rz):cyl(0,0,0,r,.12,'food','#1f3a2c',n=22);cyl(0,.004,0,r*.9,.125,'dough','#fffaf0',n=20);cyl(-.02,.008,.01,r*.32,.13,'glaze',c[0],n=10);cyl(.03,.008,-.01,r*.26,.13,'glaze',c[1],n=10)
        Z=.16
        nig(-.82,.70,.12,'#ff8a5a',70);nig(-.5,.69,Z,'#ff8a5a',78);nig(-.18,.69,Z,'#e84a4a',82,False);nig(.14,.69,Z,'#ffd048',84,False)
        for i in range(8):maki(.44+(i%4)*.19,.69+.03*(i%4==3),.24-(i//4)*.22-.04*(i%4>1),[('#ff8a5a','#7ac040'),('#e84a4a','#ffd048')][i%2])
        for i in range(3):maki(.53+i*.19,.815,.13,('#7ac040','#ff8a5a'))
        maki(.72,.94,.12,('#ffd048','#e84a4a'))
        blob(.96,.93,-.03,.09,'dough','#8ac050',sy=.9,amp=.15,n=12);[leaf(-.95+.02*k,.8,-.05,.2,.12,k*60,-50,['#f8a8a0','#ffc8c0'][k%2],.8,fam='glaze') for k in range(6)]
        for i in range(3):leaf(-.62+i*.62,.69,-.12,.3,.16,20*i,-48,'#3f8a3a')
        # wasabi cannon, plates, soy, chopstick oars
        for s,x in((1,-.42),(1,.4)):tube([(x-.24,1.0,.3),(x+.26,.08,.6)],[.028,.016],'gloss','#c83a2c',9)
        for i in range(6):lathe(-1.38+.01*sin(i*3),i*.035,.28,[(0,0),(.14,0),(.22,.03),(.215,.036),(.13,.012),(0,.012)],'gloss',['#f04a4a','#4a9ae8','#f8d048','#5ab868','#fff4e0','#c878e0'][i],24)
        maki(-1.38,.19,.28,('#ff8a5a','#ffd048'),.08)
        with T(1.4,0,.3):lathe(0,0,0,[(0,0),(.12,0),(.17,.07),(.16,.08),(.11,.03),(0,.03)],'gloss','#2a3a78',24);cyl(0,.03,0,.135,.025,'syrup','#2a1410',n=20)
        with T(1.45,0,-.05):lathe(0,0,0,[(0,0),(.07,0),(.085,.04),(.08,.16),(.035,.24),(.035,.28),(0,.28)],'glassd','#3a1c14',16);cyl(0,.28,0,.05,.06,'gloss',RD,n=14)

def L_taco():
    # the taco you can see from the next town
    box(0,0,-.05,2.3,.12,.7,'paint','#2f5a78',.03);box(0,.12,-.05,2.1,.03,.55,'steel',ST,.01)
    for s in(-1,1):
        cyl(s*.62,.12,-.12,.07,1.2,'paint','#f0f0ea',n=16);tor(s*.62,.2,-.12,.09,.025,'iron',IR,n=18,m=6);tube([(s*.62,.7,-.12),(s*1.0,.15,.12)],.028,'steel',ST,8);tube([(s*.62,.7,-.12),(s*1.0,.15,-.3)],.028,'steel',ST,8)
    # the taco
    with T(0,1.12,0,0,-4):
        L=1.12;H=1.12
        sh=[(L*cos(a),H*sin(a)) for a in [pi*i/36 for i in range(37)]];sh2=[(x*.985+.02,y*1.05+.06) for x,y in sh]
        ext(.03,.04,-.24,sh2,.14,'paint','#d88a28',.03)
        cs=['#6ac040','#86d850','#4aa030']
        for i in range(30):
            a=pi*(i+.5)/30;pass
            with T(cos(a)*L*.95,sin(a)*H*.97+.03,-.09+.06*(i%2),0,0,math.degrees(a)-90):grid(lambda u,v:((u-.5)*.26,v*.16+.02*sin(u*9+i),.05*sin(u*8+i)*v),7,4,'leaf',cs[i%3],both=False)
        for i in range(11):
            a=pi*(i+.7)/12;blob(cos(a)*L*.98,sin(a)*H*1.0+.04,-.03,.085,'glaze','#e8382a',amp=.08,n=12,seed=i)
        for i in range(24):
            a=pi*(i+.3)/24;tube([(cos(a)*L*.96,sin(a)*H*.96,.0),(cos(a+.03)*L*1.04,sin(a+.03)*H*1.04+.02,.05),(cos(a+.05)*L*1.03,sin(a+.05)*H*1.0,.13)],.016,'food','#ffd848',5,sm=2)
        ext(0,0,.06,sh,.16,'paint','#f8b840',.035)
        for i in range(26):a=R.uniform(.15,pi-.15);q=R.random()**.5*.86;cyl(cos(a)*L*q,.05+sin(a)*H*q*.92,.135,.02+.025*R.random(),.012,'paint','#e89a28',rx=90,n=9)
        tube([(x*.93,y*.93+.05,.15) for x,y in sh],.022,'emit','#ff5a3a',8);tube([(-L*.93,.05,.15),(L*.93,.05,.15)],.022,'emit','#ff5a3a',8)
        bulbs([(x*.995,y*.995+(.015 if 0<i<36 else .02),.165) for i,(x,y) in enumerate(sh)],.036,('#fff0b0','#ffd060'))
        bulbs([(-L*.9+i*L*1.8/16,.0,.165) for i in range(17)],.036,('#fff0b0','#ffd060'))
        # face
        for s in(-1,1):sph(s*.3,.62,.13,.085,'gloss','#2a1410',sy=1.25,sz=.6,n=16);sph(s*.3-.025,.66,.18,.026,'gloss','#ffffff',n=8);cyl(s*.5,.49,.135,.08,.014,'paint','#ff8a6a',rx=90,n=18)
        tube(arcp(0,.55,.155,.14,200,340,12),.02,'gloss','#2a1410',7)
        txt('TACO',0,.13,.155,.23,'gloss','#d8281c',.05)
    # arrow
    with T(0,.62,.08):
        ext(0,.14,0,[(-.86,-.13),(.5,-.13),(.5,-.24),(.88,0),(.5,.24),(.5,.13),(-.86,.13)],.1,'paint','#d8382c',.02);txt('OPEN LATE',-.13,.08,.055,.12,'emit','#fff0c0',.02);bulbs([(-.82+i*.1,.24,.06) for i in range(13)]+[(-.82+i*.1,.04,.06) for i in range(13)],.02,('#ffe08a',))
    # sandbags, cactus, chilli, sauce
    for s in(-1,1):
        for k in range(3):blob(s*(.86+.16*(k%2)*(k<2)),.21+.13*(k>1),.1-.12*(k==2),.15,'fabric','#c8a878',sx=1.2,sy=.52,amp=.06,n=14,seed=k)
    with T(-1.0,.0,.42):
        lathe(0,0,0,[(0,0),(.1,0),(.14,.18),(.155,.18),(.155,.22),(.12,.22),(0,.19)],'clay','#d8643c',20);cyl(0,.2,0,.075,.34,'fabric','#4a9a48',n=14,b=.06);sph(0,.54,0,.074,'fabric','#4a9a48',n=12);tube([(.06,.32,0),(.17,.34,0),(.17,.46,0)],.04,'fabric','#4a9a48',9,sm=4);sph(.17,.46,0,.04,'fabric','#4a9a48',n=8);tube([(-.06,.38,0),(-.15,.4,0),(-.15,.5,0)],.036,'fabric','#4a9a48',9,sm=4);sph(-.15,.5,0,.036,'fabric','#4a9a48',n=8);[box(.076*sin(a),.27+.06*k,.076*cos(a),.03,.008,.008,'paint','#fff4d8',.002,ry=math.degrees(a)) for k in range(4) for a in(-.8,0,.8)];blob(0,.63,.02,.05,'fabric','#ff6aa0',amp=.2,f=5,n=10)
    with T(1.0,.0,.42):lathe(0,0,0,[(0,0),(.1,0),(.11,.03),(.11,.3),(.05,.42),(.045,.47),(0,.47)],'gloss','#e03a24',20);cyl(0,.47,0,.05,.08,'gloss','#3a9a48',r2=.03,n=14);cyl(0,.1,0,.113,.14,'paper','#fff4d8',n=20);txt('HOT',0,.145,.112,.05,'paint','#e03a24',.012)
    with T(.68,.02,.46,20):tube([(-.14,.03,0),(0,.035,.03),(.12,.03,-.01),(.17,.06,-.02)],[.035,.04,.03,.006],'glaze','#e03a24',9,sm=3);tube([(-.14,.03,0),(-.2,.05,0)],.01,'leaf','#4a9a48',5)


def L_noodle():
    # one bowl to feed the street, and chopsticks that need a crane
    BB='#d8b060';RR='#d8342c'
    # bamboo gantry
    def bam(p,q,r):
        tube([p,q],r,'gloss',BB,12)
        for i in range(1,6):
            t=i/6;c=[p[k]+(q[k]-p[k])*t for k in range(3)];d=np.array(q,float)-np.array(p,float);d/=np.linalg.norm(d);tube([np.array(c)-d*.012,np.array(c)+d*.012],r*1.14,'gloss','#b8883a',12)
    for s in(-1,1):bam((s*1.32,0,-.4),(s*1.12,2.2,-.36),.05);bam((s*1.32,0,.1),(s*1.14,2.1,-.34),.036)
    bam((-1.42,2.14,-.36),(1.42,2.14,-.36),.055)
    for s in(-1,1):[tor(s*1.12,2.1+k*.035,-.36,.075,.016,'straw','#f0e0b8',n=14,m=6,rz=s*8) for k in range(3)]
    # low table and bowl
    [box(sx*.85,0,sz*.32,.12,.2,.12,'walnut',DW,.02) for sx in(-1,1) for sz in(-1,1)];box(0,.18,.0,2.0,.08,.96,'walnut','#74452a',.025)
    with T(0,.26,0,sz=.62):
        lathe(0,0,0,[(.3,0),(.33,.06),(.3,.08),(.62,.24),(.8,.5),(.84,.7),(.8,.71),(.76,.62),(.7,.5)],'gloss',RR,50);lathe(0,.54,0,[(.76,0),(0,.01)],'syrup','#d88828',44)
        tor(0,.66,0,.835,.02,'gloss','#fff4dc',n=50,m=7)
        for i in range(16):
            a=tau*i/16
            for r,c in((.13,'#fff4dc'),(.085,RR),(.045,'#fff4dc')):
                with T(sin(a)*.72,.36,cos(a)*.72,math.degrees(a),36):cyl(0,-.06,.0+(.13-r)*.12,r,.02,'gloss',c,rx=90,n=16)
        for i in range(34):
            a=R.random()*tau;q=R.random()**.6*.55;rr=.1+.1*R.random();tube([(sin(a)*q+rr*sin(b)*(1+.4*sin(b*3+i)),.57+.04*R.random(),cos(a)*q+rr*cos(b)*(1+.3*cos(b*2+i))) for b in [k*.7 for k in range(9)]],.021,'dough',['#f8e0a0','#f0d088'][i%2],5,sm=2)
    # toppings
    def egg(x,y,z,ry,rx):
        with T(x,y,z,ry,rx):sph(0,0,0,.13,'food','#fff8ec',sx=1.2,sy=.7,n=18,top=.5);cyl(0,-.01,0,.128,.014,'food','#fff8ec',n=22);cyl(0,.0,0,.075,.016,'glaze','#f8a020',n=16)
    egg(-.36,.93,.24,20,24);egg(-.1,.95,.33,-14,28)
    def naru(x,y,z,ry,rx):
        with T(x,y,z,ry,rx):
            ext(0,0,0,reg(14,.13,90,.115),.045,'food','#fffaf4',rx=-90);tube([(.09*t*cos(t*11),.027,.09*t*sin(t*11)) for t in [.12+.88*k/22 for k in range(23)]],.012,'food','#ff6a9a',6)
    naru(.24,.93,.3,0,24);naru(.48,.92,.2,30,20)
    for k in range(3):box(.5-.07*k,.8,-.26+.03*k,.34,.5,.012,'food','#1f3a2c',.004,rx=-10,rz=-14+k*5,ry=-10)
    for i in range(20):a=R.random()*tau;q=R.random()**.5;tor(sin(a)*q*.6,.89+.03*R.random(),.05+cos(a)*q*.32,.028,.011,'leaf',['#6ac040','#98d868'][i%2],n=9,m=5,rx=R.uniform(-30,30))
    for i in range(3):
        with T(-.52+.08*i,.88,.08-.09*i,20,20):grid(lambda u,v:((u-.5)*.3,.03*sin(v*8),(v-.5)*.16),4,8,'wet',['#e8907a','#d87860'][i%2],flip=True)
    # lifted noodles
    for i in range(30):
        t=i/29-.5;x=.02+t*.3;z=.03+.06*sin(i*2.3);tp=1.86+.02*sin(i)
        tube([(x*1.1+.03*sin(i),.82,z+.1),(x+.02*sin(i*1.7),1.2,z+.08),(x,1.6,z+.05),(x,tp,z*.3),(x+.01,1.66,z-.09),(x*1.05,1.45+.25*sin(i*1.3),z-.11)],.019,'dough',['#f8e0a0','#f0d088','#fcecb8'][i%3],5,sm=3)
    # chopsticks slung from the beam
    for s,z in((1,.05),(-1,-.06)):tube([(-.3,1.74+.02*s,z),(1.3,2.02+.12*s,z-.1)],[.022,.045],'gloss','#2c2a34',10);tube([(.98,1.966+.095*s,z-.08),(1.3,2.02+.12*s,z-.1)],[.045,.05],'gloss',RR,10)
    for s in(-1,1):tube([(.75,2.14,-.36),(.75,2.02,-.1)],.012,'straw','#f0e0b8',6)
    tor(.75,1.93,-.05,.1,.014,'straw','#f0e0b8',rz=80,n=16,m=6)
    # lanterns, steam
    for s in(-1,1):
        with T(s*1.32,1.62,-.2):
            tube([(0,.2,0),(0,.5,-.12)],.008,'iron',IR,5);cyl(0,-.2,0,.08,.03,'walnut','#2c2a34',n=14);cyl(0,.18,0,.08,.03,'walnut','#2c2a34',n=14)
            lathe(0,-.18,0,[(.07,0)]+[((.09+.1*sin(pi*(k+.5)/9)+(.012 if k%2 else 0)),.36*(k+.5)/9) for k in range(9)]+[(.07,.36)],'gloss','#f0483a',20,hard=60);txt('SLURP' if s<0 else 'YUM',0,-.035,.2,.055 if s<0 else .075,'paint','#fff4dc',.01);tube([(0,-.2,0),(0,-.36,0)],[.012,.03],'fabric','#f8c040',7)
    for x,y,k in((-.62,1.12,0),(.62,1.1,2)):
        tube([(x+.07*sin(t*5+k)*(1-.2*t),y+t*.62,-.05) for t in [i/12 for i in range(13)]],[.02,.045,.04,.012],'snow','#ffffff',8)

def L_burger():
    # the Bun of Fame, on chrome
    with T(0,0,-.12,sz=.62):
      cyl(0,0,-.05,1.05,.1,'chrome',CH,n=48);cyl(0,.1,-.05,.92,.08,'gloss',RD,n=48);bulbs([(p[0],.14,p[2]) for p in ringp(0,0,-.05,.93,.93,34) if p[2]>-.3],.032,('#ffe6a0','#ffc040'))
      lathe(0,.18,-.05,[(.86,0),(.86,.02),(.7,.03),(.66,.2),(.76,.27)],'gloss','#fff4dc',48);[cyl(sin(a)*.7,.2,cos(a)*.7,.03,.2,'chrome',CH,n=10) for a in [k*tau/20 for k in range(20)]]
    for _ in(0,):ext(0,.1,.5,[(-.36,-.0),(.36,0),(.4,.09),(.36,.18),(-.36,.18),(-.4,.09)],.04,'brass',BR);txt('BUN OF FAME',0,.155,.523,.062,'paint','#5e2418',.012)
    with T(0,.44,-.12,sz=.6):
        lathe(0,0,0,[(.0,0),(.78,0),(.9,.06),(.92,.16),(.86,.24),(0,.25)],'bread','#dd9a48',44,hard=60);lathe(0,.23,0,[(.88,0),(.86,.02),(0,.03)],'bread','#f8e0b0',36)
        ruffle(0,.27,0,.6,1.06,.05,12,'#6ac040');ruffle(0,.3,0,.6,1.0,.05,11,'#8ad850')
        blob(0,.42,0,.93,'food','#6a3a22',sy=.13,amp=.03,f=7,n=44)
        def ch(u,v):
            x=(u-.5)*2;z=(v-.5)*2;S=.78;X=x*S;Z=z*S;q=math.hypot(X,Z);Q=min(q,.9);dr=max(0,q-.88);k=Q/(q+1e-9);return(X*k*(1+.04*(dr>0)),.56-dr*1.35,Z*k*(1+.04*(dr>0)))
        with T(0,0,0,45):grid(ch,24,24,'cream','#ffc020',flip=True)
        for i in range(7):a=tau*i/7+.45;cyl(sin(a)*.62,.56,cos(a)*.62,.32,.07,'glaze','#e0382a',n=26,rx=R.uniform(-3,3));cyl(sin(a)*.62,.625,cos(a)*.62,.27,.012,'wet','#f07058',n=22)
        for i in range(11):a=tau*i/11;cyl(sin(a)*.76,.64,cos(a)*.76,.16,.035,'wet','#8ab83a',n=16,rx=4);cyl(sin(a)*.76,.665,cos(a)*.76,.125,.014,'wet','#b8d868',n=14)
        for i in range(8):a=tau*i/8+.2;tor(sin(a)*.6,.7,cos(a)*.6,.27,.022,'wet',['#c878b8','#f0d8ec'][i%2],n=16,m=5)
        cap(0,.62,0,.9,1.7,.16,9,'#e03a2a',sy=.16,nu=64)
        lathe(0,.72,0,[(0,0),(.9,0),(.97,.05),(.96,.18),(.86,.36),(.66,.5),(.36,.59),(0,.62)],'bread','#e09a42',48,hard=60)
        for i in range(90):
            a=i*2.39996;t=.14+1.02*((i+.5)/90)**.55;x,z=sin(t)*sin(a)*.93,sin(t)*cos(a)*.93;y=.74+.61*cos(t)**.72
            with T(x,y,z,math.degrees(a),math.degrees(t)*.8):sph(0,0,0,.03,'food','#fff0cc',sx=.6,sy=.45,sz=1.1,n=5)
    # flag
    cyl(.0,1.74,-.12,.02,.6,'oak',TN,n=8);sph(0,2.34,-.12,.035,'gold',GO,n=10);grid(lambda u,v:(.02+u*.46,2.04+v*.26-.03*u,-.12+.05*sin(u*6)),12,4,'fabric',RD,both=True);ext(.24,2.16,-.06,reg(5,.085,90,.038),.02,'fabric','#fff4dc')
    # fries, ketchup, mustard, cola
    with T(-1.12,0,.22,14):
        ext(0,0,0,[(-.15,0),(.15,0),(.21,.42),(.1,.38),(0,.36),(-.1,.38),(-.21,.42)],.2,'card',RD,.01,back=True);txt('FRY',0,.14,.105,.1,'paint','#ffe060',.012)
        for i in range(24):box(-.15+(i%8)*.043,.24,-.06+.05*(i//8),.04,.34+.12*R.random(),.04,'food',['#f8d060','#f0c048'][i%2],.006,rz=(3.5-(i%8))*4,rx=R.uniform(-8,8))
    for x,z,c,t in((1.02,.3,RD,'KETCHUP'),(1.26,.1,'#f8c020','MUSTARD')):
        with T(x,0,z):lathe(0,0,0,[(0,0),(.12,0),(.135,.03),(.135,.42),(.1,.5),(.09,.54),(.07,.56),(.02,.76),(0,.76)],'plastic',c,20);txt(t[0],0,.18,.135,.16,'paint','#fff4dc',.012)
    for p in((-.7,.5),(.66,.53)):blob(p[0],.03,p[1],.07,'food','#f8d060',amp=.3,n=9)
    sph(.62,.04,.5,.045,'wet','#8ab83a',n=10)

def donut(x,y,z,Rr,r,fr,ry=0,rx=0,rz=0,dough='#dfa050',spr=60,seed=0):
    """a ring that faces the viewer (rx=0) with icing and sprinkles"""
    with T(x,y,z,ry,rx,rz):
        tor(0,0,0,Rr,r,'bread',dough,rx=90,n=40,m=14)
        def f(u,v):
            a=tau*u;o=1.5+.22*sin(a*7+seed)+.12*sin(a*11);i=1.35+.12*sin(a*5+seed);p=-i+(i+o)*v;q=r*(1.05+.035*max(0,1-abs(abs(p)-1.25)*3) if 0<v<1 else .98);d=Rr+q*sin(p);return(cos(a)*d,sin(a)*d,q*cos(p))
        grid(f,72,12,'glaze',fr,flip=True)
        rr=random.Random(seed)
        for k in range(spr):
            a=rr.random()*tau;p=rr.uniform(-1.05,1.2);q=r*1.08;d=Rr+q*sin(p)
            with T(cos(a)*d,sin(a)*d,q*cos(p),0,0,math.degrees(a)):
                with T(0,0,0,math.degrees(p)):cyl(-.02*r/.2,0,0,.011*r/.2,.05*r/.2,'glaze',['#ffffff','#ffe048','#58c8f8','#7ae068','#a868f0','#ff7a38'][k%6],rz=rr.random()*180,n=5)
def L_donut():
    # the gate of the Great Glazed One
    V='#d8402c';BK='#2a2630'
    box(0,0,-.08,2.7,.1,.86,'stone','#b8b0a4',.03);box(0,.1,-.08,2.5,.08,.66,'stone','#cac2b4',.03)
    for s in(-1,1):
        lathe(s*1.02,.18,-.12,[(.19,0),(.2,.05),(.17,.22),(.15,.24)],'gloss',BK,24);lathe(s*1.02,.4,-.12,[(.13,0),(.11,1.62)],'gloss',V,24);cyl(s*1.02,1.42,-.12,.125,.05,'gold',GO,n=24)
        box(s*1.02,1.52,-.12,.16,.2,.36,'gloss',V,.02)
    box(0,1.55,-.12,2.5,.15,.16,'gloss',V,.02)
    def beam(y0,h,d,w,up,fam,col):
        n=22;top=[(w*(i/n*2-1),y0+h+up*abs(i/n*2-1)**2.4) for i in range(n+1)];bot=[(w*.96*(i/n*2-1),y0+up*abs(i/n*2-1)**2.4) for i in range(n+1)];ext(0,0,-.12,bot+top[::-1],d,fam,col,.015)
    beam(1.98,.15,.26,1.38,.13,'gloss',V);beam(2.13,.07,.42,1.46,.15,'gloss',BK);[ext(s*1.36,2.22,.1,reg(8,.05),.02,'gold',GO) for s in(-1,1)]
    sign('GLAZE',0,1.84,.0,.56,.26,.13,'#f6e6c0','#c83a78',fam='paint');box(0,1.7,-.06,.6,.28,.04,'gold',GO,.02)
    # the ring
    donut(0,.98,.05,.36,.185,'#ff78ae',rx=-14,spr=84,seed=2)
    for s in(-1,1):tube([(s*.24,1.44,.04),(s*.3,1.6,-.04)],.02,'straw','#e8d0a0',7);tor(s*.25,1.4,.02,.075,.018,'straw','#e8d0a0',ry=s*20,rx=20,rz=70,n=16,m=6)
    # straw rope with paper zigzags and bells
    pts=[(-.9+1.8*i/16,1.46-.12*(1-(i/8-1)**2),.03) for i in range(17)]
    for q in range(2):tube([(p[0],p[1]+.022*sin(i*1.6+q*pi),p[2]-.06+.022*cos(i*1.6+q*pi)) for i,p in enumerate(pts)],.024,'straw',['#e8d0a0','#d8b878'][q],7,sm=3)
    for x in(-.74,.74):
        for k in range(4):box(x+.035*(-1)**k,1.3-k*.075,.03,.09,.08,.008,'paper','#fffaf0',.002)
    # stone lanterns
    for s in(-1,1):
        with T(s*1.2,.1,.24,s*-8):
            cyl(0,0,0,.13,.06,'stone','#a8a094',n=8);cyl(0,.06,0,.06,.28,'stone','#b8b0a4',n=12);cyl(0,.34,0,.13,.05,'stone','#a8a094',n=8);box(0,.39,0,.15,.13,.15,'emit','#ffb648',.01);[box(a*.075,.39,b*.075,.03,.14,.03,'stone','#b8b0a4',.005) for a in(-1,1) for b in(-1,1)];lathe(0,.52,0,[(.2,0),(.19,.03),(.08,.1),(.04,.12),(.05,.16),(0,.2)],'stone','#a8a094',8);blob(.06,.58,.03,.05,'moss','#6a9a4a',sy=.4,n=8)
    # offerings: small donuts, milk, stairs of sprinkles
    for i,(x,c) in enumerate(((-.5,'#7a4424'),(-.22,'#fff0d0'),(.3,'#68c8f0'))):
        with T(x,.18,.16):lathe(0,0,0,[(0,0),(.08,0),(.06,.05),(.13,.08),(.13,.09),(0,.09)],'oak',WD,20);donut(0,.135,0,.068,.04,c,rx=-90,spr=14,seed=i+3)
    with T(.56,.18,.16):lathe(0,0,0,[(0,0),(.06,0),(.065,.02),(.065,.16),(.055,.16),(.055,.13),(0,.13)],'gloss','#ffffff',16);tube([(0,.1,0),(.03,.28,0)],.008,'paper',V,5)
    donut(-.66,.05,.44,.075,.042,'#a868f0',rx=-90,spr=12,seed=9)
    for i in range(46):cyl(R.uniform(-1.1,1.1),.105 if i%2 else .012,R.uniform(.28,.34) if i%2 else R.uniform(.38,.52),.012,.05,'glaze',['#ff78ae','#ffe048','#58c8f8','#7ae068','#a868f0'][i%5],rz=90,ry=R.random()*180,n=5)

def L_candy():
    # a geode of rock candy with somebody's lollipop garden at the door
    with T(0,0,-.03,s=.88):
        RK=['#8a6a78','#7a5c6c','#9a7a86'];CS=['#ff5ab0','#c868ff','#58c8ff','#ff8ad0','#9a7aff']
        n=13
        for i in range(n):
            a=math.radians(-8+196*i/(n-1));x=cos(a)*1.08;y=max(.12,.95+sin(a)*1.12);blob(x,y*.98,-.18,.34,'rock',R.choice(RK),amp=.22,f=2.2,sz=1.15,n=16,seed=i,ridge=.4)
        for s in(-1,1):blob(s*1.12,.2,-.02,.36,'rock',RK[0],amp=.25,f=2,n=16,seed=s+5,ridge=.4);blob(s*1.14,.62,-.12,.33,'rock',RK[1],amp=.25,f=2,n=16,seed=s+8,ridge=.4)
        blob(0,.95,-.5,1.0,'rock',RK[1],sz=.32,amp=.12,n=24,seed=3)
        ext(0,.02,-.2,arch(1.6,1.86,18),.04,'paint','#4a1a58',.01);ext(0,.05,-.17,arch(1.3,1.6,16),.02,'emit','#3a0c58',.01);ext(0,.05,-.155,arch(.95,1.2,14),.02,'emit','#6a1484',.01);ext(0,.05,-.14,arch(.6,.8,14),.02,'emit','#b81c90',.01);[crys(-.4+.2*i,.03,-.08,.07+.02*(i%2),.75-.16*abs(i-2)+.1*(i%2),CS[i],rz=(2-i)*9) for i in range(5)]
        # crystals grow inward and out of the crown
        for i in range(30):
            a=math.radians(-4+188*i/29);q=.88+.05*sin(i*2.1);x=cos(a)*q*.98;y=.93+sin(a)*q;h=.24+.18*abs(sin(i*1.9));crys(x,max(.05,y),-.02+.07*sin(i*3.3),.055+.03*R.random(),h,CS[i%5],rz=math.degrees(a)+90+R.uniform(-16,16),rx=R.uniform(0,28))
        for i in range(26):
            a=math.radians(-2+184*i/25);x=cos(a)*.98;y=.94+sin(a)*1.0;crys(x,max(.1,y),.08+.05*sin(i*1.7),.05+.035*R.random(),.2+.16*abs(sin(i*2.7)),CS[(i*2+1)%5],rx=math.degrees(1.0),rz=math.degrees(a)-90+R.uniform(-30,30))
        for i in range(17):
            a=math.radians(38+104*i/16);crys(cos(a)*1.2,.98+sin(a)*1.16,-.2+.12*sin(i*2),.07+.04*abs(sin(i)),.26+.22*abs(sin(i*2.3)),CS[(i*3)%5],rz=math.degrees(a)-90+R.uniform(-14,14),rx=R.uniform(-8,30))
        for i in range(12):crys(-.62+i*.112,.02,.06+.1*sin(i*2.2),.045+.03*R.random(),.14+.2*abs(i-5.5)/5.5,CS[i%5],rx=R.uniform(-8,16),rz=(5.5-i)*4)
        # lollipops, canes, gumdrops
        lolly(-1.28,0,.34,.24,1.02,'#ff4a78','#fff6f8',rz=6);lolly(1.26,0,.36,.27,.86,'#38b8e8','#fff6f8',rz=-7);lolly(-.98,0,.46,.16,.52,'#ffc830','#fff6f8',rz=-8);lolly(.96,0,.48,.15,.42,'#78d048','#fff6f8',rz=9)
        for s in(-1,1):
            p=[(s*.68,0,.4),(s*.68,.42,.4),(s*.68,.6,.4),(s*.74,.72,.4),(s*.84,.72,.4),(s*.88,.62,.4)]
            tube(p,.04,'glaze','#fffafa',10,sm=5);q=np.array(p)
            for k in range(8):
                y=.05+k*.075;tor(s*.68,y,.4,.032,.018,'glaze','#e8304a',n=12,m=5,rz=25)
            tor(s*.79,.725,.4,.032,.018,'glaze','#e8304a',n=12,m=5,rz=90)
        for i in range(15):
            x=[-1.45,-1.1,-.8,-.5,.5,.78,1.08,1.42][i%8]+R.uniform(-.06,.06);z=.3+.22*R.random()+.04*(i>7);lathe(x,0,z,[(0,0),(.07,0),(.072,.02),(.05,.08),(.025,.1),(0,.105)],'jelly' if i%2 else 'glaze',['#ff5a5a','#ffb030','#58c850','#5a9af8','#c868f0'][i%5],12)
        with T(0,0,.32):ext(0,.012,0,[(.5*cos(a)*(1+.1*sin(a*3)),.17*sin(a)*(1+.12*sin(a*5))) for a in [tau*i/26 for i in range(26)]],.02,'glaze','#ff9ad0',rx=-90)
        sign('SWEET CAVE',0,2.12,.2,.86,.2,.1,'#fff0f6','#d8307a',rx=-14,fam='paint')

def scoop(x,y,z,r,col,fam='cream',seed=0,sy=.95,sz=1):
    blob(x,y,z,r,fam,col,sy=sy,sz=sz,amp=.07,f=3,n=26,seed=seed)
    for i in range(16):a=tau*i/16;blob(x+sin(a)*r*.93,y-r*.42+.02*sin(i*3),z+cos(a)*r*.93*sz,r*.2,fam,col,amp=.25,f=4,n=8,seed=i)
def whip(x,y,z,r,h,col='#fffaf2',k=7):
    """a piped swirl"""
    pr=[(0,0)]
    for i in range(k):t=i/k;pr+=[(r*(1-t)**.8,h*(t+.35/k)),(r*(1-t)**.8*.86,h*(t+.95/k))]
    with T(x,y,z):grid(lambda u,v:(lambda t,a:(lambda q:(q*sin(a),h*t+h*.10*(u-.5)*(1-t),q*cos(a)))(r*(1-t)**.75*(1+.1*sin(t*k*tau+a*1)+.07*sin(a*6+t*9))+.004))(v,tau*u),30,22,'cream',col)
def L_icecream():
    # a sundae so tall the wafers need planning permission
    PK='#f88ab0';MI='#8ae0b8';VA='#fff0c8';FU='#5a2a16'
    with T(0,0,-.06,sz=.78):
        lathe(0,0,0,[(0,0),(.52,0),(.54,.03),(.46,.07),(.16,.13),(.1,.2),(.12,.26),(.1,.32)],'gloss','#bfe8f4',40);lathe(0,.31,0,[(.1,0),(.36,.08),(.56,.26),(.66,.52)],'cream',PK,44)
        for y0,y1,r0,r1,c in((.39,.56,.36,.545,PK),(.56,.72,.545,.63,VA),(.72,.9,.63,.69,'#7a3a20')):lathe(0,y0,0,[(r0+.01,0),(r1+.01,y1-y0)],'cream',c,44)
        lathe(0,.31,0,[(.11,0),(.4,.08),(.6,.26),(.7,.52),(.74,.62),(.78,.64),(.76,.66),(.7,.62)],'glass','#e8f8ff',44);tor(0,.95,0,.75,.028,'gloss','#d8f4fc',n=44,m=8)
        for i in range(12):a=tau*i/12;sph(sin(a)*.71,.8,cos(a)*.71,.045,'glaze',['#e8304a','#f05a6a'][i%2],n=9)
        scoop(-.36,1.12,.14,.4,PK,seed=1);scoop(.38,1.12,.12,.4,MI,seed=2);scoop(0,1.12,-.34,.38,'#8a4e30',seed=4);scoop(0,1.56,.02,.42,VA,seed=3)
        cap(0,1.56,.02,.42,1.15,.42,9,FU,sy=.95,off=.06,nu=60);cap(-.36,1.12,.14,.4,.9,.3,7,'#d8284a',off=.06,seed=2)
        for i in range(18):a=i*2.4;t=.4+.8*((i+.5)/18);tube([(.38+.415*sin(t)*sin(a),1.12+.4*cos(t),.12+.415*sin(t)*cos(a)),(.38+.415*sin(t+.12)*sin(a+.1),1.12+.4*cos(t+.12),.12+.415*sin(t+.12)*cos(a+.1))],.014,'glaze',FU,5)
        for i in range(34):
            a=i*2.39996;t=.25+.95*((i+.5)/34)**.6
            with T(.45*sin(t)*sin(a),1.56+.43*cos(t),.02+.45*sin(t)*cos(a),i*57,40):cyl(0,0,0,.012,.05,'glaze',['#ff5a8a','#ffe048','#58c8f8','#7ae068','#ffffff'][i%5],n=5)
        whip(0,1.86,.02,.26,.3)
        sph(0,2.2,.02,.125,'glaze','#d81838',n=22);tube([(0,2.3,.02),(.03,2.42,.02),(.12,2.48,.0)],.012,'leaf','#5a7a28',6,sm=3)
    # wafers
    for x,rz,y in((.42,-20,1.45),(.55,-30,1.4)):
        with T(x,y,-.18,0,-6,rz):cyl(0,0,0,.058,.86,'bread','#dca050',n=18);tube([(.06*sin(t*20),.86*t,.06*cos(t*20)) for t in [i/60 for i in range(61)]],.011,'bread','#8a5228',5);cyl(0,.85,0,.04,.015,'glaze',FU,n=12)
    with T(-.42,1.5,-.2,8,-8,20):
        fan=[(0,0)]+[(.72*sin(math.radians(q)),.72*cos(math.radians(q))+(.03 if k%2 else 0)) for k,q in enumerate(range(-34,35,4))];ext(0,0,0,fan[::-1],.05,'bread','#e8b060',.01,back=True)
        for q in range(-28,29,8):box(.36*sin(math.radians(q)),.36*cos(math.radians(q))-.3+.02,.028,.014,.6,.012,'bread','#b87838',.003,rz=-q)
        for q in(.3,.45,.6):tube([(q*sin(math.radians(k)),q*cos(math.radians(k)),.028) for k in range(-32,33,8)],.007,'bread','#b87838',5)
    # drips and puddle
    for i,(a,l,c) in enumerate(((.25,.34,PK),(-.5,.5,PK),(.75,.3,MI),(-.95,.26,PK),(1.15,.42,MI),(-.1,.22,FU))):
        x,z=sin(a)*.775,-.06+cos(a)*.775*.78;tube([(x*.94,1.0,(z+.06)*.94-.06),(x*1.01,.97,z),(x*.99,.9-l*.4,z*.97),(x*.95,.92-l,z*.9)],[.03,.032,.028,.045],'glaze',c,8,sm=3)
    ext(-.45,.012,.3,[(.34*cos(a)*(1+.18*sin(a*3)),.2*sin(a)*(1+.16*sin(a*4))) for a in [tau*i/26 for i in range(26)]],.022,'glaze',PK,rx=-90)
    # a dropped cone, tubs of toppings, ladder
    with T(-.98,0,.24,20):
        with T(0,.17,.0,rz=106):lathe(0,0,0,[(0,0),(.16,.42),(.17,.44)],'bread','#dca050',18);[tube([(sin(a+.9*t)*.163*t,.43*t,cos(a+.9*t)*.163*t) for t in(.1,.4,.7,1)],.007,'bread','#a86a30',4) for a in [k*tau/8 for k in range(8)]]
        scoop(-.5,.15,0,.19,'#b48af0',seed=6,sy=.8)
    for x,z,c,t in((1.0,.26,'#58c0f0','NUTS'),(.74,.44,'#f8c840','')):
        with T(x,0,z):
            lathe(0,0,0,[(0,0),(.14,0),(.17,.26),(.16,.26),(.15,.2),(0,.2)],'card',c,22);[blob(.09*sin(i*2.4),.23+.02*(i%3),.09*cos(i*2.4),.035,'food' if t else 'glaze','#b87838' if t else ['#ff5a8a','#58c8f8','#7ae068'][i%3],n=8,seed=i) for i in range(10)]
            if t:txt(t,0,.1,.162,.052,'paint','#ffffff',.012)
    with T(.98,0,-.02,0,-6,16):
        for s in(-1,1):box(s*.13,0,0,.035,1.25,.035,'oak',TN,.006)
        for k in range(6):cyl(-.13,.14+k*.2,0,.014,.26,'oak',TN,rz=-90,n=8)
    with T(-1.02,0,-.2):cyl(0,0,0,.2,.52,'gloss','#f8f0e4',n=28);cyl(0,.52,0,.21,.05,'gloss',PK,n=28);txt('ICE',0,.2,.195,.09,'paint','#d83a6a',.014)

def L_diner3():
    # the sign that made every lorry stop
    TE='#1f9aa0';RE='#d8342c'
    lathe(-.2,0,-.2,[(.5,0),(.5,.1),(.44,.16),(0,.17)],'stone','#b8b0a4',30)
    for s in(-1,1):cyl(-.2+s*.16,.1,-.24,.055,1.9,'steel',ST,n=16);cyl(-.2+s*.16,.16,-.24,.09,.06,'chrome',CH,n=16)
    # great swooping arrow
    up=[(-1.05,2.1),(-.5,2.27),(.1,2.33),(.6,2.24),(.92,1.98),(1.0,1.5)];dn=[(-1.05,1.86),(-.5,2.02),(.08,2.07),(.46,1.98),(.68,1.78),(.72,1.5)]
    def cr(p,k=4):
        q=[];m=len(p)
        for i in range(m-1):
            a,b,c,d=[np.array(p[max(0,min(m-1,i+o))]) for o in(-1,0,1,2)]
            for t in [h/k for h in range(k)]:q.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
        return q+[tuple(p[-1])]
    ar=cr(up)+[(1.2,1.5),(.86,1.1),(.52,1.5)]+cr(dn)[::-1]
    ext(-.05,0,-.13,ar,.16,'paint','#f8c030',.03,back=True)
    pts=[]
    for a,b in zip(ar,ar[1:]+ar[:1]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);n=1 if L<.17 else round(L/.115)
        for i in range(n):t=i/n;pts.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    c=(-.02,1.85);bulbs([(-.05+x,y,-.045) for x,y in pts],.034,('#fff2c0','#ffb840'))
    txt('EAT HERE',-.02,2.135,-.045,.125,'paint',RE,.03)
    # main panel
    ext(-.28,1.2,-.05,rrect(1.36,.72,.16),.18,'paint',TE,.03,back=True);ext(-.28,1.2,.045,rrect(1.24,.6,.12),.02,'paint','#146a78',.006)
    tube([(p[0]-.28,p[1]+1.2,.065) for p in rrect(1.27,.63,.13)],.018,'emit','#ff5a90',7,closed=True)
    txt('PIE',-.28,1.02,.06,.38,'emit','#ff6a30',.05);txt('PIE',-.265,1.005,.045,.4,'paint','#0c4650',.03)
    ext(-.28,.68,-.06,rrect(1.0,.24,.08),.12,'paint','#fff2dc',.02,back=True);txt('24 HOURS, 1 STOOL',-.28,.655,.005,.058,'paint','#2a4a58',.012,'crumb-bold')
    # star on a spring
    with T(-.98,2.12,-.06,rz=12):
        ext(0,0,0,reg(5,.27,90,.12),.12,'paint',RE,.03,back=True);[tube([(0,0,.07),(p[0]*.82,p[1]*.82,.075)],.016,'emit','#ffe07a',6) for p in reg(5,.27,90)];sph(0,0,.07,.05,'emit','#fff0b0',n=10)
    # pie slice below the panel
    # petrol pump with a globe
    with T(.92,0,.02,-10):
        box(0,0,0,.52,.1,.42,'stone','#b8b0a4',.02);box(0,.1,0,.42,.98,.32,'gloss',RE,.09);box(0,.13,.0,.45,.1,.35,'chrome',CH,.02);box(0,.62,.0,.45,.04,.35,'chrome',CH,.015);cyl(0,1.06,0,.09,.08,'chrome',CH,n=18);sph(0,1.29,0,.18,'emit','#fff0c0',n=20);ext(0,1.29,.165,reg(20,.1),.03,'paint',RE);txt('GAS',0,1.265,.185,.05,'paint','#ffffff',.01)
        cyl(0,.84,.14,.135,.04,'chrome',CH,rx=90,n=28);cyl(0,.84,.17,.115,.016,'paper','#fffaf0',rx=90,n=26);box(.02,.84,.19,.012,.09,.006,'paint',RE,.002,rz=-50);[box(sin(a)*.09,.84+cos(a)*.09-.01,.188,.01,.02,.006,'paint','#2a2630',.002,rz=-math.degrees(a)) for a in [k*tau/8 for k in range(8)]]
        box(0,.36,.155,.26,.16,.03,'paint','#fff2dc',.01);txt('GRAVY',0,.42,.172,.038,'paint',RE,.01)
        tube([(.21,.72,.06),(.33,.7,.1),(.36,.35,.16),(.3,.12,.22),(.22,.2,.3),(.25,.5,.22)],.022,'rubber','#22242c',8,sm=5);box(.25,.5,.2,.05,.16,.07,'chrome',CH,.015);tube([(.25,.64,.2),(.25,.72,.24),(.25,.68,.32)],.014,'chrome',CH,7,sm=3)
    # tyres, cactus, pie, cone
    for i in range(3):tor(-1.05+.02*i,.075+i*.14,.12,.17,.075,'rubber',['#2a2a30','#34343c'][i%2],n=26,m=9)
    with T(-1.05,.42,.12):lathe(0,0,0,[(.1,0),(.14,.04),(0,.05)],'moss','#6a7a3a',14);[leaf(0,.02,0,.28,.13,k*60,-60,'#5a9a40') for k in range(6)];[blob(.11*sin(k*2.1),.22+.05*(k%2),.1*cos(k*2.1),.055,'fabric',['#ff8ab0','#ffd048','#ffffff'][k],amp=.2,f=5,n=10,seed=k) for k in range(3)]
    with T(-.2,.17,.12):
        lathe(0,0,0,[(0,0),(.16,0),(.22,.07),(.23,.075),(.2,.08)],'steel',ST,26);sph(0,.07,0,.2,'bread','#dc9a48',sy=.55,n=24);[box(0,.15+.028*(1-abs(k)),k*.07,.3-.06*abs(k),.02,.03,'bread','#f0c070',.008,ry=0) for k in(-1,0,1)];[tor(.2*sin(k*tau/14),.075,.2*cos(k*tau/14),.02,.016,'bread','#f0c070',n=8,m=5) for k in range(14)]
        for k in range(2):tube([(-.05+k*.1+.03*sin(t*6),.22+t*.24,0) for t in [i/8 for i in range(9)]],[.008,.018,.004],'snow','#ffffff',6)
    for x,z in((-.62,.36),(.42,.42)):
        with T(x,0,z):box(0,0,0,.2,.025,.2,'paint','#e86a20',.01);cyl(0,.02,0,.075,.3,'paint','#f07828',r2=.02,n=16);cyl(0,.13,0,.058,.06,'paint','#ffffff',r2=.045,n=16)

def heap(x,y,z,r,h,col,fam='food',seed=0,n=22):
    lathe(x,y,z,[(r,0),(r*.86,h*.18),(r*.45,h*.66),(r*.16,h*.94),(0,h)],fam,col,n,hard=181,wob=.05)
def sack(x,y,z,r,h,col,spice,ry=0,seed=0):
    with T(x,y,z,ry):
        lathe(0,0,0,[(0,0),(r*.8,0),(r,h*.15),(r*1.04,h*.5),(r*.92,h*.85)],'fabric',col,26,hard=60,wob=.06);tube([(sin(a)*r*.93*(1+.05*sin(a*5+seed)),h*.88+.015*sin(a*4+seed),cos(a)*r*.93*(1+.05*sin(a*5+seed))) for a in [tau*i/26 for i in range(26)]],r*.16,'fabric',col,8,closed=True);heap(0,h*.84,0,r*.86,r*.75,spice)
def L_spice():
    # the scale that once weighed a prince in pepper
    box(0,0,-.08,1.5,.14,.62,'walnut',DW,.03);box(0,.14,-.08,1.3,.08,.5,'walnut','#74452a',.02);[sph(sx*.62,.02,sz*.2-.05,.06,'brass',BR,n=12) for sx in(-1,1) for sz in(-1,1.4)]
    lathe(0,.22,-.08,[(.28,0),(.26,.05),(.12,.12),(.07,.22),(.1,.3),(.06,.38),(.05,.9),(.09,.96),(.05,1.04),(.045,1.5),(.1,1.56),(.1,1.62),(.04,1.7)],'brass',BR,28);[tor(0,.6+k*.1,-.08,.056,.012,'brass','#f0c858',n=20,m=6) for k in range(4)]
    with T(0,2.0,-.08):
        for s in(-1,1):tube([(s*.05,.0,0),(s*.16,.13,0),(s*.05,.2,0),(s*.1,.32,0)],[.03,.03,.022,.006],'brass',BR,8,sm=5)
        sph(0,.02,0,.1,'brass','#f0c858',n=20);sph(0,.32,0,.045,'glaze',RD,n=12)
    tilt=9
    with T(0,1.86,.04,rz=tilt):
        ext(0,0,0,[(-1.02,-.03),(-.5,-.06),(-.12,-.1),(.12,-.1),(.5,-.06),(1.02,-.03),(1.02,.03),(.5,.08),(.16,.15),(0,.18),(-.16,.15),(-.5,.08),(-1.02,.03)],.07,'brass',BR,.015,back=True)
        cyl(0,.02,.03,.09,.05,'brass','#f0c858',rx=90,n=24);sph(0,.02,.09,.035,'glaze',RD,n=10);[tor(s*1.03,-.0,0,.06,.018,'brass',BR,rx=90,n=18,m=7) for s in(-1,1)];[ext(s*.5,0,.035,reg(8,.05,90,.03),.015,'brass','#ffe080') for s in(-1,1)]
    ends=[]
    for s in(-1,1):
        a=math.radians(tilt);x=s*1.03*cos(a);y=1.86+s*1.03*sin(a);py=y-.92
        for k in range(3):
            q=k*tau/3+.5;p0=np.array([x,y-.05,.04]);p1=np.array([x+sin(q)*.42,py+.06,.04+cos(q)*.34]);n=13
            for i in range(n):
                c=p0+(p1-p0)*(i+.5)/n;dv=(p1-p0)/n*.62;w=np.cross(dv,[0,0,1] if i%2 else [1,0,.2]);w=w/np.linalg.norm(w)*.013;tube([c-dv,c-dv*.4+w,c+dv*.4+w,c+dv,c+dv*.4-w,c-dv*.4-w],.0055,'brass',BR,4,closed=True)
        with T(x,py,.04,sz=.82):
            lathe(0,-.06,0,[(0,0),(.2,.015),(.38,.08),(.45,.15),(.455,.165),(.44,.165),(.36,.1),(0,.05)],'brass',BR,36)
            if s<0:
                heap(0,.04,0,.38,.36,'#e8a018',seed=1);heap(-.2,.05,.16,.2,.17,'#d84a1c');heap(.2,.05,.14,.2,.18,'#b82a1c')
                [sph(.3*sin(k*2.4),.1,.3*cos(k*2.4),.02,'food','#3a2418',n=6) for k in range(9)]
            else:
                heap(0,.04,0,.34,.22,'#5aa038')
                with T(.02,.2,.04):# a plush mouse adds its opinion
                    sph(0,.13,0,.15,'fabric','#c8c4d4',sy=1.05,n=18);sph(0,.35,.04,.12,'fabric','#c8c4d4',n=18);[(sph(k*.11,.46,.02,.075,'fabric','#c8c4d4',sz=.4,n=14),sph(k*.11,.46,.045,.052,'fabric','#ffb0c0',sz=.35,n=12)) for k in(-1,1)];eyes(0,.37,.14,.11,.45);sph(0,.335,.165,.022,'fabric','#ff7a98',n=8);sph(0,.12,.07,.11,'fabric','#f4f0f8',n=12);tube([(0,.05,-.12),(.2,.05,-.1),(.3,.12,0),(.36,.05,.08)],.013,'fabric','#ffb0c0',6,sm=4);[sph(k*.08,.02,.13,.045,'fabric','#c8c4d4',sz=1.4,n=10) for k in(-1,1)]
    # sacks
    for i,(x,z,r,c) in enumerate(((-1.12,-.1,.27,'#d8401c'),(-.72,.24,.23,'#f0b018'),(1.1,-.12,.28,'#6aa83c'),(.74,.24,.23,'#8a4a24'))):sack(x,0,z,r,.44+.08*(i%2==0),['#d8b888','#c8a470'][i%2],c,seed=i)
    for x,z,t in((-.72,.5,'HOT'),(.74,.5,'WARM')):sign(t,x,.2,z-.01,.24,.13,.065,'#fff4dc','#5e2418',rx=-8,fam='paper')
    for i in range(3):cyl(-1.34,.05+i*.05*(i>1),.28+.07*(i%2),.032,.36,'bark','#a86a3a',rz=-84,ry=14,n=9)
    for x,z,k in((-.3,.42,0),(.32,.44,1),(1.2,.36,2)):ext(x,.02,z,reg(8,.085,90,.03),.03,'oak','#7a4426',rx=-90,rz=k*20);sph(x,.045,z,.02,'gloss','#c88a48',n=6)
    with T(.0,.22,.24):lathe(0,0,0,[(0,0),(.1,0),(.14,.1),(.15,.12),(.12,.12),(0,.06)],'marble','#f2ece0',22);tube([(.02,.08,0),(.13,.3,.02)],[.035,.022],'marble','#f2ece0',10);sph(.13,.31,.02,.03,'marble','#f2ece0',n=10);heap(0,.08,0,.1,.05,'#f0b018')
    for i,(x,h) in enumerate(((-.5,.1),(-.38,.13),(.36,.16),(.5,.11))):cyl(x,.22,.02,.045,h,'brass',BR,n=16);cyl(x,.22+h,.02,.014,.03,'brass',BR,n=10);sph(x,.26+h,.02,.022,'brass',BR,n=8)

def L_larder():
    # forty little doors, and somebody home behind most of them
    W=2.2;H=2.24;CO=['#7a8a62','#a8553e','#c8a04a','#5a7a88','#8a6a9a'];DK='#2c1a16'
    box(0,0,-.08,W+.16,.14,.62,'walnut',DW,.03);box(0,.14,-.12,W,H-.2,.44,'walnut','#4a2c1c',.02);box(0,H-.08,-.08,W+.2,.08,.62,'walnut',DW,.025);box(0,H,-.1,W+.06,.06,.54,'walnut','#74452a',.02)
    for s in(-1,1):cyl(s*(W/2-.02),.14,.13,.04,H-.22,'walnut','#74452a',n=14)
    nx,ny=5,5;cw=(W-.1)/nx;chh=(H-.3)/ny
    ajar=(3,2);k=0
    for j in range(ny):
        for i in range(nx):
            x=-W/2+.05+cw*(i+.5);y=.18+chh*j;w=cw-.05;h=chh-.045;kind=(i*3+j*5+i*j)%4;z=.115;col=CO[(i*2+j*3)%5]
            if (i,j)==ajar:
                box(x,y,.1,w,h,.012,'paint','#140c10',.002);ext(x,y+h/2,.104,rrect(w*.8,h*.8,.08),.008,'emit','#5a2c08')
                # the face in the ajar cupboard and a paw on the sill
                sph(x-.04,y+.16,.06,.125,'fabric','#8a5aa8',n=18);[sph(x-.04+q*.09,y+.27,.07,.045,'fabric','#8a5aa8',n=10) for q in(-1,1)];eyes(x-.04,y+.18,.165,.17,.3);sph(x-.04,y+.14,.185,.02,'gloss','#ffb0c0',n=8);[sph(x-.04+q*.1,y+.03,.15,.045,'fabric','#a878c8',sz=1.2,n=10) for q in(-1,1)]
                with T(x+w/2,y,.13,-68):box(w/2,0,.0,w,h,.035,'paint',col,.01,ry=0);ext(w/2,h/2,.02,rrect(w*.7,h*.66,.03),.02,'paint','#d8b45a',.008)
                continue
            r=w*.27;cx,cy=0,h*.55
            hole={0:[(r*cos(tau*q/18),r*.86*sin(tau*q/18)) for q in range(14)],1:[(px,py-r*.9) for px,py in arch(r*1.9,r*1.8,8)],2:[(r*.075*16*sin(t)**3*.85,r*.07*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))) for t in [tau*q/18 for q in range(18)]],3:rrect(r*2.1,r*1.5,r*.5,3)}[kind]
            if (i+j*2)%7==3:
                ext(x,y+h/2,z,rrect(w,h,.02),.035,'paint',col,.008);ext(x,y+h/2,z+.02,rrect(w*.74,h*.7,.03),.02,'paint','#f0dcb0',.008);txt(['TEA','JAM','OATS','BUNS','SALT'][(i+j)%5],x,y+h*.45,z+.032,.05,'paint','#5e3018',.01)
            else:
                box(x,y+h*.2,z-.03,w*.8,h*.72,.012,'paint','#120a12',.002)
                ext(x,y+cy,z,[(px,py+h/2-cy) for px,py in rrect(w,h,.02)],.035,'paint',col,.008,holes=[hole]);tube([(x+px*1.04,y+cy+py*1.04,z+.02) for px,py in hole],.011,'paint','#f0dcb0',4,closed=True)
                e=R.choice([.034,.04,.046]);c=['#ffe45a','#a8f06a','#ffb040','#8ae8f0'][k%4];dy=[0,.012,-.012][k%3];dx=[.012,-.015,0][k%3];rr=[0,14,-12,0][k%4]
                with T(x+dx,y+cy+dy,z-.012,rz=rr):
                    for q in(-1,1):sph(q*e*1.35,0,0,e,'emit',c,sy=1.05 if k%5 else .5,sz=.5,n=10);sph(q*e*1.35+e*.2,-.002,e*.42,e*.42,'gloss','#120a12',sy=1.25,sz=.5,n=8)
                k+=1
            sph(x+w*.36*(1 if (i+j)%2 else -1),y+h*.16,z+.035,.02,'brass',BR,n=8);[box(x-w*.47*(1 if (i+j)%2 else -1),y+h*q,z+.016,.03,.035,.012,'brass',BR,.003) for q in(.75,)]
    # ladder and things on top
    with T(-.78,0,.44,0,-9,2):
        for s in(-1,1):box(s*.17,0,0,.045,2.2,.045,'oak',TN,.01)
        for q in range(8):cyl(-.17,.2+q*.26,0,.017,.34,'oak','#c89050',rz=-90,n=9)
    y=H+.06
    lathe(.3,y,-.08,[(0,0),(.1,0),(.13,.06),(.1,.14),(.06,.17),(0,.18)],'clay','#c8643c',18);cyl(.62,y,-.08,.08,.14,'syrup','#d8482c',n=16);cyl(.62,y+.14,-.08,.082,.03,'fabric','#fff4dc',n=16);cyl(.84,y,-.08,.07,.12,'syrup','#e8a020',n=16);cyl(.84,y+.12,-.08,.072,.03,'fabric','#6a8ab8',n=16)
    with T(-.15,y,-.06):cyl(0,0,0,.09,.025,'brass',BR,n=18);cyl(0,.02,0,.055,.13,'emit','#ffc860',n=14);[tube([(.07*sin(a),.02,.07*cos(a)),(.07*sin(a),.16,.07*cos(a))],.008,'brass',BR,5) for a in(0,1.57,3.14,4.71)];lathe(0,.15,0,[(.09,0),(.05,.04),(0,.05)],'brass',BR,16)
    sack(1.3,0,.12,.2,.34,'#d8b888','#f0dca8');[tube([(1.28,.0+.03,.42),(1.42,.03,.4)],.02,'bread','#dca050',7)];tor(-1.32,.05,.3,.11,.05,'bread','#e0a050',n=20,m=9);sph(-1.3,.07,.05,.075,'glaze',RD,n=12)

def pump(x,y,z,r,col,sy=.78,ribs=10,n=60,m=14,sz=1,stem=True,ry=0,fam='food'):
    """a ribbed pumpkin, y is its middle"""
    def f(u,v):
        a=tau*u+pi;t=.05+(pi-.1)*v;c=cos(t);q=(sin(t)**.82)*(1-.10*(1-abs(sin(a*ribs/2))**.55)*sin(t)**.4);return(r*q*sin(a),r*sy*(c-.22*math.copysign(1,c)*max(0,1-sin(t)*2.2)**1.5),r*q*cos(a)*sz)
    with T(x,y,z,ry):
        grid(f,n,m,fam,col,flip=True)
        if stem:tube([(0,r*sy*.7,0),(0,r*sy*.95,0),(r*.06,r*sy*1.2,0),(r*.2,r*sy*1.32,.03*r)],[r*.15,r*.09,r*.075,r*.085],'leaf','#6a8a3a',8,sm=3)
def L_pumpkin():
    # midnight's favourite taxi, still warm inside
    with T(0,0,-.1,s=.93):
        OR='#f07a18';VG='#4a8a34'
        pump(0,1.16,-.08,.92,OR,.86,12,96,20,sz=.72,stem=False)
        tube([(0,1.78,-.08),(0,2.0,-.08),(.06,2.16,-.08),(.2,2.26,-.05),(.34,2.22,0)],[.17,.1,.08,.075,.03],'leaf','#5a7a30',10,sm=4);lathe(0,1.8,-.08,[(.24,0),(.16,.07),(.1,.1)],'leaf','#5a7a30',12)
        def on(a,t,poly,d=.0,g='#ffa81c'):
            # lay a carved shape on the pumpkin's own skin
            P=lambda a,t:np.array([.92*sin(t)**.82*sin(a)*.97,.92*.86*cos(t),.92*sin(t)**.82*cos(a)*.72*.97]);p=P(a,t);n=np.cross(P(a+.05,t)-P(a-.05,t),P(a,t-.05)-P(a,t+.05));n/=np.linalg.norm(n);ry=math.degrees(math.atan2(n[0],n[2]));rx=-math.degrees(math.asin(n[1]))
            with T(p[0]+n[0]*d,p[1]+1.16+n[1]*d,p[2]-.08+n[2]*d,ry,rx):ext(0,0,-.03,[(x*1.2,y*1.2) for x,y in poly],.12,'food','#ffd890',.02);ext(0,0,0,poly,.1,'emit',g,.005)
        for s in(-1,1):
            on(s*.62,1.16,[(-.15,-.1),(.15,-.1),(s*-.05,.15)],.02)
            for k,(a,t) in enumerate(((.66,1.84),(.92,1.74),(1.18,1.6))):on(s*a,t,[(-.1,-.07+.02*k),(.02,-.03),(.1,-.09+.02*k),(.1,.07),(-.02,.03),(-.1,.08)],.02)
        # round-topped door ajar with a grin beside it
        ext(0,.62,.5,arch(.52,.78),.16,'food','#ffd08a',.02);ext(0,.65,.53,arch(.42,.68),.14,'emit','#ffa020',.005)
        with T(-.21,.65,.6,-64):ext(.21,0,.0,arch(.42,.68),.05,'food','#d86410',.015,back=True);ext(.21,.4,.03,[(.1*cos(a),.1*sin(a)) for a in [tau*i/14 for i in range(14)]],.01,'emit','#ffd060');sph(.35,.3,.04,.03,'gold',GO,n=10);[box(.05,q,.03,.16,.03,.012,'gold',GO,.004) for q in(.1,.52)]
        # the frame and four wheels with curls
        for s in(-1,1):
            tube([(s*1.02,.36,.3),(s*.6,.42,.42),(0,.38,.46),(-s*.0,.38,.46)],.035,'gold',GO,9,sm=4)
            for z in(.42,-.46):
                with T(s*.86,.42,z,s*6):
                    tor(0,0,0,.36,.04,'gold',GO,rx=90,n=34,m=8);tor(0,0,0,.315,.018,'leaf',VG,rx=90,n=30,m=6);cyl(0,0,-.05,.085,.11,'gold','#ffd868',rx=90,n=18);sph(0,0,.07,.05,'glaze','#d8421a',n=12)
                    for k in range(8):a=k*tau/8;tube([(0,0,0),(cos(a+.25)*.17,sin(a+.25)*.17,0),(cos(a)*.33,sin(a)*.33,0)],.018,'gold',GO,6,sm=3)
            tube([(s*.86,.42,.42),(s*.86,.42,-.46)],.035,'gold',GO,8)
        # vines
        for s,q in((-1,0),(1,1)):
            p=[(s*(.1+.09*i),2.02-.028*i*i*.7+.04*sin(i*2),.12+.05*i-.006*i*i) for i in range(8)]
            p=[(x,min(y,1.16+.79*math.sqrt(max(0,1-(x/.93)**2))+.05),z) for x,y,z in p];tube(p,[.03,.024,.014],'leaf',VG,7,sm=3)
            for i in range(1,8):[leaf(*p[i],.24,.2,s*30+k*120+i*31,-24,['#5a9a3a','#6ab04a'][(i+k)%2]) for k in(0,1)]
            c=[(p[-1][0]+s*(.05+.09*sin(t))*1,p[-1][1]-t*.05,p[-1][2]+.07*cos(t)-.05) for t in [k*.5 for k in range(16)]];tube(c,.011,'leaf','#6ab04a',5,sm=2)
        # driver's box with a lantern on a crook
        box(1.12,.62,.0,.46,.06,.46,'oak',WD,.02);box(1.12,.68,.0,.42,.09,.4,'velvet','#8a2a6a',.04);box(1.31,.72,0,.06,.3,.42,'velvet','#8a2a6a',.03);box(1.12,.3,0,.06,.34,.3,'gold',GO,.02) 
        tube([(1.34,.6,.24),(1.4,1.3,.24),(1.36,1.72,.24),(1.2,1.86,.24),(1.06,1.76,.24),(1.06,1.66,.24)],.024,'iron',IR,8,sm=5)
        with T(1.06,1.34,.24):cyl(0,0,0,.1,.03,'iron',IR,n=6);cyl(0,.03,0,.062,.18,'emit','#ffc040',n=12);[tube([(.085*sin(a),.02,.085*cos(a)),(.085*sin(a),.22,.085*cos(a))],.009,'iron',IR,5) for a in [k*tau/6 for k in range(6)]];lathe(0,.21,0,[(.12,0),(.07,.06),(.02,.09),(0,.1)],'iron',IR,6);tor(0,.32,0,.025,.007,'iron',IR,rx=90,n=10,m=5)
        # steps, pumpkin luggage, plush bat on top
        for i in range(2):box(.02,.0+.17*i,.62-.1*i,.5-.06*i,.17,.18,'oak',[WD,'#b87840'][i],.02)
        pump(-1.2,.17,.3,.22,'#f08c28',.76,8,34,8);pump(-1.14,.44,.28,.14,'#f8c850',.7,8,26,7,ry=30);pump(-.92,.1,.52,.13,'#d85a18',.72,8,26,7)
        with T(-.42,2.0,.0,10):
            sph(0,0,0,.1,'fabric','#5a4a7a',n=14);[ext(k*.045,.07,0,[(-.03,0),(.03,0),(k*.01,.08)],.02,'fabric','#5a4a7a') for k in(-1,1)];eyes(0,.02,.09,.075,.5);[ext(k*.07,-.02,-.02,[(0,.04),(k*.1,.1),(k*.24,.06),(k*.2,-.02),(k*.15,0),(k*.1,-.05),(k*.05,-.01),(0,-.05)],.02,'fabric','#4a3a68',back=True) for k in(-1,1)]

def candle(x,y,z,r,h,col='#f8f0dc',fl=True):
    cyl(x,y,z,r,h,'cream',col,n=14,b=r*.3)
    for k in range(3):a=k*2.1+x*9;l=h*(.2+.2*abs(sin(a)));tube([(x+sin(a)*r,y+h-.005,z+cos(a)*r),(x+sin(a)*r*1.04,y+h-l,z+cos(a)*r*1.04)],[r*.22,r*.3],'cream',col,5)
    if fl:flame(x,y+h-.005,z,r*3.0 if r<.05 else r*2.2,('#ff8a18','#ffe070'))
def L_vampire():
    # the Count's pipe organ plays only candles, and the fountain runs with tomato juice
    SS='#6a6078';SL='#8a7f9a';ST2='#4e4660'
    box(0,0,-.2,2.7,.16,.7,'stone',ST2,.03);box(0,.16,-.24,2.4,.12,.56,'stone',SS,.03)
    # window wall
    def og(w,h,n=10):
        r=w;a1=math.acos(.5);p=[(-w/2,0),(w/2,0)];h0=h-w*sin(a1);p+=[(-w/2+w*cos(t),h0+w*sin(t)) for t in [a1*i/n for i in range(n+1)]];p+=[(w/2-w*cos(t),h0+w*sin(t)) for t in [a1*(n-i)/n for i in range(1,n+1)]];return p
    ext(0,.28,-.38,og(1.7,2.12),.24,'stone',SS,.03,holes=[[(p[0]*.8,p[1]*.86+.14) for p in og(1.7,2.12)]]);ext(0,.42,-.45,[(p[0]*.82,p[1]*.85) for p in og(1.7,2.12)],.03,'paint','#1c1228',.004)
    for s in(-1,1):
        lathe(s*.96,.28,-.32,[(.14,0),(.14,.06),(.09,.1),(.09,1.5),(.14,1.58),(.14,1.64),(.1,1.66),(0,2.1)],'stone',SL,8);[lathe(s*.96+.0,y,-.32,[(.105,0),(.125,.03),(.105,.06)],'stone',SS,12) for y in(.7,1.2)]
    C=['#e02a4a','#8a2ad8','#e02a4a','#3a5ae8'];cy=1.52
    tor(0,cy,-.34,.6,.05,'stone',SL,rx=90,n=48,m=8);cyl(0,cy,-.4,.58,.03,'emit','#4a1048',rx=90,n=40)
    for i in range(12):
        a=tau*i/12
        with T(0,cy,-.36,rz=math.degrees(a)):
            ext(0,.17,0,[(-.03,0),(.03,0),(.085,.19),(.06,.29),(0,.33),(-.06,.29),(-.085,.19)],.03,'emit',C[i%4] if i%2==0 else '#ffb028',.01);tube([(-.13,.545,.015),(-.115,.38,.015),(-.04,.16,.015)],.018,'stone',SL,6,sm=3)
        sph(sin(a+tau/24)*.52,cy+cos(a+tau/24)*.52,-.345,.035,'emit','#ff6a9a',n=8)
    tor(0,cy,-.335,.16,.03,'stone',SL,rx=90,n=24,m=7);cyl(0,cy,-.36,.14,.03,'emit','#ffd040',rx=90,n=20);ext(0,cy-.01,-.32,[(0,-.05),(.06,.02),(.14,.05),(.1,-.02),(.05,-.045),(0,-.09),(-.05,-.045),(-.1,-.02),(-.14,.05),(-.06,.02)],.02,'paint','#2a1028',.004)
    # candle organ either side
    for s in(-1,1):
        box(s*1.02,.28,.0,.64,.5,.34,'walnut','#4a2230',.03);box(s*1.02,.78,.0,.7,.05,.4,'gold',GO,.015);ext(s*1.02,.53,.18,rrect(.46,.3,.04),.02,'velvet','#8a1838',.01);ext(s*1.02,.53,.2,reg(4,.09),.015,'gold',GO)
        for i in range(6):x=s*(.76+.105*i);h=.86-.115*abs(i-1.2);candle(x,.83,-.03+.05*(i%2),.045,h);tor(x,.85,-.03+.05*(i%2),.052,.014,'gold',GO,n=14,m=6)
        for i in range(5):candle(s*(.8+.11*i),.83,.14,.03,.12+.05*((i*2)%3))
    # keyboard
    box(0,.28,.02,1.1,.42,.24,'walnut','#4a2230',.03)
    # fountain
    with T(0,0,.26):
        lathe(0,0,0,[(.5,0),(.52,.05),(.44,.1),(.46,.24),(.54,.32),(.54,.36),(.48,.36),(.44,.28)],'marble','#cfc4d8',40);cyl(0,.26,0,.46,.06,'syrup','#d8281c',n=36);lathe(0,.3,0,[(.12,0),(.07,.08),(.06,.3),(.1,.36),(.26,.44),(.32,.5),(.32,.53),(.28,.53),(.24,.47)],'marble','#cfc4d8',32);cyl(0,.76,0,.28,.045,'syrup','#d8281c',n=30);lathe(0,.8,0,[(.05,0),(.04,.14),(.1,.2),(.14,.25),(.1,.25)],'marble','#cfc4d8',24)
        blob(0,1.09,0,.11,'glaze','#e83a24',amp=.06,n=16);[leaf(0,1.19,0,.1,.04,k*72,-10,'#4a8a34') for k in range(5)]
        for k in range(8):a=k*tau/8;tube([(sin(a)*.1,1.1,cos(a)*.1),(sin(a)*.18,1.14,cos(a)*.18),(sin(a)*.24,1.0,cos(a)*.24),(sin(a)*.25,.8,cos(a)*.25)],[.012,.016,.02],'syrup','#e83020',6,sm=3)
        for k in range(10):a=k*tau/10+.3;tube([(sin(a)*.3,.83,cos(a)*.3),(sin(a)*.35,.8,cos(a)*.35),(sin(a)*.38,.55,cos(a)*.38),(sin(a)*.38,.31,cos(a)*.38)],[.018,.02,.026],'syrup','#d8281c',6,sm=3)
        [tor(sin(a)*.38,.325,cos(a)*.38,.05,.01,'syrup','#ff6a5a',n=14,m=5) for a in [k*tau/10+.3 for k in range(10)]]
    for x,z in((-.72,.4),(.74,.42)):
        with T(x,0,z):lathe(0,0,0,[(0,0),(.09,0),(.02,.03),(.02,.14),(.08,.2),(.09,.3),(.08,.3),(.07,.24),(0,.24)],'gold',GO,18);cyl(0,.24,0,.07,.02,'syrup','#d8281c',n=14);tube([(.02,.24,0),(.06,.42,0)],.014,'leaf','#8ac050',6);leaf(.05,.4,0,.1,.06,30,-50,'#6ab04a')
    for x,z,r in((-1.2,.32,.09),(-1.04,.42,.07),(1.18,.36,.09)):sph(x,r*.85,z,r,'glaze','#e83a24',sy=.88,n=14);[leaf(x,r*1.6,z,.06,.025,k*72,-14,'#4a8a34') for k in range(5)]

def book(x,y,z,w,h,ry=0,rx=0,col='#6a2a4a',title=None,rz=0):
    with T(x,y,z,ry,rx,rz):
        ext(0,0,0,rrect(w*2+.04,h+.04,.02),.03,'leather',col,.006,back=True)
        for s in(-1,1):grid(lambda u,v:(s*u*w,(v-.5)*h,.02+.05*sin(min(1,u*2.4)*pi/2)*(1-.75*u)),10,3,'paper','#f8ecc8',flip=s<0);[box(s*w*.52,h*(.28-.13*k),.045,w*.6*(1 if k%3 else .7),h*.03,.008,'paint','#6a4a3a',.001,ry=s*7) for k in range(5)]
def L_witch():
    # soup that stirs itself, from a recipe nobody checked
    ID='#34303e'
    # logs and fire
    for i in range(7):a=i*tau/7;tube([(sin(a)*.16,.1,.08+cos(a)*.12),(sin(a)*.66,.06,.08+cos(a)*.44)],.06,'bark','#6a4a36',8)
    fire(0,.05,.1,.9,.4,9,.4)
    for i in range(14):a=tau*i/14;blob(sin(a)*.82,.06,.08+cos(a)*.52,.1,'stone',R.choice(['#8a8490','#76707e']),amp=.18,n=10,seed=i)
    for s in(-1,1):tube([(s*.42,.46,.3),(s*.56,.2,.36),(s*.54,0,.38)],[.07,.05,.06],'iron',ID,8,sm=3);tube([(s*.42,.46,-.14),(s*.56,.0,-.22)],[.07,.05],'iron',ID,8)
    with T(0,.3,.06,sz=.8):
        lathe(0,0,0,[(0,0),(.3,.03),(.56,.2),(.68,.46),(.64,.72),(.58,.8),(.68,.86),(.7,.9),(.66,.94),(.56,.9),(.54,.8)],'iron',ID,44,hard=70);cyl(0,.82,0,.58,.05,'syrup','#6ae02a',n=40);tor(0,.9,0,.67,.03,'iron','#4a4456',n=44,m=7)
        for i in range(22):a=i*2.4;q=.52*((i+.5)/22)**.5;sph(sin(a)*q,.875,cos(a)*q,.03+.05*abs(sin(i*1.7)),'emit' if i%4==0 else 'syrup',['#c8ff5a','#8af040'][i%2],n=10)
        for i,a in enumerate((.2,1.1,-.7,-1.4,.65)):tube([(sin(a)*.62,.94,cos(a)*.62),(sin(a)*.71,.92,cos(a)*.71),(sin(a)*.71,.78-.08*(i%3),cos(a)*.71),(sin(a)*.70,.7-.1*(i%3),cos(a)*.70)],[.04,.045,.035,.055],'syrup','#6ae02a',8,sm=3)
        for s in(-1,1):tor(s*.7,.62,0,.1,.022,'iron',ID,rx=90,rz=0,n=18,m=7)
        ext(0,.46,.675,reg(5,.15,90,.075),.04,'emit','#b8ff4a',.008,rx=6) 
    # spoon with sparks: nobody holds it
    with T(.12,1.1,.1,0,10,-22):cyl(0,-.1,0,.032,1.2,'oak',TN,n=12);sph(0,1.12,0,.07,'oak',TN,n=14)
    for i in range(16):t=i/15;a=t*tau*1.6;p=(.4+.26*cos(a),1.35+.75*t,.16+.2*sin(a));ext(*p,reg(4,.055 if i%3 else .085,90,.018),.02,'emit',['#ffe860','#ff9af0','#9af0ff'][i%3],.004,rx=-15,back=True)
    # crooked bough with herbs
    tube([(-1.24,0,-.32),(-1.2,.8,-.34),(-1.3,1.5,-.32),(-1.02,2.06,-.3),(-.4,2.2,-.3),(.3,2.1,-.3),(.9,2.26,-.3),(1.3,2.12,-.28)],[.1,.075,.06,.05,.035],'bark','#6a4e40',10,sm=5);tube([(-1.24,1.2,-.34),(-1.42,1.6,-.3),(-1.4,1.9,-.28)],[.04,.015],'bark','#6a4e40',7,sm=3)
    for i,(x,k) in enumerate(((-.96,0),(-.68,1),(-.38,2),(-.06,3),(.62,1),(.92,0),(1.18,2))):
        y=2.02+.06*sin(i*2);c=['#6a9a4a','#b88ad8','#d84a3a','#8ab86a'][k];tube([(x,y+.12,-.3),(x,y-.06,-.24)],.008,'straw','#e8d0a0',5);tor(x,y-.07,-.24,.03,.012,'straw','#d8483a',n=10,m=5)
        for q in range(8):
            a=q*tau/8;e=(x+sin(a)*.1,y-.42-.06*(q%3),-.24+cos(a)*.07)
            tube([(x,y-.05,-.24),e],[.012,.007],'leaf',c if k!=2 else '#6a8a3a',4)
            if k==2:tube([e,(e[0],e[1]-.1,e[2])],[.026,.006],'glaze',c,6)
            elif k==1:blob(e[0],e[1],e[2],.045,'leaf',c,sy=1.5,amp=.3,f=6,n=8,seed=q)
            else:[leaf(e[0],e[1]+.09*w,e[2],.12,.06,q*45+w*90,20,c) for w in range(3)]
    # lectern
    with T(-1.02,0,.3,22):
        lathe(0,0,0,[(.18,0),(.18,.04),(.06,.1),(.045,.3),(.07,.4),(.04,.5),(.04,.78)],'walnut',DW,18);book(0,.92,.03,.24,.34,rx=-50,col='#7a2a8a');box(0,.76,.16,.5,.03,.05,'walnut','#74452a',.01)
        candle(-.27,.8,.02,.03,.12);ext(-.27,.78,.02,reg(12,.06),.02,'brass',BR,rx=-90)
        with T(.12,.95,.06,0,-50):ext(0,0,.045,[(-.05,-.05),(.05,-.05),(.0,.07)],.012,'paint','#6ab83a')
    sign('SOUP?',-1.02,.52,.5,.3,.14,.06,'#c89050','#3a1a4a',ry=22,rx=-6)
    # broom
    with T(1.12,.0,-.05,-10,-6,-7):
        cyl(0,.4,0,.026,1.4,'oak',TN,n=10)
        for q in range(26):a=q*2.4;r=.02+.045*(q/26)**.5*1.6;tube([(sin(a)*r*.6,.52,cos(a)*r*.6),(sin(a)*r*2.2,.3,cos(a)*r*2),(sin(a)*r*1.9,.02,cos(a)*r*1.7)],[.016,.02,.01],'straw',['#d8a850','#c89040'][q%2],5)
        tor(0,.5,0,.055,.018,'fabric','#a83ac8',n=16,m=6);tor(0,.42,0,.075,.016,'fabric','#a83ac8',n=16,m=6)
    # the taster: a plush cat in a hat
    with T(1.0,0,.4,-24):
        K='#3a3450';blob(0,.17,0,.17,'fabric',K,sy=1.1,amp=.03,n=18);sph(0,.42,.03,.145,'fabric',K,sx=1.1,n=18);[ext(k*.09,.5,.02,[(-.045,0),(.045,0),(k*.02,.09)],.04,'fabric',K,.012,back=True) for k in(-1,1)]
        for k in(-1,1):sph(k*.06,.44,.155,.034,'emit','#c8f04a',n=10);sph(k*.06,.44,.18,.016,'gloss','#120a12',sy=1.6,n=8);sph(k*.07,.03,.14,.05,'fabric',K,sz=1.3,n=10)
        sph(0,.4,.175,.017,'fabric','#ff8aa8',n=8);sph(0,.19,.11,.1,'fabric','#e8e0f0',n=12);tube([(.1,.06,-.1),(.28,.06,-.04),(.34,.2,0),(.28,.3,.02)],[.035,.03,.035],'fabric',K,8,sm=4)
        lathe(0,.53,.0,[(0,0),(.17,.0),(.175,.012),(.09,.03),(.075,.05),(.04,.17),(.0,.28)],'fabric','#6a2a8a',18,rz=-8);tor(.0,.57,.0,.082,.014,'fabric','#f8b030',n=16,m=6)
    for x,z,c,h in((-.62,.5,'#e83a8a',.16),(-.48,.54,'#3ab8e8',.12),(.62,.52,'#f8b020',.14)):lathe(x,0,z,[(0,0),(.05,0),(.07,.04),(.06,.09),(.022,h-.02),(.022,h),(0,h)],'syrup',c,14);cyl(x,h,z,.018,.03,'oak',TN,n=8)

def L_graveyard():
    # the Loaf family crypt; it opens at six for fresh rolls
    with T(0,0,0,s=.9):
        SA='#a8a49c';SB='#8e8a84';SC='#c0bcb2';MO='#6a8a4a'
        for i in range(3):box(0,i*.1,-.06+.0*i,2.1-i*.2,.1,1.16-i*.14,'stone',[SB,SA,SC][i],.02)
        for s in(-1,1):box(s*.62,.3,-.18,.44,1.2,.62,'stone',SA,.02);[box(s*.62+q*.11,.42+k*.27,.135,.2,.012,.006,'stone','#6a665f',.001) for k in range(4) for q in(-1,1)]
        box(0,.3,-.4,1.0,1.2,.2,'brick','#8a4434',.01);ext(0,1.0,-.18,[(-.42,-.7),(.42,-.7),(.42,.5),(-.42,.5)],.62,'stone',SA,.01,holes=[[(p[0],p[1]-.62) for p in arch(.7,.84,16)]])
        for i in range(11):
            a=pi*(i+.5)/11
            with T(cos(a)*.4,.87+sin(a)*.4,.13,rz=math.degrees(a)-90):box(0,-.06,0,.1,.13,.08,'brick',['#b86048','#a05040'][i%2],.012)
        box(0,.3,.0,.72,.1,.3,'stone',SC,.02);ext(0,.38,-.25,arch(.7,.84),.04,'emit','#7a1c08',.005);fire(0,.4,-.12,.5,.36,7,.06)
        for i,(x,z) in enumerate(((-.2,.03),(.02,.07),(.22,.03))):
            blob(x,.45,z,.11,'bread',['#d8944a','#c8803a'][i%2],sx=.85,sy=.62,sz=1.0,amp=.05,n=16,seed=i);[box(x,.505-.012*abs(k),z+k*.045,.08,.012,.014,'bread','#f4dcb0',.003,ry=20) for k in(-1,0,1)]
        for s in(-1,1):
            lathe(s*.72,.3,.28,[(.13,0),(.13,.05),(.1,.08),(.09,.1),(.08,1.02),(.1,1.06),(.13,1.12),(.13,1.18)],'marble','#d8d4ca',20)
        box(0,1.48,.0,1.86,.2,.84,'stone',SC,.02);txt('REST IN PEAS',0,1.53,.425,.105,'paint','#3a4a34',.02)
        ext(0,1.68,.0,[(-1.0,0),(1.0,0),(1.0,.05),(0,.44),(-1.0,.05)],.86,'stone',SA,.02,back=True);ext(0,1.72,.42,[(-.66,.02),(.66,.02),(0,.29)],.03,'stone','#7e7a74',.005)
        # pea pod in the gable
        ext(0,1.82,.45,[(.28*cos(a),.075*sin(a)) for a in [tau*i/22 for i in range(22)]],.05,'leaf','#4a9a34',.02);[sph(-.16+.08*k,1.82,.48,.045,'glaze','#8ad848',n=12) for k in range(5)]
        for s in(-1,1):sph(s*.98,1.8,.36,.07,'stone',SC,n=12)
        for sx in(-1,1):
            for k in range(5):
                t=(k+.5)/5
                with T(sx*(1.02*(1-t)),1.73+.39*t+.01,.0,rz=-sx*21.3):box(0,0,0,.22,.035,.9,'stone',['#5a6470','#4e5864'][k%2],.01)
        lathe(.42,1.9,-.24,[(.12,0),(.12,.4),(.16,.42),(.16,.48),(.09,.48)],'brick','#a05040',12);puff(.46,2.44,-.24,.07,'#e8e6ee',3)
        lathe(-.0,2.1,.3,[(.06,0),(.05,.06),(.08,.1),(.05,.17),(0,.2)],'stone',SC,14)
        # candles on the steps
        for i,(x,y,z,h) in enumerate(((-.86,.1,.42,.24),(-.76,.1,.48,.14),(-.94,.1,.32,.34),(.86,.1,.44,.2),(.95,.1,.34,.3),(.75,.1,.5,.12),(-.5,.2,.4,.14),(.5,.2,.4,.18))):candle(x,y,z,.04,h,['#f8f0dc','#d8e8c0'][i%2])
        # toast-shaped headstones
        def toast(x,z,s,ry,rz,t):
            with T(x,0,z,ry,-6,rz,s=s):
                p=[(-.2,0),(.2,0),(.2,.34),(.25,.4),(.25,.5),(.18,.58),(0,.6),(-.18,.58),(-.25,.5),(-.25,.4),(-.2,.34)];ext(0,0,0,p,.14,'stone',SB,.03,back=True);ext(0,.05,.075,[(q[0]*.82,q[1]*.86) for q in p],.02,'stone',SC,.008)
                for k,l in enumerate(t):txt(l,0,.34-.13*k,.085,.052,'paint','#4a463f',.01)
                blob(.17,.04,.08,.09,'moss',MO,sy=.7,amp=.2,n=10);blob(-.15,.57,0,.07,'moss',MO,sy=.4,amp=.2,n=10)
        toast(-1.26,.12,1.0,14,5,('R.I.P.','TOAST'));toast(1.28,.1,.92,-14,-6,('STALE','BUN'));
        for x,z,r in((-1.3,.36,.2),(1.3,.36,.18),(-.98,-.3,.2),(1.0,-.34,.22)):blob(x,.0,z,r,'moss',MO,sy=.4,amp=.2,n=14,seed=x)
        # peas roll out of a can
        with T(1.1,.09,.5,20,0,90):cyl(0,-.1,0,.085,.2,'paper','#4a9a4a',n=20);cyl(0,-.115,0,.088,.02,'steel',ST,n=20);cyl(0,.095,0,.088,.02,'steel',ST,n=20)
        for i in range(9):sph(.92-.1*i+.03*sin(i*3),.03,.5+.05*sin(i*2),.03,'glaze','#8ad848',n=9)
        # iron fence
        for s in(-1,1):
            for k in range(4):x=s*(1.1+k*.12);cyl(x,0,-.42,.014,.8+.05*(k%2),'iron','#2c2a34',n=7);lathe(x,.8+.05*(k%2),-.42,[(.03,0),(.0,.1)],'iron','#2c2a34',6)
            [tube([(s*1.04,y,-.42),(s*1.5,y,-.42)],.014,'iron','#2c2a34',6) for y in(.2,.68)]

def flask(x,y,z,s,c,h=.2):
    lathe(x,y,z,[(0,0),(.09*s,0),(.1*s,.02*s),(.03*s,.13*s),(.03*s,h*s),(.036*s,h*s+.01)],'syrup',c,16);cyl(x,y+h*s-.01,z,.034*s,.03*s,'oak',TN,n=9)
def coil(x,y,z,h,r=.09,n=12,col=CU):
    cyl(x,y,z,r*.75,h,'plastic','#2c2e38',n=16)
    for i in range(n):tor(x,y+h*(i+.5)/n,z,r,h/n*.36,'copper',col,n=18,m=6)
def bolt(p,q,w,n=6,seed=0,col='#b8f4ff'):
    rr=random.Random(seed);p=np.array(p,float);q=np.array(q,float);P=[p]+[p+(q-p)*i/n+np.array([rr.uniform(-1,1),rr.uniform(-1,1),rr.uniform(-.4,.4)])*w for i in range(1,n)]+[q];tube(P,.012,'emit',col,5)
def L_lab():
    # the reactor that keeps a slice of birthday warm forever
    with T(0,0,-.09):
        GN='#3affb0';WH='#e6ebf0';DG='#5a6472'
        lathe(0,0,-.08,[(.74,0),(.74,.06),(.64,.12),(.6,.34),(.5,.42)],'plastic',WH,40);tor(0,.13,-.08,.655,.025,'emit','#28e8a0',n=44,m=7);cyl(0,.4,-.08,.46,.06,'steel',ST,n=36)
        for i in range(12):a=tau*i/12;box(sin(a)*.62,.18,-.08+cos(a)*.62,.07,.12,.04,'plastic',['#f8c030','#2a2c36'][i%2],.008,ry=math.degrees(a))
        # jar
        lathe(0,.46,-.08,[(.41,0),(.41,1.26)],'glass','#c8fff0',40);cyl(0,.462,-.08,.4,.02,'emit','#28d898',n=36)
        grid(lambda u,v:(.4*sin((u-.5)*pi*.96+pi),.47+1.23*v,-.08+.4*cos((u-.5)*pi*.96+pi)),24,2,'emit','#0c6a54',flip=True);grid(lambda u,v:(.392*sin((u-.5)*pi*.5+pi),.47+1.23*v,-.08+.392*cos((u-.5)*pi*.5+pi)),14,2,'emit','#1fae84',flip=True)
        # the floating cake
        with T(0,.92,-.06,12,12,-9):
            lathe(0,0,0,[(0,-.0),(.24,0),(.25,.02),(.25,.1)],'bread','#e8a858',32);lathe(0,.1,0,[(.255,0),(.255,.04)],'cream','#ff8ab8',32);lathe(0,.14,0,[(.25,0),(.25,.11)],'bread','#e8a858',32);lathe(0,.25,0,[(.26,0),(.265,.03),(.24,.06),(0,.065)],'cream','#fff6fa',32)
            [sph(.21*sin(a),.33,.21*cos(a),.036,'glaze',RD,n=9) for a in [k*tau/8 for k in range(8)]];[tube([(.26*sin(a),.27,.26*cos(a)),(.262*sin(a),.18-.04*(k%3),.262*cos(a))],[.026,.03],'cream','#fff6fa',7) for k,a in enumerate([k*tau/12 for k in range(12)])]
            cyl(0,.31,0,.02,.16,'gloss','#58b8f0',n=9);flame(0,.47,0,.11)
        for i in range(34):a=i*2.4;q=.33*((i*7%34+.5)/34)**.5;sph(sin(a)*q,.5+1.16*(i/34),-.02+cos(a)*q*.9,.012+.022*abs(sin(i*1.3)),'emit',['#9affd8','#e8fff6'][i%2],n=7)
        # cap, pipes, bulbs
        lathe(0,1.7,-.08,[(.44,0),(.5,.04),(.5,.14),(.4,.2),(.3,.36),(.14,.42),(0,.43)],'plastic',WH,40);tor(0,1.74,-.08,.505,.02,'emit','#28e8a0',n=40,m=6);[box(sin(a)*.47,1.78,-.08+cos(a)*.47,.05,.08,.03,'plastic',DG,.006,ry=math.degrees(a)) for a in [k*tau/14 for k in range(14)]]
        sph(0,2.2,-.08,.11,'emit','#ffb030',n=16);[tube([(sin(a)*.13,2.1,-.08+cos(a)*.13),(sin(a)*.13,2.24,-.08+cos(a)*.13),(0,2.34,-.08)],.01,'steel',ST,5,sm=3) for a in [k*tau/6 for k in range(6)]]
        for s in(-1,1):
            tube([(s*.36,1.98,-.12),(s*.6,2.1,-.16),(s*.86,2.0,-.2),(s*.94,1.5,-.24),(s*.94,1.1,-.24)],.05,'copper',CU,12,sm=6);[tor(s*.94,y,-.24,.056,.018,'brass',BR,n=16,m=6) for y in(1.2,1.5)]
            cyl(s*.94,0,-.24,.24,.06,'plastic',DG,n=26);cyl(s*.94,.06,-.24,.2,.98,'steel',ST,n=28,b=.06);cyl(s*.94,.3,-.24,.206,.5,'glass','#ffffff',n=24);box(s*.94,.3,-.04,.09,.5,.02,'emit',['#ff5a7a','#ffc030'][s>0],.004);[box(s*.94,.3+k*.1,-.025,.12,.008,.01,'plastic',DG,.001) for k in range(6)]
            tube([(s*.72,.18,-.08),(s*.62,.2,-.08)],.06,'copper',CU,12)
            # lightning coils
            box(s*1.2,0,.2,.32,.12,.32,'plastic',DG,.03);coil(s*1.2,.12,.2,.72,.1,12);sph(s*1.2,.97,.2,.13,'chrome',CH,n=20);tor(s*1.2,.88,.2,.12,.03,'chrome',CH,n=24,m=8)
            bolt((s*1.1,1.02,.2),(s*.44,1.3,.12),.07,7,seed=s+3);bolt((s*1.22,1.08,.2),(s*1.0,1.5,-.1),.05,5,seed=s+8)
        # control desk
        with T(0,0,.5):
            box(-.0,.0,-.02,.86,.3,.2,'plastic',DG,.03)
            with T(0,.3,-.02,0,-52+90-10):
                box(0,.0,.0,.9,.03,.3,'plastic',WH,.012)
                for i in range(5):cyl(-.34+i*.085,.03,.06,.028,.025,'gloss',['#ff4a5a','#ffc030','#38d878','#38a8ff','#c868f0'][i],n=12)
                for i in range(3):cyl(-.32+i*.13,.03,-.06,.05,.014,'chrome',CH,n=18);cyl(-.32+i*.13,.042,-.06,.042,.006,'paper','#ffffff',n=16);box(-.32+i*.13,.048,-.07,.008,.005,.05,'paint',RD,.001,ry=-40+i*50)
                box(.22,.03,.0,.32,.012,.2,'paint','#10302c',.004);tube([(.08+.28*i/14,.048,.05*sin(i*1.3)*(1 if i%4 else 1.6)) for i in range(15)],.007,'emit','#4affb0',5)
            tube([(.47,.24,0),(.53,.32,0),(.56,.46,.02)],.016,'chrome',CH,8,sm=3);sph(.56,.49,.02,.045,'gloss',RD,n=12)
        sign('DO NOT EAT',0,1.99,.26,.7,.15,.062,'#f8c030','#2a2028',rx=-48,fam='paint')
        for x,z,c in((-.78,.46,'#ff5ab0'),(-.64,.53,'#58c8ff'),(.78,.5,'#a8f040')):flask(x,0,z,1.2,c)
        with T(.95,0,.5,20):lathe(0,0,0,[(0,0),(.12,0),(.16,.02),(.155,.028),(.11,.012),(0,.012)],'gloss','#ffffff',20);box(0,.012,0,.13,.07,.09,'bread','#e8a858',.01);box(0,.08,0,.135,.025,.095,'cream','#ff8ab8',.01);tube([(.07,.02,.09),(.2,.03,.05)],.007,'chrome',CH,5)

def frog(x,y,z,s,c,ry=0,fam='fabric',belly='#e8f0b0',crown=False,mouth='#2a3a1c'):
    with T(x,y,z,ry,s=s):
        blob(0,.42,-.05,.42,fam,c,sx=1.05,sy=.95,sz=.95,amp=.03,n=26);blob(0,.36,.14,.32,fam,belly,sy=1.0,sz=.85,amp=.02,n=20)
        blob(0,.86,.08,.36,fam,c,sx=1.18,sy=.72,sz=.95,amp=.02,n=26)
        for k in(-1,1):
            sph(k*.2,1.1,.12,.13,fam,c,n=16);sph(k*.2,1.12,.2,.095,'gloss','#fff8d8',n=14);sph(k*.2,1.125,.265,.05,'gloss','#16121a',sx=1.3,n=10)
            blob(k*.42,.22,-.06,.26,fam,c,sx=.7,sy=.9,sz=1.15,amp=.03,n=18);blob(k*.46,.04,.24,.13,fam,c,sx=1.1,sy=.4,sz=1.5,amp=.03,n=14);[sph(k*.46+q*.09,.035,.43,.04,fam,c,n=8) for q in(-1,0,1)]
            tube([(k*.3,.56,.22),(k*.34,.3,.38),(k*.2,.06,.42)],[.08,.06,.07],fam,c,9,sm=4);[sph(k*.2+q*.07,.03,.5,.035,fam,c,n=8) for q in(-1,0,1)]
        tube([(-.34,.86,.3),(-.2,.79,.4),(0,.77,.435),(.2,.79,.4),(.34,.86,.3)],.02,fam,mouth,7,sm=4)
        if crown:
            tor(0,1.13,.0,.13,.03,'gold',GO,n=22,m=7,rx=-6);[lathe(.13*sin(a),1.14,.13*cos(a),[(.035,0),(0,.13)],'gold',GO,8) or sph(.13*sin(a),1.28,.13*cos(a),.024,'glaze',RD,n=8) for a in [q*tau/6 for q in range(6)]]
def L_swamp():
    # Saint Ribbit of the Bottomless Broth
    with T(0,0,-.04,s=.88):
        SA='#9aa28c';SB='#828a74';MO='#5f8a3c'
        with T(0,0,0,sz=.62):
            lathe(0,0,0,[(1.16,0),(1.18,.06),(1.1,.1),(1.12,.32),(1.22,.38),(1.22,.46),(1.08,.46),(1.05,.3)],'stone',SA,48,hard=50);cyl(0,.3,0,1.07,.08,'syrup','#5aa82a',n=44)
            for i in range(22):a=tau*i/22;box(sin(a)*1.12,.13,cos(a)*1.12,.2,.17,.05,'stone',[SB,SA][i%2],.015,ry=math.degrees(a))
            for q in(.3,.46,.62):tor(.0,.385,.55,q*.55,.009,'syrup','#a8e860',n=30,m=5)
        cyl(0,.2,-.16,.42,.5,'stone',SB,r2=.36,n=10);cyl(0,.68,-.16,.46,.08,'stone',SA,n=10);ext(0,.45,.24,[(-.2,-.05),(.2,-.05),(.2,.05),(-.2,.05)],.03,'stone',SA,rx=-6) 
        frog(0,.74,-.16,1.12,'#86a060',fam='stone',belly='#b8bc98',crown=True,mouth='#3a4a2a')
        # spit
        p=[(0,1.63,.27),(0,1.68,.36),(0,1.6,.43),(0,1.25,.46),(0,.8,.46),(0,.36,.45)]
        tube(p,[.04,.042,.05,.075],'syrup','#7ae030',10,sm=5)
        for s in(-1,1):tube([(s*.03,1.63,.27),(s*.12,1.68,.36),(s*.24,1.5,.44),(s*.32,1.0,.46),(s*.36,.36,.42)],[.018,.022,.034],'syrup','#8af040',7,sm=4)
        for i in range(14):a=i*2.4;sph(.13*sin(a)*(1+i/14),.4+.05*abs(sin(i*2)),.43+.07*cos(a),.03+.02*abs(sin(i)),'syrup','#c8ff8a',n=8)
        # moss and vines on the statue
        for i,(x,y,z,r) in enumerate(((-.4,1.5,.02,.12),(.42,1.12,.06,.13),(-.5,.9,.1,.12),(.16,1.98,-.14,.0),(.4,.74,.16,.12),(-.36,.72,.2,.12),(-.3,1.86,-.16,.1))):
            if r:blob(x,y,z,r,'moss',MO,sy=.5,amp=.25,f=4,n=14,seed=i)
        for s,k in((-1,0),(1,1)):
            q=[(s*.46,.74,.12),(s*.52,.6,.2),(s*.47,.44,.27),(s*.54,.3,.33)];tube(q,.014,'leaf','#4a7a2a',5,sm=3);[leaf(*c,.12,.08,s*40+i*80,-20,'#6aa03a') for i,c in enumerate(q)]
        # lily pads and flowers
        def pad(x,y,z,r,ry,c='#4a9a3a'):ext(x,y,z,[(0,0)]+[(r*cos(a),r*sin(a)) for a in [.25+(tau-.5)*i/18 for i in range(19)]],.018,'leaf',c,.006,rx=-90,ry=ry)
        def lily(x,y,z,s,c):
            for k in range(8):leaf(x,y,z,.15*s,.075*s,k*45,-28,c,.6,fam='glaze')
            for k in range(6):leaf(x,y+.01,z,.12*s,.06*s,k*60+20,-58,'#fff2f8',.4,fam='glaze')
            sph(x,y+.04*s,z,.025*s,'food','#ffc830',n=8)
        for x,z,r,ry in((-.78,.16,.21,30),(-.5,.4,.15,200),(.76,.2,.22,120),(.56,.44,.13,300),(-.86,-.2,.14,80),(.88,-.18,.15,10)):pad(x,.395,z,r,ry,R.choice(['#4a9a3a','#5aaa40']))
        lily(-.8,.41,.13,1.25,'#ff8ac0');lily(.84,.41,.16,1.1,'#ffb0d8')
        frog(.66,.4,.26,.17,'#58c83a',ry=-30);frog(-.5,.41,.4,.13,'#f0a030',ry=20)
        # reeds, mushrooms, stones
        for s in(-1,1):
            for i in range(9):
                x=s*(1.2+.1*sin(i*2.1));z=-.2+.09*i*.7;h=1.0+.55*abs(sin(i*1.7))-.05*i
                if i%3==0:tube([(x,0,z),(x+s*.03,h*.6,z),(x+s*.08,h,z)],.012,'leaf','#6a8a3a',5,sm=2);cyl(x+s*.08,h-.02,z,.035,.22,'velvet','#7a4424',n=10,b=.02)
                else:leaf(x,0,z,h*.85,.07,s*70+i*30,-80,['#5a8a34','#6a9a3c'][i%2],.35,n=7)
            blob(s*1.28,.0,.3,.2,'moss',MO,sy=.45,amp=.25,n=14,seed=s+4)
            for x,z,h,r in((s*1.22,.36,.16,.1),(s*1.36,.24,.1,.07)):cyl(x,.04,z,.03,h,'food','#f4e8d0',n=10);lathe(x,.04+h,z,[(r*.4,-.01),(r,0),(r*.95,.04),(r*.5,.09),(0,.1)],'glaze','#d8482c',16);[sph(x+r*.6*sin(k*2),.1+h,z+r*.6*cos(k*2),.014,'food','#fff4dc',n=6) for k in range(4)]
    
def L_midfridge():
    # the middle shelf, seen by someone eleven inches tall
    WH='#eaf2f8';BL='#c8dcea'
    box(0,0,-.5,2.76,2.36,.08,'plastic',WH,.03);[box(-1.2+i*.3,.1,-.455,.03,1.9,.03,'plastic',BL,.012) for i in range(9)]
    for s in(-1,1):box(s*1.36,0,-.28,.08,2.36,.5,'plastic',WH,.03)
    box(0,2.28,-.4,2.76,.1,.28,'plastic',WH,.03);box(0,.08,-.458,2.6,2.18,.01,'emit','#9fc0d4',.002)
    box(0,0,-.02,2.76,.06,1.0,'glassd','#bfe4ec',.015);box(0,-.0,.49,2.78,.08,.05,'chrome',CH,.015)
    # lamp
    box(.62,2.2,-.2,.7,.12,.3,'plastic',BL,.03);lathe(.62,2.2,-.12,[(.0,-.2),(.14,-.17),(.2,-.08),(.21,0)],'emit','#fff0b0',24);[tor(.62,2.06+.05*k,-.12,.17+.02*k,.008,'chrome',CH,n=22,m=5) for k in range(3)]
    # upper glass shelf with jam
    box(.62,1.42,-.22,1.4,.035,.46,'glassd','#bfe4ec',.012);box(.62,1.41,.02,1.42,.055,.03,'chrome',CH,.01);[box(.62+s*.6,1.3,-.4,.04,.12,.12,'chrome',CH,.01) for s in(-1,1)]
    for i,(c,t,h) in enumerate((('#d82848','JAM',.3),('#f09a18','JAM',.36),('#7a3ab0','JAM',.28),('#6ab030','JAM',.33))):
        x=.12+i*.33;lathe(x,1.455,-.18,[(0,0),(.11,0),(.125,.02),(.125,h*.8),(.1,h*.9),(.1,h)],'syrup',c,22);grid(lambda u,v:((lambda a,r:(x+sin(a)*r*(1+.06*sin(a*9)*v),1.455+h+.03-.07*v*v,-.18+cos(a)*r*(1+.06*sin(a*9)*v)))(tau*u,.155*v)),36,5,'fabric',['#e84a5a','#fff4dc','#5a90d8','#f8d048'][i],flip=True);tor(x,1.455+h-.015,-.18,.112,.012,'straw','#e8d0a0',n=18,m=5);ext(x,1.455+h*.42,-.05,rrect(.17,.1,.02),.012,'paper','#fff8e8',.002);txt(t,x,1.455+h*.42-.022,-.042,.045,'paint','#7a2a3a',.008)
    # the giant milk jug
    with T(-.82,.06,-.04):
        lathe(0,0,0,[(0,0),(.36,0),(.4,.04),(.4,.86),(.38,1.02),(.26,1.26),(.17,1.36),(.17,1.5)],'gloss','#fbfdff',40);[tor(0,y,0,.402,.014,'gloss','#e8f2fa',n=40,m=6) for y in(.12,.9)];cyl(0,1.48,0,.2,.14,'gloss','#2a78d8',n=28);[box(.2*sin(a),1.49,.2*cos(a),.02,.12,.02,'gloss','#2468c0',.004,ry=math.degrees(a)) for a in [k*tau/18 for k in range(18)]]
        tube([(.24,1.24,.05),(.48,1.22,.06),(.52,.98,.06),(.47,.72,.05),(.38,.62,.04)],.055,'gloss','#f4f9ff',12,sm=5)
        with T(0,0,0):grid(lambda u,v:(.408*sin((u-.5)*2.3),.26+.5*v,.408*cos((u-.5)*2.3)),18,3,'paint','#2a78d8');txt('MOO',0,.42,.4,.15,'paint','#ffffff',.03)
        for i,(x,y,r) in enumerate(((-.22,.16,.06),(.24,.86,.07),(-.2,.92,.08),(.16,1.02,.05))):blob(x,y,.4*math.sqrt(1-(x/.4)**2)-.02 if y<.95 else .3,r,'gloss','#2c2a34',sz=.45,sx=1.3,amp=.25,f=9,n=10,seed=i)
        for i in range(10):a=-1.2+i*.27;l=.05+.03*(i%3);sph(.4*sin(a),1.0-.07*(i%4)*2,.4*cos(a),.018,'water','#cfeaf8',sy=1.4,n=7)
    # lasagne mountain in its dish
    with T(.56,.06,.06):
        ext(0,.12,0,rrect(1.44,.8,.14),.22,'gloss','#e8603a',.03,rx=-90,holes=[rrect(1.32,.68,.1)]);ext(0,.03,0,rrect(1.36,.72,.1),.05,'gloss','#c84a2a',rx=-90);[tor(s*.76,.2,0,.09,.025,'gloss','#e8603a',n=16,m=7) for s in(-1,1)]
        y=.05;W=1.26;D=.62;cs=[('dough','#f4cc70',.05),('glaze','#c8341c',.05),('cream','#fff2d0',.035)]
        for i in range(16):
            f,c,h=cs[i%3];q=1-(i/16)**1.35*.86;w=W*q;d=D*(1-(i/16)**1.4*.72);ox=.06*sin(i*.9)*(i>2);k=26
            P=[((w/2)*math.copysign(abs(cos(a))**.6,cos(a))*(1+.035*sin(a*5+i))+ox,(d/2)*math.copysign(abs(sin(a))**.6,sin(a))*(1+.05*sin(a*7+i*2))) for a in [tau*j/k for j in range(k)]]
            if f!='dough':P=[(a*1.02,b*1.03) for a,b in P]
            ext(0,y+h/2,0,P,h*1.15,f,c,.018,rx=-90)
            if f!='dough':
                for j in range(5):a=-2.4+j*.42+i*.13;px,py=(w/2)*cos(a)+ox,-(d/2)*sin(a);tube([(px*.98,y+h*.6,py*.98),(px*1.04,y+h*.3,py*1.04),(px*1.05,y-.05-.04*(j%3),py*1.06)],[.022,.024,.03],f,c,6,sm=2)
            y+=h
        blob(.04,y+.02,0,.15,'cream','#fff8e4',sx=1.1,sy=.45,amp=.25,f=3,n=16)
        for i in range(24):a=i*2.4;box(.04+.14*sin(a)*(i/24)**.5,y+.06-.06*(i/24),.11*cos(a)*(i/24)**.5,.05,.012,.012,'food','#f8d868',.003,ry=i*50)
        cyl(.04,y,0,.012,.46,'oak',TN,n=6);grid(lambda u,v:(.05+u*.26,y+.28+v*.17-.02*u,.03*sin(u*6)),8,3,'fabric','#38a058',both=True)
        for i in range(3):leaf(-.1+.12*i,y-.02-.03*i,.1,.12,.08,i*110,-20,'#4aa03a')
        # climbers' rope and a pea on the way up
        tube([(.1,y,.05),(.2,y-.12,.12),(.32,.5,.24),(.42,.32,.32),(.5,.2,.44)],.01,'straw','#fff0c0',5,sm=4);sph(.26,.63,.24,.045,'glaze','#8ad848',n=12);eyes(.26,.64,.28,.045,.45);sph(.38,.45,.33,.045,'glaze','#8ad848',n=12);eyes(.38,.46,.37,.045,.45)
    # shelf small fry
    for i in range(3):sph(-.3+.02*i,.12+.0*i,.36-.12*i,.075,'glaze',['#e84a3a','#f0b030','#e84a3a'][i],n=14)
    with T(-1.12,.06,.38,20):box(0,0,0,.34,.16,.2,'gloss','#f8dc70',.03);box(.06,.0,0,.24,.17,.21,'paper','#e8f0f4',.02)

def apple(x,y,z,r,c,ry=0,st=True):
    with T(x,y,z,ry):
        lathe(0,-r,0,[(0,.12*r),(.3*r,.02*r),(.62*r,.2*r),(.96*r,.9*r),(.98*r,1.25*r),(.78*r,1.75*r),(.4*r,1.9*r),(.12*r,1.78*r),(0,1.7*r)],'glaze',c,11,hard=181)
        if st:tube([(0,.7*r,0),(.1*r,1.25*r,0)],.07*r,'bark','#5a3a20',4)
def L_orchard():
    # the great screw press on cider day
    with T(0,0,-.13,s=.94):
        OA='#b07840';OB='#8a5a30'
        for s in(-1,1):box(s*.66,0,-.1,.3,.12,.9,'oak',OB,.02);box(s*.66,.12,-.14,.2,2.0,.22,'oak',OA,.03);tube([(s*.66,.75,.1),(s*.66,.14,.32)],.045,'oak',OB,8);[cyl(s*.66,y,-.02,.03,.03,'iron',IR,rx=90,n=6) for y in(.5,1.75,1.95)]
        ext(0,1.72,-.14,[(-.98,0),(.98,0),(.98,.24),(.4,.32),(-.4,.32),(-.98,.24)],.32,'oak',OA,.03,back=True);[box(s*.66,1.7,-.14,.08,.3,.35,'iron',IR,.008) for s in(-1,1)];txt('PIP & SONS',0,1.79,.03,.1,'paint','#f4e0b0',.014)
        # screw
        cyl(0,1.18,-.14,.085,1.16,'iron','#5a5e68',n=20);tube([(.095*cos(t),1.24+.96*t/(tau*9),-.14+.095*sin(t)) for t in [i*tau*9/126 for i in range(127)]],.02,'iron','#7a808c',4)
        lathe(0,2.02,-.14,[(.2,0),(.2,.06),(.12,.1)],'brass',BR,20);cyl(-.74,2.3,-.14,.035,1.48,'oak',TN,rz=-90,n=12);[sph(s*.76,2.3,-.14,.06,'glaze',RD,n=14) for s in(-1,1)];cyl(0,2.22,-.14,.12,.16,'iron',IR,n=16)
        # basket cage of slats full of fruit
        cyl(0,.5,-.1,.62,.1,'oak',OB,n=36);lathe(0,.6,-.1,[(.6,0),(.62,.07),(.56,.07),(.55,.02)],'oak',OB,36);cyl(0,.6,-.1,.55,.03,'syrup','#f0a828',n=30)
        for i in range(22):a=tau*i/22;box(sin(a)*.46,.62,-.1+cos(a)*.46,.095,.52,.025,'oak',[TN,'#c89858'][i%2],.008,ry=math.degrees(a))
        for y in(.7,1.02):tor(0,y,-.1,.482,.018,'iron',IR,n=36,m=6)
        cyl(0,.62,-.1,.42,.36,'food','#d8502c',n=20)
        for i in range(26):a=i*2.4;q=.36*((i%19+.5)/19)**.5;apple(sin(a)*q,1.02+.05*(i>18)+.03*(i%2),-.1+cos(a)*q,.095,['#d83428','#e85838','#a8c83a','#d83428'][i%4],i*40,st=i%2==0)
        cyl(0,1.14,-.14,.34,.07,'oak',OB,n=28);box(0,1.2,-.14,.44,.08,.2,'oak',OA,.02)
        for s in(-1,1):box(s*.46,.3,-.1,.12,.22,.6,'oak',OB,.02)
        # spout and pour
        ext(0,.55,.55,[(-.09,0),(.09,0),(.07,.05),(.05,.02),(-.05,.02),(-.07,.05)],.28,'copper',CU,.008,rx=12);tube([(.0,.57,.5),(.0,.55,.68),(0,.42,.74),(0,.2,.75)],[.03,.032,.028,.036],'syrup','#f0a828',8,sm=4)
        with T(0,0,.72):
            lathe(0,0,0,[(0,0),(.17,0),(.21,.26),(.22,.26),(.22,.28),(.19,.28),(.16,.05)],'steel',ST,26);cyl(0,.16,0,.185,.03,'syrup','#f0a828',n=22);tor(0,.27,0,.205,.01,'steel',ST,n=26,m=5)
        # barrel on a cradle, crates, baskets
        with T(1.12,.42,.0):
            [box(k*.22,-.42,.0,.1,.2,.62,'oak',OB,.02) for k in(-1,1)]
            with T(0,-.02,-.34,rx=90):barrel(0,0,0,.33,.68,'#b87c3e',n=14)
            cyl(.0,-.06,.33,.27,.02,'oak',OA,rx=90,n=24);cyl(0,-.17,.34,.026,.1,'brass',BR,rx=90,n=10);cyl(0,-.23,.43,.018,.07,'brass',BR,n=8);box(0,-.15,.41,.1,.025,.025,'glaze',RD,.01);ext(0,.05,.355,[(.09*cos(a)*(1-.12*(abs(sin(a))**8)),.09*sin(a)) for a in [tau*i/20 for i in range(20)]],.014,'paint',RD)
            [leaf(.02,.12,.36,.07,.04,60,-60,'#5a9a3a')]
            for i in range(3):cyl(-.16+i*.16,.28 if i!=1 else .31,.0,.055,.12,'gloss',['#f4ead4','#d8a060','#f4ead4'][i],n=14);tor(-.16+i*.16+.06,.35 if i!=1 else .38,0,.032,.009,'gloss',['#f4ead4','#d8a060','#f4ead4'][i],rx=90,n=10,m=5)
        with T(-1.12,0,.06,10):
            for s in(-1,1):[box(0,.02+k*.12,s*.25,.62,.1,.025,'pine','#d8a868',.008) for k in range(3)];[box(s*.3,.02+k*.12,0,.025,.1,.5,'pine','#c89858',.008) for k in range(3)]
            for i in range(20):apple(-.22+(i%5)*.11,.34+.02*(i%2),-.17+(i//5)*.115,.075,['#d83428','#e85838','#d83428'][i%3],i*30,st=i%3==0)
            for i in range(8):apple(-.15+(i%4)*.11,.44,-.1+(i//4)*.13,.075,['#a8c83a','#d83428'][i%2],i*30)
            ext(0,.2,.268,rrect(.3,.12,.02),.012,'paper','#fff4dc');txt('SOUR',0,.17,.275,.055,'paint','#4a7a24',.008)
        for x,z,c in((-.55,.5,'#d83428'),(-.42,.42,'#a8c83a'),(.42,.5,'#e85838'),(-.72,.44,'#d83428'),(.6,.42,'#d83428')):apple(x,.07,z,.075,c,x*200)
        tube([(-1.2,.5,.1),(-1.2,.58,.12),(-1.16,.64,.16),(-1.12,.66,.2)],[.03,.035,.04],'fabric','#a8d848',8,sm=3);sph(-1.12,.67,.21,.05,'fabric','#a8d848',n=12);eyes(-1.115,.685,.25,.05,.45);lathe(-1.13,.71,.2,[(0,0),(.06,0),(.06,.008),(.035,.012),(.035,.06),(0,.06)],'fabric','#2c2a34',12)
        # leafy branch over the beam
        for s in(-1,1):
            p=[(s*.98,1.98,-.1),(s*1.1,2.1,-.06),(s*1.2,2.02,0),(s*1.24,1.86,.04)];tube(p,.022,'bark','#6a4e36',6,sm=3)
            for i in range(12):q=p[i%4];leaf(q[0]+.05*sin(i*2),q[1]+.03*cos(i),q[2],.18,.1,i*67,-10+20*sin(i),['#5a9a3a','#6cae48'][i%2])
            apple(s*1.23,1.74,.06,.075,'#d83428')

def knit(x,y,z,r,col,n=16,ry=0):
    """a ball of wool"""
    sph(x,y,z,r*.93,'fabric',col,n=14);rr=random.Random(int(x*100)+7)
    for i in range(n):tor(x,y,z,r*.93,r*.085,'fabric',col,n=14,m=5,rx=rr.uniform(-90,90),rz=rr.uniform(-90,90))
def L_cobweb():
    # Aunt Octavia knits; teacups drop in and tend to stay
    WB='#eef2fa';PU='#8a5ac8'
    # crooked old frame
    P=[(-1.22,.1),(-1.3,1.15),(-1.12,2.24),(.05,2.36),(1.16,2.2),(1.3,1.1),(1.2,.08),(0,.1)]
    for a,b in zip(P,P[1:]+P[:1]):
        d=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]));L=math.hypot(b[0]-a[0],b[1]-a[1])
        with T((a[0]+b[0])/2,(a[1]+b[1])/2,-.3,rz=d):box(0,-.075,0,L+.16,.15,.15,'weather',['#7a5a48','#6a4c3c'][P.index(a)%2],.03);[cyl(q*L*.44,0,.07,.022,.02,'iron',IR,rx=90,n=7) for q in(-1,1)]
    for s in(-1,1):box(s*1.1,0,-.1,.2,.1,.74,'weather','#6a4c3c',.03)
    # web
    C=np.array([.06,1.34,-.24]);sp=[]
    for i in range(14):
        a=tau*i/14+.1;best=9
        for p,q in zip(P,P[1:]+P[:1]):
            d=np.array([cos(a),sin(a)]);A=np.array(p)-C[:2];B=np.array(q)-C[:2];M=np.array([[d[0],-(B-A)[0]],[d[1],-(B-A)[1]]])
            if abs(np.linalg.det(M))>1e-6:
                t,u=np.linalg.solve(M,A)
                if t>0 and 0<=u<=1:best=min(best,t)
        sp.append((a,best-.05));tube([C,C+np.array([cos(a)*best*.5,sin(a)*best*.5,-.03]),C+np.array([cos(a)*best,sin(a)*best,0])],.011,'fabric',WB,5,sm=2)
    for r in(.16,.27,.38,.5,.62,.75,.89,1.03):
        pts=[]
        for i in range(14):
            for f in(0,.5):
                a0,b0=sp[i];a1,b1=sp[(i+1)%14];a1=a1+(tau if i==13 else 0);a=a0+(a1-a0)*f;k=min(r,(b0+(b1-b0)*f)*.97)*(1-(.09 if f else 0));pts.append(C+np.array([cos(a)*k,sin(a)*k,-.03*sin(min(1,k)*pi)+.0]))
        tube(pts,.009,'fabric',WB,3,closed=True)
    for i in range(18):a,b=sp[i%14];r=.3+.6*((i*7)%10)/10;r=min(r,b*.9);sph(C[0]+cos(a)*r,C[1]+sin(a)*r,C[2]+.0,.018,'gloss','#cfe8ff',n=7)
    # the plush spider
    with T(.06,1.22,.02,0,-6):
        blob(0,.2,-.04,.37,'fabric',PU,sy=.95,sz=.85,amp=.03,n=26);sph(0,-.14,.1,.27,'fabric','#a47ae0',sx=1.08,n=24)
        for i in range(4):ext(-.18+.12*i,.36-.07*abs(i-1.5),.235-.03*abs(i-1.5),reg(5,.04,90,.02),.03,'fabric','#ffd860')
        for k in(-1,1):
            sph(k*.1,-.09,.31,.085,'gloss','#fffaf2',n=16);sph(k*.1+.0,-.105,.378,.042,'gloss','#17121c',n=10);sph(k*.1+.018,-.085,.415,.013,'gloss','#ffffff',n=6);tor(k*.1,-.09,.35,.098,.012,'gold',GO,rx=90,n=22,m=5);sph(k*.21,-.19,.29,.045,'fabric','#ff9ac0',sz=.4,n=10)
            sph(k*.2,.03,.26,.04,'gloss','#17121c',n=8);sph(k*.075,.06,.32,.034,'gloss','#17121c',n=8)
        tube([(-.02,-.1,.385),(.02,-.1,.385)],.01,'gold',GO,5);tube([(-.07,-.22,.35),(0,-.255,.37),(.07,-.22,.35)],.012,'gloss','#3a1a4a',5,sm=3)
        with T(0,.09,.12,0,18):lathe(0,0,0,[(.23,-.02),(.24,.05),(.18,.13),(0,.17)],'fabric','#ff8a4a',22);sph(0,.19,0,.055,'fabric','#fff4dc',n=10)
        # legs, striped socks; two hold the needles
        for k in(-1,1):
            for j,(e,m) in enumerate((((.72,.62,-.1),(.5,.62,.1)),((.86,.18,-.12),(.62,.42,.14)),((.78,-.34,-.12),(.66,.06,.16)))):
                q=[(k*.24,.05-.05*j,.08),(k*m[0],m[1],m[2]),(k*(m[0]+e[0])/2*1.12,(m[1]+e[1])/2,.0),(k*e[0],e[1],-.16)];tube(q,[.05,.045,.04],'fabric','#a47ae0',8,sm=4);tube([(k*e[0]*.96,e[1]+.02,-.12),(k*e[0],e[1],-.18)],.055,'fabric',['#ff8a4a','#58c8b8','#ffd860'][j],8);sph(k*e[0],e[1],-.18,.055,'fabric',['#ff8a4a','#58c8b8','#ffd860'][j],n=8)
            tube([(k*.22,-.2,.16),(k*.42,-.3,.3),(k*.3,-.42,.42),(k*.17,-.42,.44)],[.05,.045,.045],'fabric','#a47ae0',8,sm=4);sph(k*.16,-.42,.45,.055,'fabric','#ff8a4a',n=10)
            tube([(k*.36,-.24,.44),(-k*.1,-.52,.46)],.014,'gloss','#f0c860',7);sph(k*.36,-.24,.44,.028,'glaze',RD,n=8)
    # the scarf she is making, down to the floor
    for i in range(16):
        c=['#ff8a4a','#fff4dc','#58c8b8','#ffd860'][i//2%4];f=lambda v:(.06+.03*sin(v*.7),.74-.052*v if v<13 else .064-.018*(v-13),.45+.02*sin(v*.8)+(.05*(v-13) if v>13 else 0))
        grid(lambda u,v:(lambda p:(p[0]+(u-.5)*.32,p[1],p[2]+.012*sin(u*pi*8)))(f(i+v)),14,3,'quilt',c,both=True,flip=True)
    # wrapped teacups on threads
    for x,y,l,c in((-.82,1.12,.7,'#f49ac0'),(.92,1.3,.62,'#8ac8f0'),(-.58,1.62,.5,'#ffd860'),(.7,.72,1.0,'#a8dca0')):
        z=-.02;tube([(x,y+l,-.26),(x,y+.2,z)],.008,'fabric',WB,5)
        with T(x,y,z,20,12,10):
            cup(0,-.06,0,1.15,'#fff8f4',c,saucer=False)
            for k in range(5):tor(0,.0+.012*k-.03,0,.115-.006*abs(k-3),.012,'fabric',WB,n=12,m=4,rx=R.uniform(-28,28),rz=R.uniform(-28,28))
            tor(0,.02,0,.13,.01,'fabric',WB,n=16,m=5,rx=86);tor(0,.02,0,.13,.01,'fabric',WB,n=16,m=5,rx=86,ry=60)
    # wool basket and cushion
    with T(-.86,0,.3):
        lathe(0,0,0,[(0,0),(.22,0),(.3,.26)],'straw','#d8a050',26);[tor(0,.03+.06*k,0,.225+.0195*k,.022,'straw',['#c88c40','#e0b060'][k%2],n=26,m=6) for k in range(5)]
        for i,c in enumerate(('#ff8a4a','#58c8b8','#ffd860','#f49ac0')):a=i*tau/4;knit(.13*sin(a),.3+.03*(i%2),.13*cos(a),.13,c,7)
        tube([(.2,.3,.12),(.34,.16,.2),(.5,.02,.18),(.8,.015,.22),(.92,.05,.2)],.012,'fabric','#ff8a4a',5,sm=4)
    knit(.78,.12,.36,.12,'#58c8b8',9);tube([(.7,.02,.42),(.5,.015,.5),(.36,.015,.44),(.2,.02,.5)],.011,'fabric','#58c8b8',5,sm=4)
    cup(1.12,.0,.3,1.1,'#fff8f4','#8a5ac8')

def L_volcano():
    # Mount Barbecue, erupts medium rare
    with T(0,0,-.1):
        RK='#54464a';RL='#6c5a5a';LA='#ff5a10'
        with T(0,0,-.08,sz=.62):
            def cone(u,v,o=0):
                a=tau*u+pi;r=(1.16-.80*v**.78)*(1+.05*sin(a*5+v*4)+.035*sin(a*11-v*7)+.02*sin(a*23+v*13))+o;return(sin(a)*r,1.72*v,cos(a)*r)
            grid(cone,96,26,'rock',RK,flip=True,grad='#7a5a50')
            lathe(0,1.62,0,[(.38,.09),(.3,.06),(.27,-.06)],'rock','#3a2c30',36);cyl(0,1.54,0,.31,.05,'emit','#ff7a18',n=30);[sph(.18*sin(k*2.2),1.6,.18*cos(k*2.2),.05+.02*(k%3),'emit',['#ffb030','#ffd860'][k%2],n=9) for k in range(8)]
            # glowing cracks and running lava
            for k,a0 in enumerate((-.95,-.62,.62,1.0,1.45,-1.5,.0)):
                rr=random.Random(k+4);a=a0;P=[]
                for i in range(9):
                    v=.96-(.62 if k!=6 else .3)*i/8;p=cone((a+pi)/tau,v,.012);P.append(p);a+=rr.uniform(-.09,.09)
                    if i in(3,5) and k!=6:
                        b=a;Q=[p]
                        for j in range(3):b+=rr.choice((-1,1))*.09 if j==0 else rr.uniform(-.03,.08)*(1 if b>a else -1);Q.append(cone((b+pi)/tau,v-.05*(j+1),.01))
                        tube(Q,[.022,.008],'emit','#ff7a18',5)
                tube(P,[.05,.034,.012] if k<6 else [.06,.075,.05],'emit',LA,7);tube([(p[0]*1.012,p[1],p[2]*1.02) for p in P[:7]],[.024,.012,.004],'emit','#ffc040',5)
        # lava lip overflows
        for a,l in((-.35,.3),(.3,.36),(.02,.2)):
            x,z=sin(a)*.4,-.08+cos(a)*.27;tube([(x*.7,1.68,(z+.08)*.7-.08),(x,1.72,z),(x*1.12,1.6,z*1.0+.05),(x*1.35,1.72-l-.12,z+.12)],[.05,.06,.05,.065],'emit',LA,8,sm=3)
        # smoke of a good dinner
        for x,y,z,r in((0,1.98,-.1,.2),(.12,2.2,-.12,.17),(-.06,2.36,-.12,.11)):puff(x,y,z,r,['#f4eee8','#e8e0da'][y>2.1],5)
        # grill mouth
        ext(0,.0,.47,[(p[0]*1.0,p[1]) for p in arch(1.24,.9,16)],.3,'rock',RL,.03,holes=[[(p[0],p[1]+.2) for p in arch(.98,.58,14)]]);ext(0,.2,.36,arch(1.0,.58),.04,'emit','#8a1a04',.004)
        fire(0,.22,.42,.8,.42,8,.05)
        for i in range(22):blob(-.44+(i%11)*.088,.23+.03*(i//11),.5+.07*(i//11),.05,'rock' if i%3 else 'emit','#2a2226' if i%3 else '#ff7020',amp=.25,f=5,n=8,seed=i)
        box(0,.12,.58,1.2,.1,.18,'rock',RL,.03);[tube([(x,.44,.38),(x,.44,.72)],.012,'chrome',CH,6) for x in [-.46+.0767*i for i in range(13)]];tube([(-.5,.44,.71),(.5,.44,.71)],.018,'iron',IR,7);[tube([(s*.5,.44,.71),(s*.5,.2,.66)],.018,'iron',IR,7) for s in(-1,1)]
        # skewers
        def skew(x,y,z,ry,rx,rz,L=.62):
            with T(x,y,z,ry,rx,rz):
                cyl(-L/2,0,0,.009,L,'chrome',CH,rz=-90,n=6);tor(-L/2-.03,0,0,.03,.008,'chrome',CH,rx=90,n=10,m=5)
                for i in range(6):
                    q=-L*.3+i*L*.135;k=i%4
                    if k==0:box(q,-.045,0,.07,.09,.09,'food','#a85a30',.018,rx=R.random()*60)
                    elif k==1:sph(q,0,0,.048,'glaze','#e8382a',n=10)
                    elif k==2:cyl(q-.018,0,0,.052,.036,'wet','#6ab83a',rz=-90,n=12)
                    else:cyl(q-.02,0,0,.046,.04,'wet','#f8d048',rz=-90,n=6)
        for i in range(5):skew(-.32+i*.16,.49,.56,90,0,0,.56)
        for x,y,z,ry,rz in((-.98,.42,.18,0,64),(-1.12,.36,.1,0,78),(1.0,.4,.2,0,112)):skew(x,y,z,ry,0,rz,.7)
        # palms, stones, plates
        for s in(-1,1):
            p=[(s*1.1,0,-.28),(s*1.16,.5,-.28),(s*1.1,1.0,-.26),(s*.98,1.4,-.22)] if s<0 else [(1.1,0,-.28),(1.2,.4,-.28),(1.18,.86,-.26)]
            tube(p,[.075,.06,.05],'bark','#a07850',9,sm=4);e=p[-1]
            for k in range(8):
                a=k*tau/8+.3
                with T(e[0],e[1],e[2],math.degrees(a)):grid(lambda u,v:((u-.5)*.17*sin(pi*min(1,v*.95+.05))**.6,.12*sin(v*pi)-.24*v*v,v*.44+abs(u-.5)*.05),5,9,'leaf',['#4a9a3a','#5cb048'][k%2],flip=True)
            for k in range(2):sph(e[0]+.06*(k*2-1),e[1]-.05,e[2]+.06,.055,'bark','#6a4428',n=10)
        for i in range(6):lathe(1.08,.0+.022*i,.42,[(0,0),(.1,0),(.17,.02),(.165,.028),(.1,.012),(0,.012)],'gloss',['#58c0b0','#fff4dc','#f8a040'][i%3],22)
        for x,z,r in((-1.2,.34,.12),(-.9,.5,.09),(.84,.5,.08),(1.34,.2,.11)):blob(x,r*.5,z,r,'rock',RL,amp=.25,n=12,seed=x*5)
        sign('MILD',-.86,.22,.47,.3,.16,.085,'#c89050','#5e2418',ry=8,rx=-6);cyl(-.86,0,.44,.02,.2,'oak',WD,n=7)

def L_igloo():
    # a waterfall that stopped to listen, and the bear who caught lunch first
    with T(0,0,-.05,s=.93):
        IA='#4a9ce0';IB='#2f7fd0';IC='#78bcf0';SN='#f4faff'
        # cliff
        for i in range(9):
            x=-1.2+i*.3;h=1.7+.5*sin(i*.9+.6);blob(x,h*.45,-.42,.42,'rock',['#7a8ea4','#8a9eb2'][i%2],sx=.62,sy=h*1.15,sz=.6,amp=.12,n=16,seed=i);blob(x,h*.93,-.38,.22,'snow',SN,sx=1.05,sy=.62,sz=1.2,amp=.12,n=14,seed=i)
        # frozen cascade in three ledges
        for j,(y0,y1,w,z0,z1) in enumerate(((1.32,2.1,.62,-.22,-.05),(.72,1.34,.82,-.02,.12),(.0,.74,1.02,.12,.26))):
            n=int(w*2/.085)
            for i in range(n):
                x=-w+2*w*(i+.5)/n+.02*sin(i*3);d=.03*sin(i*2.1);c=[IA,IB,IC][i%3];l=y0+.12*abs(sin(i*1.7))*(j<2)
                tube([(x*.94,y1-.02,z0-.12),(x*.97,y1+.02,z0+.06+d),(x,y1-.12,z1+d),(x,(y0+y1)/2,z1+.02+d),(x*1.01,l,z1+d)],[.05,.062,.06,.052,.03 if j<2 else .07],'glassd',c,8,sm=3)
            for i in range(int(w*9)):x=-w+2*w*(i+.5)/int(w*9);blob(x,y1+.03,z0-.02,.1,'snow',SN,sy=.5,amp=.2,n=9,seed=i+j)
        for i in range(12):x=R.uniform(-.75,.75);cyl(x,1.12+R.random()*.14,.0,.003,.22,'glassd',IC,r2=.024,n=7)
        # plinth
        for k in range(9):
            a=(k/8-.5)*2.4;box(sin(a)*.52,.0,.1+cos(a)*.34,.24,.22,.2,'glassd',[IA,IC][k%2],.03,ry=math.degrees(a))
        cyl(0,.2,.12,.52,.06,'snow',SN,n=26)
        # ice bear
        B='#d4f2ff';Bd='#bce8fc'
        with T(0,.24,.14,-6):
            blob(0,.42,0,.4,'glassd',B,sy=1.12,sz=.88,amp=.02,n=24);blob(0,.4,.16,.28,'glassd','#e4f7ff',sy=1.1,sz=.8,amp=.01,n=18)
            with T(0,.98,.06,6,-4):
                sph(0,0,0,.29,'glassd',B,sx=1.1,n=24);sph(0,-.08,.22,.145,'glassd','#e4f7ff',sx=1.2,sy=.85,n=18);sph(0,-.02,.36,.05,'gloss','#2a4a6a',sx=1.3,n=12);eyes(0,.08,.255,.26,.48,'#1a2a3a');tube([(-.07,-.14,.33),(0,-.17,.35),(.07,-.14,.33)],.012,'gloss','#2a4a6a',5,sm=3)
                for k in(-1,1):sph(k*.21,.24,-.02,.1,'glassd',Bd,sz=.6,n=14);sph(k*.21,.24,.03,.06,'glassd','#e4f7ff',sz=.5,n=12)
                lathe(0,.24,.0,[(.2,0),(.2,.04),(.13,.05),(.12,.12),(0,.14)],'snow',SN,18)
            for k in(-1,1):
                blob(k*.27,.1,.2,.2,'glassd',Bd,sx=.85,sy=.75,sz=1.3,amp=.02,n=16);[sph(k*.27+q*.075,.08,.45,.04,'glassd','#e4f7ff',n=8) for q in(-1,0,1)]
                tube([(k*.32,.68,.06),(k*.46,.52,.24),(k*.26,.5,.42)],[.12,.11,.1],'glassd',B,10,sm=4);sph(k*.25,.5,.43,.11,'glassd',Bd,n=14)
            # the fish is not ice at all
            with T(.02,.56,.52,0,0,10):
                sph(0,0,0,.17,'glaze','#ff8a3a',sx=1.7,sy=.95,sz=.6,n=20);sph(-.06,-.05,.02,.14,'glaze','#ffd8a0',sx=1.6,sy=.7,sz=.62,n=16);ext(.36,0,0,[(-.1,0),(.1,.16),(.05,0),(.1,-.16)],.03,'glaze','#f06a28',back=True);ext(.0,.17,0,[(-.12,-.03),(.12,-.03),(.06,.08)],.025,'glaze','#f06a28',back=True);sph(-.19,.04,.075,.036,'gloss','#ffffff',n=10);sph(-.2,.04,.105,.018,'gloss','#17121c',n=7);tor(-.29,-.01,0,.028,.012,'glaze','#f06a28',rz=90,n=10,m=5);[tube(arcp(-.02+q*.09,0,.095,.06,-60,60,5),.007,'glaze','#f06a28',4) for q in range(3)]
        # snow, a picnic kettle and a flag, little fishing hole
        for i in range(16):x=-1.42+i*.19;blob(x,.02,.26+.14*sin(i*2.3)+(.1 if abs(x)>.7 else .2),.14+.06*abs(sin(i*1.9)),'snow',SN,sy=.55,amp=.15,n=12,seed=i)
        for s,h,r in((-1,.5,.11),(-1.22,.34,.08),(1.12,.44,.1),(1.3,.6,.12)):crys(s,0,.12,r,h,IA,rx=8,rz=-8*s,n=6);crys(s*1.04+.06,0,.2,r*.7,h*.6,IC,rx=14,rz=-20*s,n=6)
        with T(1.05,.06,.42):cyl(0,0,0,.17,.03,'glassd','#2a5a8a',n=20);tor(0,.03,0,.18,.035,'snow',SN,n=20,m=7);tube([(.2,.0,-.06),(.12,.55,-.02),(-.02,.72,.02)],.012,'oak',WD,6,sm=3);tube([(-.02,.72,.02),(0,.03,.0)],.004,'fabric','#ffffff',4);sph(0,.06,0,.035,'glaze',RD,n=8)
        with T(-1.02,.08,.44):lathe(0,0,0,[(0,0),(.12,.01),(.14,.08),(.1,.16),(0,.18)],'gloss','#e84a3a',18);sph(0,.2,0,.025,'gloss','#ffffff',n=8);tube([(.12,.08,0),(.2,.12,0),(.23,.17,0)],[.025,.015],'gloss','#e84a3a',7);tor(0,.18,0,.09,.01,'chrome',CH,rx=90,n=16,m=5)

def L_underwater():
    # the Soggy Biscuit went down with all jam aboard
    with T(0,0,-.02,s=.88):
        WD1='#8a6a4a';WD2='#6e5238';MO='#5a8a5a';BAR='#d8d0bc'
        with T(-.02,.0,-.18,0,-7,11):
            def hull(t,h):# t 0 aft .. 1 stem
                w=max(0,1-t**2.4)**.7*.52+.02;x=-1.15+t*(2.1+.38*h);y=.02+1.15*h+.55*h*t**2.4+(.12*t**3)*(1-h);return(x,y,w*(.25+.75*h**.55))
            for s in(1,-1):
                for j in range(7):
                    k=26
                    if s<0 and j<5:continue
                    grid(lambda u,v:(lambda p:(p[0],p[1],s*p[2]))(tuple(np.array(hull(u,(j+v*.97)/7))+np.array([0,0,.022*(1-v)]))),k,3,'weather',[WD1,WD2,'#7a5c40'][j%3],flip=s<0,both=s<0 or j==6)
                tube([(lambda p:(p[0],p[1]+.02,s*p[2]))(hull(i/18,1)) for i in range(19)],.045,'weather','#5a4030',8);tube([(lambda p:(p[0],p[1],s*(p[2]+.02)))(hull(i/18,.7)) for i in range(19)],.03,'weather','#c89a48',7) if s>0 else None
            tube([(lambda p:(p[0]+.03,p[1],0))(hull(1,h/8)) for h in range(9)]+[(1.52,1.98,0)],.055,'weather','#5a4030',9)
            grid(lambda u,v:(lambda p:(p[0],p[1]-.02,(v*2-1)*p[2]))(hull(u,.88)),18,5,'weather','#a08058',flip=True)
            # broken aft edge
            for i in range(8):h=(i+.5)/8;p=hull(0,h);[box(p[0]-.06,p[1]-.05,s*p[2]*.9,.2+.12*abs(sin(i*2.4+s)),.1,.04,'weather',[WD1,WD2][i%2],.01,rz=R.uniform(-9,9)) for s in(-1,1)]
            # portholes with a lodger
            for t,r in((.28,.2),(.62,.13)):
                p=hull(t,.46)
                with T(p[0],p[1],p[2]+.035,14*t,16):
                    cyl(0,0,-.04,r,.05,'emit' ,'#ffb84a' if r<.15 else '#0e3a4a',rx=90,n=26);tor(0,0,.02,r,.038,'brass',BR,rx=90,n=30,m=8);[sph(r*cos(a),r*sin(a),.055,.018,'brass','#f0c858',n=7) for a in [q*tau/8 for q in range(8)]]
                    if r>.15:# octopus plush looks out
                        sph(0,.01,.03,.13,'fabric','#ff7a9a',n=18);eyes(0,.03,.145,.15,.42);tube([(-.04,-.045,.155),(0,-.06,.16),(.04,-.045,.155)],.008,'fabric','#7a2a4a',5,sm=2);[tube([(q*.09,-.08,.06),(q*.13,-.17,.12),(q*.17+.02,-.28,.1),(q*.2+.05*(1 if q>0 else -1),-.3,.16)],[.035,.03,.016],'fabric','#ff7a9a',8,sm=4) for q in(-1.2,-.4,.4,1.2)]
            # mast stump, rag, figurehead spoon
            cyl(-.35,1.0,0,.075,1.06,'weather',WD1,n=14);tube([(-.85,1.82,.04),(.2,1.9,.04)],.035,'weather',WD2,8);grid(lambda u,v:(-.78+u*.9,1.84-(.66+.12*sin(u*13)+.08*sin(u*29))*v,.05+.09*sin(u*7+v*3)*v),20,8,'fabric','#d8d0b8',both=True);ext(-.34,1.5,.13,reg(5,.13,90,.06),.02,'fabric',RD)
            sph(1.58,2.0,0,.1,'gold',GO,sy=1.3,sz=.5,n=16);tor(1.2,1.5,.22,.07,.02,'iron',IR,rx=90,n=16,m=6)
            for i in range(12):p=hull(.08*i+.03,.12+.1*(i%3));lathe(p[0],p[1],p[2]+.03,[(.045,0),(.02,.05),(.014,.05),(.01,.02)],'stone',BAR,8,rx=74)
            for i in range(7):p=hull(.13*i+.05,.98);leaf(p[0],p[1]+.03,p[2],.34,.07,i*30,55,MO,.2,fam='leaf',n=6)
        # anchor
        with T(1.02,.02,.32,-18,-14,8):
            cyl(0,.05,0,.03,.6,'rust','#8a5a40',n=10);tor(0,.7,0,.06,.018,'rust','#8a5a40',rx=90,n=16,m=6);box(0,.52,0,.32,.045,.045,'rust','#8a5a40',.015);tube(arcp(0,.32,0,.28,200,340,14),.032,'rust','#8a5a40',9);[ext(s*.27,.24,0,[(-.06,-.02),(.06,-.02),(0,.11)],.05,'rust','#8a5a40',rz=-s*24,back=True) for s in(-1,1)]
            tube([(0,.72,0),(.12,.85,-.1),(.2,1.1,-.3)],.014,'straw','#c8b890',6,sm=4)
        # treasure
        with T(-.42,.0,.42,-8):
            box(0,0,0,.52,.24,.32,'walnut','#7a4a2a',.02);[box(q*.18,-.002,0,.05,.25,.335,'brass',BR,.008) for q in(-1,1)]
            with T(0,.24,-.16,0,-58):grid(lambda u,v:((u-.5)*.52,.13*sin(pi*v),.32*(1-cos(pi*v))/2),6,9,'walnut','#8a5632',both=True,flip=True);[grid(lambda u,v:(q*.18+(u-.5)*.05,.142*sin(pi*v)+.004,.33*(1-cos(pi*v))/2),2,9,'brass',BR,flip=True) for q in(-1,1)]
            blob(0,.23,.0,.2,'gold',GO,sx=1.15,sy=.4,sz=.7,amp=.2,f=5,n=14)
            for i in range(24):a=i*2.4;q=((i+.5)/24)**.5;cyl(.23*q*sin(a),.27+.05*(1-q),.13*q*cos(a),.036,.01,'gold',['#ffd048',GO][i%2],rx=R.uniform(-40,40),rz=R.uniform(-40,40),n=12)
            for x,z,c in((-.1,.04,'#e82a4a'),(.08,-.02,'#2ab0e8'),(.0,.09,'#58d048')):crys(x,.3,z,.035,.07,c,rx=20,n=6)
            lathe(.14,.29,.02,[(0,0),(.05,0),(.055,.09),(.045,.1)],'syrup','#d82848',12);cyl(.14,.39,.02,.05,.02,'fabric','#fff4dc',n=12)
        for i in range(9):cyl(-.75+i*.1,.004,.52+.04*sin(i*3),.034,.01,'gold','#ffd048',n=12)
        # coral, weed, sand, bubbles, starfish
        def coral(x,z,s,c,seed):
            rr=random.Random(seed)
            def br(p,d,l,r,k):
                q=(p[0]+d[0]*l,p[1]+d[1]*l,p[2]+d[2]*l);tube([p,q],[r,r*.8],'fabric',c,7);sph(*q,r*.86,'fabric',c,n=7)
                if k:
                    for w in(-1,1):e=np.array([d[0]+w*rr.uniform(.35,.7),d[1],d[2]+rr.uniform(-.3,.3)]);e/=np.linalg.norm(e);br(q,e,l*.78,r*.78,k-1)
            br((x,0,z),(0,1,0),.2*s,.05*s,3)
        coral(-1.22,.2,1.25,'#ff6a5a',1);coral(1.3,.02,1.35,'#ff9a3a',2);coral(.5,.46,.75,'#e85ab8',3);coral(-.95,.46,.6,'#ffd048',5)
        for x,z,h in((-1.36,-.1,1.2),(-1.2,-.2,1.5),(1.42,-.25,1.3),(1.24,-.34,1.0),(.22,.46,.4),(-1.45,.12,.7)):
            for k in range(3):grid(lambda u,v:(x+.07*k+(u-.5)*.075*(1-v*.8)+.07*sin(v*7+k*2+x),h*(1-.16*k)*v,z+.05*k+.05*cos(v*6+k)),3,12,'leaf',['#4aa86a','#3a8a5a','#6ac070'][k])
        for i in range(10):blob(-1.3+i*.29,-.01,.3+.1*sin(i*2),.2,'sandst','#e8d0a0',sy=.28,amp=.12,n=12,seed=i)
        ext(.72,.06,.5,reg(5,.11,80,.05),.04,'fabric','#ff8a4a',.015,rx=-80,back=True)
        for i in range(14):sph(-.55+.2*sin(i*2.1)+.02*i,.9+i*.11,.32-.02*i,.025+.03*abs(sin(i*1.4)),'glassd','#d4f4ff',n=9)

def L_spacegalley():
    # the best view in the galaxy is over the washing-up
    with T(0,0,-.1):
        WH='#e4e9f0';DG='#4a5264';BL='#38b8ff'
        box(0,0,-.34,2.5,.5,.36,'plastic',DG,.04);C=1.36;Rr=.92
        ext(0,C,-.42,[(-1.3,-.95),(1.3,-.95),(1.3,.55),(.95,.98),(-.95,.98),(-1.3,.55)],.22,'plastic',WH,.05,back=True,holes=[[(Rr*cos(a),Rr*sin(a)) for a in [tau*i/44 for i in range(44)]]])
        cyl(0,C,-.52,.95,.03,'emit','#0a0c2a',rx=90,n=44)
        for i in range(46):a=i*2.4;q=.86*((i+.5)/46)**.5;sph(q*sin(a),C+q*cos(a),-.482,.006+.011*abs(sin(i*2.7)),'emit',['#ffffff','#ffe8a0','#a8d8ff'][i%3],n=5)
        for x,y,r,c in((-.5,.42,.2,'#2a1458'),(.52,-.4,.26,'#1c1c5a')):cyl(x,C+y,-.486,r,.006,'emit',c,rx=90,n=20)
        # planet pudding with its ring of toast crumbs
        with T(.06,C+.02,-.24,0,14,-20):
            cs=['#ff9a5a','#ffd08a','#f07a4a','#ffe4b0','#e86a4a','#ffc078','#ff9a5a','#ffd08a'];n=8
            for i in range(n):a0,a1=pi*i/n,pi*(i+1)/n;lathe(0,0,0,[(.40*sin(a0+(a1-a0)*k/4),-.40*cos(a0+(a1-a0)*k/4)) for k in range(5)],'glaze',cs[i],34,hard=181)
            for r0,r1,c in((.5,.58,'#ffe8b8'),(.6,.7,'#f8a8d0'),(.72,.76,'#a8e0ff')):lathe(0,0,0,[(r0,-.012),(r1,-.012),(r1,.012),(r0,.012),(r0,-.012)],'gloss',c,56)
            for i in range(40):a=i*2.4;q=.5+.26*((i*7)%10)/10;sph(q*sin(a),.022,q*cos(a),.016,'food',['#ffffff','#e8a050'][i%2],n=6)
        sph(-.6,C+.5,-.36,.1,'glaze','#8ae0c0',n=16);sph(.62,C-.42,-.36,.07,'glaze','#b890f8',n=14)
        # frame rings and bolts, bulging glass
        tor(0,C,-.3,.95,.075,'chrome','#c8d0dc',rx=90,n=56,m=12);tor(0,C,-.24,.88,.022,'emit',BL,rx=90,n=56,m=7);[cyl(.95*sin(a),C+.95*cos(a),-.24,.03,.04,'steel',DG,rx=90,n=6) for a in [tau*(i+.5)/16 for i in range(16)]]
        with T(0,C,-.3,rx=90):lathe(0,0,0,[(.9*cos(t),.4*sin(t)) for t in [pi/2*i/8 for i in range(9)]],'glass','#cfe8ff',44)
        # side lockers with ducts
        for s in(-1,1):
            box(s*1.2,.5,-.2,.22,1.3,.2,'plastic',DG,.03);[box(s*1.2,.62+.2*k,-.09,.13,.1,.015,'emit',['#ff5a6a','#ffc83a','#4ae08a','#38b8ff','#c878ff'][(k+(s>0)*2)%5],.01) for k in range(5)]
            tube([(s*1.2,1.8,-.2),(s*1.2,1.98,-.2),(s*1.08,2.14,-.26),(s*.9,2.22,-.34)],.07,'plastic','#f08a3a',12,sm=5);[tor(s*1.2,1.84+.05*k,-.2,.072,.012,'plastic','#c86a24',n=16,m=5) for k in range(3)]
        # desk
        with T(0,0,.1):
            ext(0,.4,0,[(-1.14,-.02),(-.78,-.3),(.78,-.3),(1.14,-.02),(1.1,.16),(-1.1,.16)],.74,'plastic',WH,.05,rx=-90);ext(0,.03,0,[(-1.18,-.03),(-.8,-.33),(.8,-.33),(1.18,-.03),(1.12,.18),(-1.12,.18)],.07,'plastic',DG,.02,rx=-90)
            box(0,.36,.3,1.5,.05,.02,'emit',BL,.006);txt('GALLEY 7',0,.5,.305,.11,'paint','#3a4a6a',.014,'crumb-bold');[box(s*.6,.14,.3,.24,.16,.02,'plastic',DG,.02) for s in(-1,1)];[sph(s*.6,.22,.32,.025,'chrome',CH,n=8) for s in(-1,1)]
            with T(0,.77,.06,0,22):
                for s,c in((-1,'#0c3a40'),(1,'#3a1440')):box(s*.52,.02,-.02,.5,.03,.24,'plastic',DG,.015);box(s*.52,.045,-.02,.44,.012,.19,'emit',c,.004)
                tube([(-.7+.36*i/12,.065,-.02+.06*sin(i*1.1)) for i in range(13)],.008,'emit','#4affc0',5);tor(.46,.06,-.02,.07,.008,'emit','#ffd040',n=18,m=5);tor(.46,.06,-.02,.035,.007,'emit','#ff7ac8',n=14,m=5);sph(.6,.065,.0,.018,'emit','#ff5a5a',n=7)
                for i in range(15):box(-.2+(i%5)*.1,.02,-.1+(i//5)*.085,.07,.045,.055,'gloss',['#ff5a6a','#ffc83a','#4ae08a','#38b8ff','#f4f4f4'][(i*2+i//5)%5],.012)
            for s in(-1,1):tube([(s*.88,.74,.02),(s*.9,.98,.0)],.018,'chrome',CH,8);sph(s*.9,1.0,.0,.055,'gloss',['#ff5a6a','#ffc83a'][s>0],n=14)
            cup(-1.0,.77,-.08,.8,'#ffffff',BL,saucer=False)
        # astronaut lunch drifts by
        with T(.78,.0,.5,-20):box(0,0,0,.36,.26,.22,'gloss','#f08a3a',.05);tube([(-.1,.26,0),(-.08,.34,0),(.08,.34,0),(.1,.26,0)],.018,'gloss',WH,7,sm=3);ext(0,.14,.115,reg(5,.07,90,.035),.012,'paint','#ffffff')
        with T(-.8,.02,.52,25,0,0):tube([(-.12,.045,0),(.12,.045,0)],[.05,.045],'foil','#d0d8e4',10);cyl(.12,.045,0,.025,.05,'gloss','#ff5a6a',rz=-90,n=10);txt('SOUP',0,.03,.05,.035,'paint','#3a4a6a',.008)
        [sph(-.3+.24*i,.035,.52,.035,'glaze','#8ad848',n=9) for i in range(3)]

def shingle(fn,rows,n,fam,cols,h=.03):
    for j in range(rows):tiles(lambda u,v:fn((u),(j+v*1.25)/rows),n,1,cols,fam,gap=.06,h=h,shift=j%2==0)
def L_treehouse():
    # Old Barkley: two bedrooms, one bucket
    with T(0,0,-.02,s=.95):
        BK='#8a6446';BD='#6e4e36';LF=['#5a9a3a','#6cb048','#4a8a34','#7cc054']
        def tr(u,v):
            a=tau*u+pi;r=(.50+.34*(1-v)**5+.13*v**5)*(1+.055*sin(a*7+v*2)+.03*sin(a*13-v*5)+(.17*(1-v)**4)*sin(a*5+1));return(sin(a)*r-.06*sin(v*3),2.12*v,cos(a)*r*.86-.18)
        grid(tr,80,18,'bark',BK,flip=True)
        for k,(a,l) in enumerate(((-1.0,.5),(-.35,.32),(.5,.32),(1.15,.5),(1.6,.5),(-1.6,.5))):tube([(sin(a)*.55,.22,-.18+cos(a)*.45),(sin(a)*.8,.08,-.18+cos(a)*.62),(sin(a)*(.8+l),.0,-.18+cos(a)*(.62+l*.35))],[.14,.1,.03],'bark',BD,9,sm=4)
        # crown of leaves
        for i,(x,y,z,r) in enumerate(((0,2.24,-.3,.4),(-.5,2.12,-.3,.36),(.5,2.14,-.28,.36),(-.9,2.0,-.3,.27),(.92,2.02,-.3,.26),(-.24,2.3,.0,.24),(.3,2.28,.02,.24))):
            blob(x,y,z,r,'leaf',LF[i%4],sy=.6,amp=.16,f=2.6,n=20,seed=i)
            for k in range(16):a=k*2.4;t=.35+1.3*((k+.5)/16);leaf(x+r*.95*sin(t)*sin(a),y+r*.58*cos(t),z+r*.95*sin(t)*cos(a),.17,.1,math.degrees(a),-40+math.degrees(t)*.5,LF[(k+i)%4],.7)
        [sph(x,y,z,.05,'glaze',RD,n=10) for x,y,z in((-.62,2.02,.05),(.1,2.18,.24),(.62,2.06,.04),(-.2,2.26,.22),(.9,1.94,-.06))]
        # front door
        zf=.36
        ext(0,.12,zf,arch(.6,.92),.1,'stone','#a89a88',.02);ext(0,.12,zf+.04,arch(.48,.82),.06,'paint','#d8482c',.015);[box(q*.12,.14,zf+.075,.012,.68-.14*abs(q),.006,'paint','#a83220',.001) for q in(-1,0,1)];ext(0,.66,zf+.075,[(.1*cos(a),.1*sin(a)) for a in [tau*i/16 for i in range(16)]],.02,'emit','#ffd060',.004);[box(0,.655,zf+.085,.2,.014,.012,'paint','#a83220',.002,rz=q) for q in(0,90)];sph(.16,.48,zf+.085,.028,'brass',BR,n=10)
        box(0,0,zf+.14,.76,.1,.26,'stone','#b8aa98',.03);box(.0,.1,zf+.13,.4,.02,.16,'straw','#d8b060',.006);sign('KNOCK',0,1.13,zf+.05,.36,.13,.055,'#c89050','#4a2a18',rx=-4,rz=3)
        # round window with shutters, attic window
        def win(x,y,z,r,ry,sh=True):
            with T(x,y,z,ry,-4):
                cyl(0,0,-.04,r*1.0,.05,'emit','#ffca58',rx=90,n=20);tor(0,0,.01,r,.03,'oak',TN,rx=90,n=24,m=8);[box(0,-r,.012,.022,r*2,.018,'oak',TN,.004) if q else box(0,-.011,.012,r*2,.022,.018,'oak',TN,.004) for q in(0,1)]
                if sh:[(ext(k*(r+.1),0,.02,[(-.07,-r*.9),(.07,-r*.9),(.07,r*.9),(-.07,r*.9)],.025,'paint','#3a8a9a',.006,ry=k*-18),ext(k*(r+.1),0,.036,reg(4,.035),.01,'paint','#ffe8b0',ry=k*-18)) for k in(-1,1)];box(0,-r-.08,.06,r*2.1,.07,.09,'oak',WD,.012);[blob(-r*.8+q*r*.4,-r+.02,.07,.035,'fabric',['#ff6a8a','#ffd048','#ffffff'][q%3],amp=.2,f=6,n=8,seed=q) for q in range(5)]
        win(-.02,1.56,.24,.15,0)
        # balcony on the right with ladder pegs
        with T(.86,1.18,.0):
            for i in range(6):box(-.34+i*.135,0,.0,.125,.045,.6,'oak',[TN,'#c89858'][i%2],.008)
            tube([(-.3,-.02,.2),(-.42,-.42,.05)],.035,'bark',BD,7);tube([(.3,-.02,.2),(-.36,-.5,.0)],.04,'bark',BD,7)
            for x,z in((-.36,.28),(.0,.28),(.38,.28),(.38,-.24)):cyl(x,.03,z,.024,.36,'bark',BK,n=8);sph(x,.4,z,.032,'oak',TN,n=8)
            for y in(.2,.34):tube([(-.36,y,.28),(.38,y,.28),(.38,y,-.24)],.014,'straw','#e8d0a0',6)
            cyl(-.12,.045,-.04,.07,.13,'bark',BD,n=10);cup(.12,.05,.05,.7,'#fff8f0',RD);swag=[(-.36+.74*i/8,.34-.09*(1-(i/4-1)**2),.3) for i in range(9)];[ext(p[0],p[1]-.09,p[2],[(-.035,.08),(.035,.08),(0,0)],.008,'fabric',['#f04a5a','#ffd048','#4aa8e8','#6ac050'][i%4],.002) for i,p in enumerate(swag)]
        win(.56,1.52,.07,.11,48,False)
        # bucket lift
        tube([(.4,1.96,-.1),(.9,2.06,.06),(1.36,2.0,.16)],[.08,.06,.045],'bark',BK,9,sm=4)
        with T(1.28,1.84,.15):
            cyl(0,0,-.03,.075,.06,'oak',TN,rx=90,n=20);cyl(0,0,-.04,.02,.08,'iron',IR,rx=90,n=10);tube([(0,0,.04),(0,.16,.0)],.014,'iron',IR,6)
            for s,l in((1,1.2),(-1,.62)):tube([(s*.075,0,0),(s*.075,-l,0)],.01,'straw','#e8d0a0',5)
            tube([(.075*cos(a),.075*sin(a),0) for a in [pi*i/8 for i in range(9)]],.01,'straw','#e8d0a0',5)
            with T(.075,-1.62,0):lathe(0,0,0,[(0,0),(.13,0),(.17,.24),(.18,.24),(.18,.26),(.15,.26),(.13,.05)],'oak','#b87840',20);[tor(0,y,0,.13+.04*y/.24,.012,'iron',IR,n=20,m=5) for y in(.05,.2)];tube([(-.165,.24,0),(-.1,.42,0),(0,.46,0),(.1,.42,0),(.165,.24,0)],.01,'iron',IR,5,sm=3);[apple(.08*sin(k*2.1),.26+.02*k,.08*cos(k*2.1),.07,['#d83428','#a8c83a','#f0b030'][k%3]) for k in range(4)]
            blob(-.075,-.7,0,.09,'fabric','#c8a878',sy=1.2,amp=.05,n=12)
        # rope bridge heading off left
        for z in(-.3,.12):cyl(-1.12,0,z,.06,1.42,'bark',BD,n=10);sph(-1.12,1.44,z,.07,'oak',TN,n=10);[tor(-1.12,1.3+.03*k,z,.064,.014,'straw','#e8d0a0',n=12,m=5) for k in range(3)]
        for i in range(9):
            t=i/8;x=-.5-.66*t;y=1.12-.18*sin(pi*t);box(x,y,-.09,.07,.025,.42,'oak',[TN,'#c08a50'][i%2],.006,rz=8*cos(pi*t));[tube([(x,y+.02,z),(x,y+.3+.06*abs(t-.5),z)],.007,'straw','#e8d0a0',4) for z in(-.3,.12)]
        for z in(-.3,.12):tube([(-.5-.66*t,1.44-.16*sin(pi*t),z) for t in [i/8 for i in range(9)]],.013,'straw','#e8d0a0',5);tube([(-.5-.66*t,1.13-.18*sin(pi*t),z) for t in [i/8 for i in range(9)]],.012,'straw','#e8d0a0',5)
        # mushrooms, letterbox, lantern
        for x,z,h,r,c in((-.72,.44,.2,.13,'#d8482c'),(-.55,.5,.12,.08,'#f0a030'),(.72,.46,.15,.1,'#d8482c')):cyl(x,0,z,r*.35,h,'food','#f4e8d0',n=10);lathe(x,h-.01,z,[(r*.4,-.01),(r,0),(r*.95,.04),(r*.5,.08),(0,.095)],'glaze',c,18);[sph(x+r*.6*sin(k*2),h+.06,z+r*.6*cos(k*2),.016,'food','#fff4dc',n=6) for k in range(4)]
        with T(-1.08,0,.38,18):cyl(0,0,0,.03,.52,'oak',WD,n=8);box(0,.5,0,.18,.13,.26,'gloss','#3a8ac8',.03);box(0,.56,.13,.11,.02,.01,'paint','#16243a',.002);box(.1,.56,-.04,.015,.14,.03,'gloss',RD,.004)
        with T(.44,.86,.42):tube([(-.08,.1,-.1),(0,.16,0),(0,.1,0)],.012,'iron',IR,5,sm=3);cyl(0,-.06,0,.045,.13,'emit','#ffc040',n=10);lathe(0,.06,0,[(.065,0),(0,.05)],'iron',IR,8);cyl(0,-.075,0,.055,.02,'iron',IR,n=8)

def L_oasis():
    # tallest bakery in the dunes; the camels are at lunch
    with T(.03,0,-.12,s=.9):
        SA='#e0b078';SB='#c8935c';BL='#2a8a9a'
        lathe(-.25,0,-.12,[(.86,0),(.84,.06),(.8,.5),(.72,1.0),(.6,1.5),(.5,1.86),(.52,1.9),(.52,1.98),(.44,1.98),(.42,1.9)],'sandst',SA,44,wob=.012)
        for y,r in((.62,.79),(1.24,.665),(1.7,.55)):
            tor(-.25,y,-.12,r,.03,'sandst',SB,n=44,m=7);n=int(r*30)
            for i in range(n):
                a=tau*i/n
                if cos(a)>-.35 and not(y<1 and abs(sin(a))<.62 and cos(a)>0):ext(-.25+sin(a)*(r-.018),y+.09,-.12+cos(a)*(r-.018),reg(3,.05,90 if i%2 else -90),.02,'gloss',[BL,'#d8583a'][i%2],.004,ry=math.degrees(a),rx=-9)
        for i in range(10):a=tau*i/10;box(-.25+sin(a)*.48,1.96,-.12+cos(a)*.48,.15,.13,.09,'sandst',SA,.02,ry=math.degrees(a))
        lathe(-.25,1.95,-.12,[(.4,0),(.36,.16),(.22,.28),(.08,.34)],'sandst',SB,28);cyl(-.25,2.26,-.12,.06,.08,'brass',BR,n=14);sph(-.25,2.38,-.12,.045,'brass',BR,n=12)
        # oven mouth
        with T(-.25,0,0):
            for i in range(11):
                a=pi*(i+.5)/11
                with T(cos(a)*.38,.62+sin(a)*.38,.68-.1*sin(a),0,-8*sin(a),math.degrees(a)-90):box(0,-.06,-.06,.115,.14,.2,'gloss' if i%2 else 'sandst',[SB,BL][i%2],.015)
            ext(0,.3,.6,arch(.68,.66),.06,'emit','#8a2408',.01);box(0,.24,.68,.92,.07,.26,'sandst',SB,.02);fire(0,.32,.66,.5,.42,7,.03)
            for i,(x,z) in enumerate(((-.24,.74),(0,.78),(.24,.74))):cyl(x,.31,z,.11,.028,'bread','#e0a050',n=20,b=.012);[cyl(x+.05*sin(k*2.1),.335,z+.05*cos(k*2.1),.018,.006,'bread','#8a4a1c',n=7) for k in range(3)]
            # breads stuck to the tower to bake
            for i,(a,y,r) in enumerate(((-.7,1.02,.72),(.62,1.05,.715),(-.32,1.4,.635),(.32,1.44,.625),(0,1.06,.71),(-1.1,.9,.74))):
                with T(sin(a)*r,y,-.12+cos(a)*r,math.degrees(a),-11):cyl(0,0,0,.115,.03,'bread',['#e0a050','#eab868'][i%2],rx=90,n=20,b=.014);[cyl(.06*sin(k*2.1+i),.06*cos(k*2.1+i),.028,.016,.006,'bread','#a8602c',rx=90,n=7) for k in range(4)]
        # tent cloth from the tower to two poles
        for x,z,h in((1.3,.28,1.46),(1.34,-.42,1.6)):cyl(x,0,z,.028,h,'oak',WD,n=9);sph(x,h+.03,z,.045,'brass',BR,n=10);tube([(x,h-.03,z),(x+.16,.0,z+.06)],.008,'straw','#e8d0a0',5)
        cl=['#d8402c','#fff0d0','#e89a28','#fff0d0'];n=8
        for i in range(n):
            def f(u,v):
                w=(i+u)/n;x=.18+1.13*w;zb=-.46+.76*v;y=(1.8-.2*w**.6*1.0)*(1)-.16*sin(pi*w)*(.6+.4*sin(pi*v))-(.02+.2*w)*v+.0;return(x,y-.03,zb)
            grid(f,4,9,'fabric',cl[i%4],both=True,flip=True,jit=.02);p=f(.5,1);ext(p[0],p[1]-.12,p[2]+.01,[(-.07,.125),(.07,.125),(.0,0)],.01,'fabric',cl[(i+2)%4],.002,back=True);sph(p[0],p[1]-.13,p[2]+.01,.018,'brass',BR,n=7)
        # saddlebags on a stand
        with T(.84,0,.02,-8):
            for s in(-1,1):tube([(s*.26,.0,.16),(s*.26,.62,0)],.025,'oak',WD,7);tube([(s*.26,.0,-.16),(s*.26,.62,0)],.025,'oak',WD,7)
            cyl(-.32,.62,0,.05,.64,'oak',WD,rz=-90,n=12)
            cs=['#a82a3a','#e8a030','#2a7a8a','#a82a3a','#f4e0b8','#a82a3a']
            for j in range(12):
                def g(u,v):t=(j+v)/12*2-1;return((u-.5)*.5,.69-.5*abs(t)**1.6,.24*math.copysign(min(1,abs(t)*1.7),t)+.0)
                grid(g,4,4,'quilt',cs[j%6],flip=True,both=True)
            for s in(1,):
                for k in(-1,1):blob(k*.14,.28,.27,.15,'fabric',['#a82a3a','#2a7a8a'][k>0],sy=1.1,sz=.6,amp=.04,n=16);box(k*.14,.33,.34,.2,.05,.03,'leather','#6a3a20',.01);sph(k*.14,.31,.37,.02,'brass',BR,n=8);[tube([(k*.14+q*.05,.15,.29),(k*.14+q*.05,.05,.3)],[.012,.02],'fabric','#e8a030',5) for q in(-1.5,-.5,.5,1.5)]
        # jars, brass pot, rug
        for i,(x,z,s,c) in enumerate(((-1.24,.02,1.15,'#c8683c'),(-1.05,.4,.85,'#d88850'),(-1.36,.34,.62,BL))):
            with T(x,0,z,s=s):lathe(0,0,0,[(0,0),(.12,0),(.22,.2),(.24,.34),(.17,.5),(.09,.56),(.09,.64),(.13,.68),(.1,.68),(.07,.6)],'clay' if i<2 else 'gloss',c,26);[tor(k*.15,.55,0,.07,.018,'clay' if i<2 else 'gloss',c,rx=90,n=14,m=6) for k in(-1,1)];tor(0,.34,0,.241,.012,'paint','#fff0d0',n=26,m=5);tor(0,.29,0,.236,.008,'paint',BL if i<2 else '#fff0d0',n=26,m=5)
        cyl(-1.24,.77,.02,.09,.01,'water','#8ad0e8',n=16)
        for i in range(10):box(-.02+i*.1,.0,.58,.1,.014,.34,'quilt',['#a82a3a','#e8a030','#a82a3a','#2a7a8a','#f4e0b8'][i%5],.004) if i<9 else None
        with T(.24,.015,.56):lathe(0,0,0,[(0,0),(.08,0),(.05,.03),(.12,.1),(.12,.16),(.06,.24),(.03,.28),(0,.33)],'brass',BR,22);tube([(.1,.1,0),(.2,.16,0),(.22,.27,0)],[.03,.014],'brass',BR,7,sm=3);tor(-.12,.16,0,.07,.013,'brass',BR,rx=90,n=14,m=6)
        for x,c in((.48,'#58b8a0'),(.62,'#e8a030')):lathe(x,.015,.58,[(0,0),(.03,0),(.045,.08),(.04,.08),(0,.06)],'gloss',c,12)

def tentacle(P,r,c,cs,sm=5,up=(0,0,1)):
    P=[np.array(p,float) for p in P];tube(P,r,'fabric',c,9,sm=sm-1);n=len(P)
    k=(n-1)*3
    for i in range(1,k):
        t=i/k*(n-1);j=min(n-2,int(t));p=P[j]+(P[j+1]-P[j])*(t-j);q=np.interp(i/k,np.linspace(0,1,len(r)),r);d=P[j+1]-P[j];d/=np.linalg.norm(d);u=np.array(up,float);u=u-d*(u@d);u/=np.linalg.norm(u)+1e-9;p=p+u*q*.86;sph(*p,q*.42,'fabric',cs,n=6)
def L_pirate():
    # Captain Calamaro hugs his savings
    KR='#e0527a';KS='#ffc0d0'
    blob(0,.04,-.12,1.18,'gold','#ffd040',sx=1.05,sy=.52,sz=.5,amp=.12,f=3,n=36,flat=-.02,seed=2)
    for i in range(84):
        a=i*2.39996;q=((i+.5)/84)**.5;x=1.24*q*sin(a);z=-.12+.62*q*cos(a);y=.04+.62*math.sqrt(max(0,1-q*q*.98));cyl(x,max(.0,y-.02),z,.05,.014,'gold',['#ffd048','#f0b030','#ffe07a'][i%3],rx=math.degrees(z+.12)*.6+R.uniform(-22,22),rz=-math.degrees(x)*.5+R.uniform(-22,22),n=12)
    # mast and sail rag, crossed spoon and fork flag
    cyl(-.05,.3,-.3,.085,2.06,'oak',WD,n=16);[tor(-.05,y,-.3,.092,.018,'iron',IR,n=18,m=6) for y in(.95,2.2)];sph(-.05,2.38,-.3,.09,'gold',GO,n=14)
    grid(lambda u,v:(.04+u*.72,1.86+v*.46-.05*u,-.3+.07*sin(u*7)),16,8,'fabric','#2a2834',both=True)
    with T(.4,2.07,-.21,6):
        for s in(-1,1):
            with T(0,0,0,rz=s*38):cyl(0,-.17,0,.012,.26,'fabric','#fff4e0',n=6);(sph(0,.13,0,.05,'fabric','#fff4e0',sy=1.3,sz=.3,n=12) if s<0 else [box(q*.028,.08,0,.014,.1,.014,'fabric','#fff4e0',.004) for q in(-1,0,1)]+[box(0,.07,0,.075,.03,.014,'fabric','#fff4e0',.004)])
    cyl(-.75,1.72,-.3,.04,1.4,'oak',WD,rz=-90,n=10)
    # the plush kraken
    with T(-.06,.0,-.02):
        blob(0,1.18,.0,.4,'fabric',KR,sy=1.28,sz=.88,amp=.04,n=30);sph(0,.86,.08,.38,'fabric',KR,sx=1.12,sy=.72,n=24);[ext(k*.34,1.52,-.02,[(0,-.12),(k*.22,.08),(k*.03,.2),(-k*.1,.1)],.05,'fabric','#c83a64',.015,back=True) for k in(-1,1)]
        eyes(0,.98,.40,.52,.38);[sph(k*.32,.84,.37,.07,'fabric','#ff8aa8',sz=.4,n=10) for k in(-1,1)];tube([(-.1,.82,.445),(0,.78,.455),(.1,.82,.445)],.018,'fabric','#7a1a3a',6,sm=3);[sph(.24*sin(k*2.4)*cos(k),1.42+.13*cos(k*1.7),.24+.05*sin(k),.04,'fabric',KS,sz=.5,n=8) for k in range(5)]
        lathe(.0,1.6,.04,[(0,0),(.33,-.02),(.35,.0),(.2,.05),(.17,.2),(0,.24)],'fabric','#2a2834',24,rx=6,hard=60);tor(0,1.66,.045,.2,.022,'fabric','#ffd048',n=24,m=6,rx=6);ext(0,1.75,.23,reg(5,.06,90,.028),.02,'fabric','#ffd048')
    # arms: round the mast, round the wheel, over the gold
    tentacle([(-.34,.8,.1),(-.62,.95,.14),(-.66,1.35,.0),(-.4,1.62,-.18),(-.05,1.7,-.18),(.1,1.8,-.32),(-.06,1.9,-.42),(-.18,2.0,-.3),(-.04,2.08,-.18),(.07,2.14,-.3)],[.13,.12,.1,.085,.07,.045,.02],KR,KS)
    tentacle([(.34,.78,.1),(.62,.86,.2),(.9,1.18,.2),(.98,1.4,.22),(.86,1.52,.3),(.72,1.42,.34),(.78,1.28,.36)],[.13,.12,.09,.07,.05,.02],KR,KS)
    tentacle([(-.3,.72,.25),(-.6,.52,.42),(-.95,.3,.42),(-1.28,.16,.32),(-1.36,.3,.26),(-1.22,.38,.3)],[.13,.12,.1,.08,.05,.02],KR,KS,up=(0,.6,1))
    tentacle([(.02,.7,.32),(.06,.5,.5),(-.14,.3,.58),(-.42,.18,.6),(-.5,.28,.6),(-.38,.34,.62)],[.12,.11,.09,.07,.045,.02],KR,KS,up=(0,.6,1))
    tentacle([(.24,.7,.26),(.42,.5,.44),(.66,.26,.56),(.96,.12,.5),(1.16,.2,.42),(1.08,.32,.42)],[.12,.11,.09,.07,.045,.02],KR,KS,up=(0,.6,1))
    # wheel
    with T(.9,.92,.2,-14,-12,8):
        tor(0,0,0,.36,.035,'walnut','#7a4426',rx=90,n=36,m=8);tor(0,0,.0,.3,.018,'brass',BR,rx=90,n=32,m=6);cyl(0,0,-.05,.09,.1,'walnut','#7a4426',rx=90,n=18);sph(0,0,.06,.045,'brass',BR,n=12)
        for k in range(8):a=k*tau/8;tube([(0,0,0),(.36*cos(a),.36*sin(a),0),(.42*cos(a),.42*sin(a),0),(.52*cos(a),.52*sin(a),0)],[.026,.02,.03,.026],'walnut','#8a5232',8);sph(.53*cos(a),.53*sin(a),0,.03,'walnut','#8a5232',n=7)
    # goblet, crown, gems, golden cutlery, chest
    for i in range(16):a=i*2.4+1;q=.5+.5*((i*7)%16)/16;x=1.1*q*sin(a);z=-.12+.56*q*abs(cos(a));crys(x,.06+.56*math.sqrt(max(0,1-q*q*.95)),z,.05,.1,['#e82a4a','#2ab0e8','#58d048','#c858e8'][i%4],rx=R.uniform(-30,40),rz=R.uniform(-40,40),n=6)
    with T(-.86,.4,.18,0,20,14):lathe(0,0,0,[(0,0),(.1,0),(.02,.04),(.02,.16),(.1,.24),(.11,.38),(.1,.38),(.08,.26)],'gold','#ffd868',22);[sph(.108*sin(k),.31,.108*cos(k),.02,'glaze',RD,n=8) for k in range(6)]
    with T(.38,.32,.42,10,24):tor(0,0,0,.14,.025,'gold','#ffd868',n=24,m=6);[ext(.14*sin(a),.02,.14*cos(a),[(-.045,0),(.045,0),(0,.13)],.015,'gold','#ffd868',ry=math.degrees(a),back=True) for a in [k*tau/7 for k in range(7)]]
    for x,z,ry,rz in((-1.1,.42,30,60),(.62,.52,-40,-64)):
        with T(x,.1,z,ry,0,rz):cyl(0,0,0,.018,.34,'gold','#ffe07a',n=8);sph(0,.4,0,.075,'gold','#ffe07a',sy=1.3,sz=.35,n=14)
    for i in range(18):cyl(-1.2+.14*i+.03*sin(i*3),.004,.46+.09*abs(sin(i*2)),.048,.012,'gold','#ffd048',n=12)

def shield(x,y,z,s,c1,c2,ry=0,rx=0,rz=0):
    p=[(-.26,.3),(-.13,.27),(0,.32),(.13,.27),(.26,.3),(.27,.02),(.2,-.18),(0,-.36),(-.2,-.18),(-.27,.02)]
    with T(x,y,z,ry,rx,rz,s):ext(0,0,0,[(a*1.1,b*1.1) for a,b in p],.05,'steel',ST,.015,back=True);ext(0,0,.03,p,.03,'gloss',c1,.01);ext(0,0,.045,[(0,.32),(.13,.27),(.26,.3),(.27,.02),(0,.02)],.015,'gloss',c2,.004);ext(0,0,.045,[(0,.02),(-.27,.02),(-.2,-.18),(0,-.36)],.015,'gloss',c2,.004);[sph(a*.98,b*.98,.05,.018,'brass',BR,n=6) for a,b in p]
def L_castle():
    # Smokey the hearth: feed him logs, he does the toast
    G='#3f9a68';GD='#2e7a52';GB='#e8d48a';SA='#a8a298';SB='#8c867c'
    # stone chimney breast
    for j in range(8):
        n=6 if j<6 else 4;w=2.5 if j<6 else 1.6
        for i in range(n):
            x=-w/2+w*(i+.5)/n+(.08 if j%2 else -.08)*(j<6);box(x,j*.27,-.34,w/n-.02,.255,.36+.04*((i+j)%2),'stone',[SA,SB,'#b4aea2'][(i*2+j)%3],.03)
    box(0,1.62,-.2,2.76,.14,.62,'oak',DW,.03);[ext(s*1.12,1.34,-.02,[(-.08,.28),(.08,.28),(.08,.1),(0,0),(-.08,.1)],.2,'oak',DW,.02) for s in(-1,1)]
    # hearth stones
    ext(0,.05,.12,[(-.86,-.44),(.86,-.44),(.96,.3),(-.96,.3)],.1,'stone',SB,.03,rx=-90)
    # throat and fire
    ext(0,.16,.0,arch(1.12,.98,16),.1,'emit','#7a1406',.01);fire(0,.2,.16,.74,.62,9,.12);[tube([(-.34+.1*k,.2,.1+.1*k),(.34-.08*k,.22+.06*(k%2),.26-.06*k)],.055,'bark','#6a4a34',8) for k in range(3)]
    # jaws
    with T(0,0,0):
        def lower(u,v):a=(u-.5)*pi*1.1;q=1-.32*v;return(sin(a)*.72*q,.10+.17*v+.02*cos(a*3),.02+cos(a)*.5*q)
        tube([(sin(a)*.66,.17,.02+cos(a)*.47) for a in [(i/16-.5)*pi*1.12 for i in range(17)]],[.12,.13,.13,.12],'fabric',G,12)
        for i in range(9):
            a=(i/8-.5)*2.3;h=.17+.07*(i in(1,7));lathe(sin(a)*.6,.24,.02+cos(a)*.43,[(.05,0),(.035,h*.6),(0,h)],'gloss','#fff8e4',9,hard=181,rx=-10)
        def upper(u,v):
            a=(u-.5)*pi*1.16;t=v;q=cos(t*pi/2)**.62;return(sin(a)*(.74-.06*t)*q,1.0+.42*sin(t*pi/2)+.06*cos(a)*(1-t),-.02+cos(a)*(.52)*q)
        grid(upper,44,14,'fabric',G)
        tube([(sin(a)*.72,1.0+.06*cos(a),-.02+cos(a)*.5) for a in [(i/18-.5)*pi*1.16 for i in range(19)]],[.09,.085,.08,.085,.09],'fabric',GD,10)
        grid(lambda u,v:(lambda a:(sin(a)*.7*v,.98,-.02+cos(a)*.48*v))((u-.5)*pi*1.16),20,4,'fabric','#a83a4a',flip=True)
        for i in range(11):
            a=(i/10-.5)*2.6;h=.15+.1*(i in(1,9));lathe(sin(a)*.66,1.0+.03*cos(a),-.02+cos(a)*.46,[(.05,0),(.036,h*.6),(0,h)],'gloss','#fff8e4',9,hard=181,rx=180)
        # cheeks down to the lower jaw
        for s in(-1,1):
            tube([(s*.7,1.02,-.08),(s*.76,.7,-.12),(s*.7,.3,-.05),(s*.62,.17,.1)],[.13,.12,.12,.12],'fabric',G,12,sm=4)
            sph(s*.19,1.27,.40,.09,'fabric',GD,sz=.9,n=14);sph(s*.19,1.275,.465,.045,'gloss','#1c1418',n=10);puff(s*.24,1.42,.46,.06,'#f0ece8',3)
            # brow, eye, horn, ear frill
            sph(s*.36,1.45,.08,.18,'fabric',G,n=18);sph(s*.37,1.47,.19,.125,'gloss','#ffe27a',n=18);sph(s*.36,1.475,.292,.05,'gloss','#17121c',sx=.7,sy=1.5,n=12);sph(s*.39,1.52,.31,.02,'gloss','#ffffff',n=6);tube([(s*.18,1.55,.24),(s*.36,1.64,.2),(s*.55,1.56,.12)],[.03,.05,.03],'fabric',GD,8,sm=3)
            tube([(s*.34,1.6,-.06),(s*.5,1.86,-.1),(s*.74,2.02,-.06),(s*.94,2.0,.04)],[.1,.08,.055,.012],'gloss',GB,12,sm=5);[tor(s*(.40+.09*k),1.71+.09*k-.01*k*k,-.08,.088-.013*k,.012,'gloss','#c8a858',n=16,m=5,rz=-s*(32+12*k)) for k in range(3)]
            ext(s*.78,1.22,-.02,[(0,-.2),(s*.2,-.15),(s*.12,-.03),(s*.22,.05),(s*.1,.09),(s*.13,.22),(0,.18)],.04,'fabric','#e87a3a',.012,ry=s*-24,back=True)
        for i in range(5):ext(0,1.42+.05*(i<4)+.02*i-.0*i,.3-.15*i,[(-.08,0),(.08,0),(0,.17+.015*i)],.05,'fabric','#e87a3a',.012,ry=90,back=True)
        for i in range(14):a=-1.2+(i%7)*.4;t=.25+.3*(i//7);p=upper(a/(pi*1.16)+.5,t);sph(p[0],p[1],p[2],.045,'fabric',GD,sz=.6,n=8)
    # shields and crossed ladles
    shield(-1.02,.92,-.06,1.0,'#c8302c','#f0c040',8,-6);shield(1.02,.92,-.06,1.0,'#2a62b8','#fff4dc',-8,-6)
    with T(-1.02,.95,.03,8,-6):sph(-.02,.05,.0,.1,'bread','#b8682c',sx=.85,sy=1.2,sz=.45,rz=24,n=16);tube([(.04,-.06,0),(.1,-.18,0)],.022,'food','#fff4dc',7);sph(.09,-.19,0,.03,'food','#fff4dc',n=7);sph(.125,-.18,0,.03,'food','#fff4dc',n=7)
    with T(1.02,.95,.03,-8,-6):tube([(.05,-.16,0),(-.13,.04,0),(-.1,.17,0),(.0,.08,.01),(.1,.17,0),(.13,.04,0),(-.05,-.16,.02)],.026,'bread','#a8602c',8,sm=5)
    for s in(-1,1):
        for q in(-1,1):
            with T(s*1.02,.5,-.1,rz=q*38):cyl(0,-.36,0,.016,.6,'steel',ST,n=8);lathe(0,.26,.0,[(0,0),(.06,.02),(.085,.07),(.08,.07),(.05,.03)],'steel',ST,14,rx=70)
    # mantel: tankards, candles, a loaf crown
    for i,x in enumerate((-1.2,-.98,1.0,1.22)):
        if i%3==0:candle(x,1.76,.0,.04,.2)
        else:cyl(x,1.76,-.02,.075,.17,'oak',TN,n=16);[tor(x,1.79+.1*k,-.02,.077,.01,'iron',IR,n=16,m=5) for k in(0,1)];puff(x,1.94,-.02,.05,'#fffaf0',4);tor(x+.09,1.85,-.02,.045,.013,'iron',IR,rx=90,n=12,m=5)
    # log basket and toasting fork
    with T(-1.1,0,.32,14):[tube([(-.2,.08+.12*(k//3),-.1+.11*(k%3)+.05*(k//3)),(.2,.08+.12*(k//3),-.1+.11*(k%3)+.05*(k//3))],.06,'bark','#8a6a4c',8) for k in range(5)]
    with T(1.04,.0,.3,-14):tube([(0,0,0),(-.06,.7,.04)],.014,'iron',IR,6);box(-.08,.68,.04,.2,.2,.04,'bread','#c8803a',.03,rz=4);box(-.08,.7,.062,.15,.15,.01,'bread','#f4d8a0',.02,rz=4)

def L_cloud():
    # the gate opens at sunny side up
    with T(0,0,0,s=.88):
        CL='#f6f8ff';CM='#dfe8fa'
        rr=random.Random(5)
        for i in range(30):
            x=-1.3+2.6*(i%10)/9;j=i//10
            if j==2 and abs(x)<.6:continue
            blob(x+.1*sin(i*3),[.16,.3,.1][j]+.05*sin(i*2)+(.14*abs(x) if j==1 else 0),[-.1,-.38,.26][j]+.06*sin(i),[.26,.3,.19][j]*(1+.15*sin(i*1.3)),'snow',[CL,CM,CL][j],amp=.08,n=16,seed=i)
        for s in(-1,1):puff(s*1.16,.52,-.2,.26,CL,5);puff(s*1.3,.3,.1,.2,CL,4)
        # gate posts: harps back to back
        for s in(-1,1):
            P=[(s*1.0,.3,-.16),(s*1.04,.9,-.16),(s*.98,1.5,-.16),(s*.86,1.78,-.16),(s*.98,1.98,-.16),(s*1.14,1.92,-.16),(s*1.14,1.8,-.16),(s*1.06,1.8,-.16)];tube(P,[.075,.06,.055,.05,.035,.025],'gold',GO,12,sm=6)
            tube([(s*.86,1.78,-.16),(s*.66,1.62,-.14),(s*.44,1.66,-.12),(s*.2,1.5,-.1)],[.05,.045,.04,.05],'gold',GO,10,sm=6);tube([(s*1.0,.36,-.16),(s*.7,.3,-.12),(s*.4,.36,-.08),(s*.1,.3,-.06)],[.07,.06,.05],'gold',GO,10,sm=5)
            tube([(s*.1,.3,-.06),(s*.12,.9,-.07),(s*.2,1.5,-.1)],[.045,.035,.05],'gold',GO,10,sm=4)
            for k in range(8):
                t=(k+.7)/8.4;x=s*(.17+.78*t);y1=1.5+.18*sin(t*4.5)*.6+.18*t;y0=.34-.03*sin(t*6);tube([(x,y0,-.09-.05*t),(x+s*.0,y1+.02,-.1-.05*t)],.0085,'emit',['#fff0a8','#ffd860'][k%2],5);sph(x,y1+.03,-.1-.05*t,.022,'gold','#ffe07a',n=7)
            tor(s*.55,1.0,-.1,.14,.02,'gold',GO,rx=90,n=22,m=7);ext(s*.55,1.0,-.1,reg(5,.12,90,.055),.03,'gold','#ffe07a',back=True)
            for k in range(5):leaf(s*(1.02+.02*k),1.55-.2*k,-.1,.16,.07,s*70,-30,'#ffe07a',.6,fam='gold')
            sph(s*1.02,2.1,-.16,.07,'emit','#fff0b0',n=14)
        for s in(-1,1):tor(s*.05,.95,.0,.05,.013,'gold','#ffe07a',rx=90,n=14,m=6)
        # the sun clock
        with T(0,1.78,.02,0,-6):
            for i in range(24):
                a=tau*i/24;l=.62 if i%2==0 else .5
                if i%2==0:ext(0,0,-.05,[(sin(a-.10)*.36,cos(a-.10)*.36),(sin(a+.10)*.36,cos(a+.10)*.36),(sin(a)*l,cos(a)*l)],.05,'gold',GO,.012,back=True)
                else:tube([(sin(a)*.36,cos(a)*.36,-.05),(sin(a+.08)*.44,cos(a+.08)*.44,-.05),(sin(a-.05)*l*1.06,cos(a-.05)*l*1.06,-.05)],[.03,.024,.005],'emit','#ffa020',6,sm=3)
            cyl(0,0,-.06,.4,.08,'gold',GO,rx=90,n=44);cyl(0,0,.02,.345,.02,'emit','#ffd84a',rx=90,n=40);tor(0,0,.03,.36,.03,'gold','#ffe07a',rx=90,n=44,m=8)
            for i in range(12):a=tau*i/12;sph(sin(a)*.295,cos(a)*.295,.045,.016 if i%3 else .03,'paint','#b85a18',n=8,sz=.6)
            [sph(k*.12,.06,.045,.035,'gloss','#5a2a10',sy=1.3,sz=.6,n=10) for k in(-1,1)];[cyl(k*.19,-.04,.035,.045,.01,'paint','#ff9a50',rx=90,n=14) for k in(-1,1)];tube([(-.09,-.06,.05),(0,-.115,.05),(.09,-.06,.05)],.014,'gloss','#5a2a10',6,sm=4)
            ext(0,0,.065,[(-.018,-.04),(.018,-.04),(.012,.15),(0,.18),(-.012,.15)],.012,'paint','#b85a18',.003,rz=-52);ext(0,0,.075,[(-.014,-.05),(.014,-.05),(.009,.23),(0,.26),(-.009,.23)],.012,'paint','#b85a18',.003,rz=18);sph(0,0,.085,.028,'gold','#ffe07a',n=10)
        # steps, stars, a sleeping egg on a cloud pillow
        for i in range(3):box(0,.02+.09*i,.42-.13*i,.9-.12*i,.09,.2,'marble','#f4ecd8',.025);box(0,.085+.09*i,.52-.13*i,.88-.12*i,.02,.012,'gold',GO,.004)
        for i,(x,y,z) in enumerate(((-.62,2.24,-.2),(.6,2.3,-.2),(-1.3,1.2,-.1),(1.32,1.24,-.1),(-1.24,1.62,-.3),(1.3,1.66,-.3))):ext(x,y,z,reg(5,.075,90,.035),.03,'emit','#fff0a0',.006,rz=i*13,back=True)
        for s in(-1,1):tube([(s*1.3,1.3 if s<0 else 1.34,-.1),(s*1.26,1.6,-.28),(s*1.14,1.9,-.18)],.005,'gold','#ffe07a',4);tube([(s*.61,2.26,-.2),(s*.8,2.02,-.2),(s*.92,1.9,-.18)],.006,'gold','#ffe07a',4)
        with T(.86,.36,.36,-14):puff(0,0,0,.17,CL,4);sph(0,.17,.03,.15,'food','#fffaf0',sx=1.25,sy=.55,n=18);sph(0,.24,.05,.075,'glaze','#ffb020',sy=.8,n=14);[tube([(k*.035-.014,.255,.12),(k*.035,.247,.125),(k*.035+.014,.255,.12)],.004,'paint','#5a2a10',4) for k in(-1,1)]
        with T(-.88,.36,.34,16):puff(0,0,0,.17,CL,4);lathe(0,.14,0,[(0,0),(.08,0),(.05,.04),(.13,.14),(.13,.16),(.1,.16),(0,.12)],'gold',GO,20);[sph(.06*sin(k*2.1),.3+.02*(k%2),.06*cos(k*2.1),.055,'glaze',['#ffd048','#ff8a5a','#ffb0d0'][k%3],n=10) for k in range(4)]

def L_robot():
    # Chef Unit 8, assembly at sixty per cent, already whisking
    CY='#f0b428';WH='#f0f2f4';DG='#4a5060';TE='#3ab0b0'
    box(0,0,-.1,2.4,.1,.86,'steel','#8a909c',.02);[box(-1.05+i*.3,.1,.29,.15,.012,.06,'paint',[CY,'#2a2c36'][i%2],.002) for i in range(8)]
    for s in(-1,1):
        box(s*1.12,.1,-.34,.12,2.06,.12,'paint',CY,.015);box(s*1.12,.1,-.34,.3,.05,.3,'steel',DG,.01);[cyl(s*1.12,.4+k*.3,-.275,.03,.012,'paint','#2a2c36',rx=90,n=10) for k in range(6)];tube([(s*1.12,1.8,-.34),(s*.8,2.14,-.34)],.03,'steel',DG,7)
    box(0,2.14,-.34,2.5,.13,.14,'paint',CY,.015);box(0,2.1,-.34,2.3,.04,.2,'steel',DG,.01);txt('UNIT 8',0,2.165,-.265,.075,'paint','#2a2c36',.01,'crumb-bold')
    def chain(x,y0,y1,z):
        n=max(2,int((y1-y0)/.055))
        for i in range(n):tor(x,y0+(y1-y0)*(i+.5)/n,z,.02,.007,'steel',ST,rx=90,ry=90*(i%2),n=8,m=4,)
    # body
    with T(0,0,-.02):
        cyl(0,.1,0,.34,.05,'steel',DG,n=28);cyl(0,.15,0,.1,.3,'chrome',CH,n=16);[tor(0,.2+k*.06,0,.105,.02,'rubber','#2a2c36',n=18,m=6) for k in range(4)]
        lathe(0,.44,0,[(.2,0),(.36,.05),(.42,.2),(.42,.55),(.34,.72),(.18,.78)],'gloss',TE,40);tor(0,.52,0,.385,.025,'chrome',CH,n=40,m=7)
        # apron, open hatch with gears
        grid(lambda u,v:(.435*sin((u-.5)*1.7*(1-.25*v)),.46+.5*v,.435*cos((u-.5)*1.7*(1-.25*v))+.01*sin(u*20)*(1-v)),18,8,'fabric','#fff8ec',both=True)
        ext(0,.62,.44,[(.1*cos(a),.09*sin(a)) for a in [tau*i/18 for i in range(18)]],.03,'fabric','#f0705a',.01)
        for k in(-1,1):tube([(k*.14,.96,.4),(k*.17,1.12,.28),(k*.1,1.24,.12)],.016,'fabric','#fff8ec',6,sm=3)
        cyl(0,1.2,0,.12,.1,'chrome',CH,n=18);[tor(0,1.22+.035*k,0,.125,.014,'rubber','#2a2c36',n=18,m=5) for k in range(2)]
        # head
        with T(0,1.3,.02,-7,-3,4):
            box(0,0,0,.62,.46,.42,'gloss',WH,.12);box(0,.07,.2,.5,.31,.03,'gloss','#16222c',.05);[ext(k*.12,.25,.22,[(.045*cos(a),.06*sin(a)) for a in [tau*i/14 for i in range(14)]],.012,'emit','#5affd8',.003) for k in(-1,1)];tube(arcp(0,.185,.222,.09,205,335,8),.012,'emit','#5affd8',5);[cyl(k*.19,.165,.215,.028,.01,'emit','#ff7a9a',rx=90,n=10) for k in(-1,1)]
            [ (cyl(k*.31,.22,0,.085,.05,'chrome',CH,rz=-90*k,n=18),sph(k*.38,.22,0,.045,'gloss','#f0705a',n=10)) for k in(-1,1)]
            cyl(0,.45,0,.21,.16,'fabric','#ffffff',n=26);[blob(.13*sin(k*tau/7),.66,.13*cos(k*tau/7),.125,'fabric','#ffffff',amp=.06,n=12,seed=k) for k in range(7)];blob(0,.74,0,.15,'fabric','#ffffff',amp=.06,n=12)
        # left arm (viewer's right) with whisk, over a bowl
        cyl(.36,1.02,0,.1,.12,'chrome',CH,rz=-90,n=18);tube([(.5,1.02,.0),(.68,.96,.04),(.76,.8,.12)],.055,'rubber','#2a2c36',10,sm=4);[tor(.5+.05*k,1.02-.012*k*k*.5,.005*k,.06,.014,'chrome',CH,rz=90-k*8,n=14,m=5) for k in range(5)];sph(.77,.79,.13,.085,'chrome',CH,n=16);tube([(.77,.79,.13),(.72,1.02,.32)],.06,'gloss',TE,12);sph(.715,1.05,.345,.08,'gloss',WH,n=14)
        for k in range(3):a=k*2.1;tube([(.715,1.05,.345),(.715+.09*sin(a),1.09,.345+.09*cos(a)),(.715+.05*sin(a),1.16,.345+.05*cos(a))],[.03,.028,.022],'gloss',WH,7,sm=3)
        with T(.715,1.02,.345,0,12,-6):
            cyl(0,.0,0,.026,.34,'oak',TN,n=10)
            for k in range(5):a=pi*k/5;tube([(0,.32,0)]+[(sin(t)*.11*cos(a),.34+.3*(1-cos(t))*.5,sin(t)*.11*sin(a)) for t in [pi*j/9 for j in range(1,9)]]+[(-sin(t)*.11*cos(a),.34+.3*(1-cos(t))*.5,-sin(t)*.11*sin(a)) for t in [pi*(9-j)/9 for j in range(0,9)]]+[(0,.32,0)],.008,'chrome',CH,5)
            blob(0,.52,0,.075,'cream','#fffaf0',amp=.2,f=6,n=12)
        # empty shoulder with wires
        cyl(-.36,1.02,0,.1,.1,'chrome',CH,rz=90,n=18)
        for k,c in enumerate(('#ff5a5a','#ffd048','#58b8f0','#7ad060')):tube([(-.45,1.02+.02*(k-1.5),.01),(-.53,1.04+.03*(k-1.5),.05),(-.58,.92-.03*k,.04+.03*k)],.011,'rubber',c,5,sm=3)
    # the other arm on its hoist, holding a ladle
    with T(-.82,1.44,-.0,14):
        chain(0,.1,.66,0);tube([(0,.1,0),(.04,.06,0),(0,.0,0)],.014,'iron',IR,6,sm=3)
        sph(0,-.04,0,.1,'chrome',CH,n=16);tube([(0,-.08,0),(-.06,-.24,.02),(-.02,-.4,.05)],.055,'rubber','#2a2c36',10,sm=4);[tor(-.02-.035*sin(k*.8),-.13-.055*k,.01+.008*k,.06,.014,'chrome',CH,n=14,m=5) for k in range(5)];sph(-.02,-.42,.06,.08,'chrome',CH,n=14);tube([(-.02,-.42,.06),(.04,-.66,.14)],.055,'gloss',TE,12);sph(.045,-.7,.155,.075,'gloss',WH,n=14)
        with T(.045,-.72,.16,0,16,8):cyl(0,-.3,0,.014,.4,'steel',ST,n=8);lathe(0,-.38,.05,[(0,0),(.07,.02),(.1,.08),(.095,.08),(.06,.03)],'steel',ST,18);sph(0,-.3,.05,.05,'glaze','#e8482c',n=10)
    box(-.82,2.0,-.3,.12,.1,.2,'steel',DG,.02);tube([(-.82,2.1,-.3),(-.82,2.1,.0)],.02,'steel',DG,6)
    # legs waiting, tool trolley, blueprint, bolts
    with T(.98,.1,.16,-20):
        for k in(-1,1):box(k*.1,0,.04,.14,.09,.26,'gloss',WH,.035);cyl(k*.1,.08,0,.045,.18,'rubber','#2a2c36',n=12);[tor(k*.1,.12+q*.05,0,.05,.012,'chrome',CH,n=12,m=5) for q in range(3)];cyl(k*.1,.26,0,.06,.16,'gloss',TE,n=14)
    with T(-1.02,.1,.18,10):
        box(0,.0,0,.4,.34,.3,'gloss','#e04a3a',.03);[box(0,.05+k*.1,.15,.34,.075,.015,'gloss','#c83a2c',.008) for k in range(3)];[box(0,.08+k*.1,.165,.14,.014,.02,'chrome',CH,.004) for k in range(3)];box(0,.34,0,.42,.02,.32,'steel',ST,.008)
        with T(-.06,.37,.04,40):box(0,0,0,.3,.025,.05,'chrome',CH,.008);tor(.17,.012,0,.04,.016,'chrome',CH,n=12,m=5,arc=290)
        with T(.1,.36,-.06,-60):cyl(-.14,.03,0,.03,.14,'gloss',CY,rz=-90,n=12);cyl(0,.03,0,.012,.16,'chrome',CH,rz=-90,n=8)
    with T(.42,.1,.3,-8):ext(0,.008,0,rrect(.5,.24,.01),.012,'paint','#2a5ab8',rx=-90);[tube([(-.18+.12*k,.02,-.05),(-.18+.12*k,.02,.05)],.004,'paint','#e8f4ff',4) for k in range(4)];tor(.05,.02,0,.05,.004,'paint','#e8f4ff',n=14,m=4);box(-.1,.014,.02,.1,.008,.07,'paint','#e8f4ff',.001)
    for i in range(12):x=-.6+i*.1;cyl(x+.03*sin(i*4),.1,.24+.06*sin(i*2),.02,.014,'brass',BR,n=6)
    with T(-.42,.1,.3):lathe(0,0,0,[(0,0),(.1,0),(.17,.1),(.18,.14),(.165,.14),(.1,.03)],'steel',ST,22);cyl(0,.1,0,.15,.02,'cream','#ffe8a8',n=18)
    for i in range(3):bulbs([(-.7+.7*i,2.09,-.22)],.045,('#fff0b8',),12)

def L_giant():
    # Grandma Colossa's second-best teapot, let to sensible tenants
    with T(0,0,-.04):
        BL='#4a8ed8';BD='#3a74b8';WH='#fbf8f0'
        with T(-.12,0,-.12,sz=.74):
            def body(u,v):
                a=tau*u+pi;t=v*pi*.86+.24;r=.96*sin(t)**.72;y=1.0-.84*cos(t)*1.0;p=np.array([sin(a)*r,y,cos(a)*r])
                for d,rr,k in((np.array([.52,1.22,.72]),.26,.07),(np.array([-.62,.62,.66]),.24,.07),(np.array([.1,.45,.92]),.2,.05)):q=np.linalg.norm(p-d);p=p*(1-k*max(0,1-(q/rr)**2)) if q<rr else p
                return tuple(p)
            grid(body,88,34,'gloss',BL)
            lathe(0,.06,0,[(.52,0),(.56,.05),(.5,.13)],'gloss',BD,44)
            tor(0,1.74,0,.44,.035,'gloss',WH,n=40,m=8)
            lathe(0,1.75,0,[(.42,0),(.4,.08),(.24,.2),(.08,.26)],'gloss',BD,40);lathe(0,2.0,0,[(.06,0),(.05,.05),(.11,.12),(.11,.2),(.05,.27),(0,.28)],'gloss',WH,24)
            for i in range(18):a=tau*i/18;ext(sin(a)*.935,1.34,cos(a)*.935,[(-.1,.05),(.1,.05),(.06,-.05),(0,-.1),(-.06,-.05)],.03,'gloss',WH,.008,ry=math.degrees(a),rx=-20) if cos(a)>-.2 and not(.1<sin(a)<.85 and cos(a)>0) else None
            tor(0,1.42,0,.868,.022,'gloss',WH,n=56,m=7)
        # spout with tap, handle
        tube([(.62,.72,-.12),(1.0,.86,-.1),(1.14,1.2,-.08),(1.28,1.5,-.06)],[.24,.17,.13,.12],'gloss',BL,18,sm=6);tor(1.28,1.5,-.06,.115,.03,'gloss',WH,n=22,m=7,rz=-24)
        tube([(-.86,1.42,-.12),(-1.2,1.56,-.12),(-1.42,1.26,-.12),(-1.32,.86,-.12),(-.94,.62,-.12)],[.09,.085,.08,.08,.09],'gloss',BD,14,sm=6)
        # copper patch with rivets, sticking plaster
        with T(-.635,1.1,.462,-31,-3):ext(0,0,0,rrect(.42,.36,.04),.09,'copper',CU,.012);[cyl(x*.17,y*.14,.042,.018,.02,'copper','#f0a878',rx=90,n=8) for x in(-1,0,1) for y in(-1,1)]
        with T(.42,1.3,.42,34,-24,24):ext(0,0,0,rrect(.34,.12,.055),.04,'fabric','#f4c8a0',.01);box(0,-.045,.02,.11,.09,.012,'fabric','#ffe4c8',.006)
        # front door, window, washing line for tea bags
        with T(-.12,0,.55):
            ext(0,.2,-.02,arch(.4,.6),.14,'oak',TN,.02);ext(0,.22,.03,arch(.31,.53),.08,'paint','#f0c040',.012);sph(.1,.42,.08,.022,'brass',BR,n=8);cyl(0,.6,.06,.06,.02,'emit','#fff0b0',rx=90,n=14);box(0,.1,.06,.5,.1,.2,'stone','#b8aa98',.025);box(0,.0,.1,.62,.1,.26,'stone','#a89a88',.025)
        with T(-.12,1.06,.625,0,2):cyl(0,0,-.05,.13,.05,'emit','#ffd060',rx=90,n=22);tor(0,0,.0,.135,.028,'oak',TN,rx=90,n=24,m=7);box(0,-.13,.0,.018,.26,.018,'oak',TN,.003);box(0,-.009,.0,.26,.018,.018,'oak',TN,.003)
        # tap low on the right, with cup below
        with T(.5,.62,.4,36):
            cyl(0,0,-.1,.05,.24,'brass',BR,rx=90,n=16);cyl(0,0,.02,.075,.03,'brass',BR,rx=90,n=18);cyl(0,-.1,.12,.038,.12,'brass',BR,n=14);cyl(0,.03,.12,.018,.1,'brass',BR,n=10);tube([(-.1,.14,.12),(.1,.14,.12)],.022,'gloss',RD,8);tube([(0,-.09,.12),(0,-.36,.12)],[.016,.02],'syrup','#b8641c',7)
        cup(.66,0,.42,1.55,WH,BL,'#a85a1c',ry=-20)
        with T(.98,.0,.34):[box(.1*(k%2)-.0,.06*k,.0,.12,.06,.12,'cream','#fffefa',.012,ry=k*25) for k in range(3)]
        # ladder to the lid
        with T(-.98,0,.46,24,-17,-9):
            for s in(-1,1):box(s*.13,0,0,.035,1.72,.035,'oak',TN,.006)
            for k in range(8):cyl(-.13,.14+k*.21,0,.013,.26,'oak','#c89050',rz=-90,n=8)
        # bunting from knob to spout, tea-bag kite
        p0=np.array([.0,2.18,.0]);p1=np.array([1.26,1.62,.02])
        pts=[p0+(p1-p0)*i/9-np.array([0,.14*4*(i/9)*(1-i/9),-.1*sin(pi*i/9)]) for i in range(10)];tube(pts,.007,'straw','#fff0d0',5,sm=2);[ext(*(p-np.array([0,.11,0])),[(-.055,.105),(.055,.105),(0,0)],.01,'fabric',['#f04a5a','#ffd048','#fff4dc','#6ac050'][i%4],.002,back=True) for i,p in enumerate(pts[1:-1])]
        tube([(.22,1.84,.22),(.34,1.7,.38),(.36,1.4,.5),(.34,1.12,.56)],.006,'fabric','#ffffff',4,sm=4);ext(.34,.98,.56,rrect(.16,.16,.01),.015,'paper','#fff4dc',rx=-4,back=True);txt('TEA',.34,.965,.57,.036,'paint','#c8483a',.006)
        for i,(x,z) in enumerate(((-.55,.52),(-.44,.58),(.24,.6))):sph(x,.04,z,.05 if i!=1 else .035,'bread','#d8a050',n=9)

def L_disco():
    # the cake that never stops dancing
    MI=['#dfe6f2','#f6f8ff','#c4d0e4','#ffd0ec','#cfe4ff','#e4d4ff'];DG='#22222e'
    NC=['#ff3a9a','#38c8ff','#ffd030','#7aff5a','#b060ff','#ff7a30']
    for i in range(9):
        for j in range(4):
            if j<2 and 2<i<6:continue
            box(-1.04+i*.26,.0,-.42+j*.26,.25,.08,.25,'emit',NC[(i*2+j*3)%6],.01)
    box(0,-.0,-.03,2.44,.05,1.12,'plastic',DG,.01);[box(-1.17+i*.26,.0,-.03,.014,.088,1.1,'plastic',DG,.002,cell=9) for i in range(10)];[box(0,.0,-.55+j*.26,2.4,.088,.014,'plastic',DG,.002,cell=9) for j in range(5)]
    y=.08;Z=-.12
    for k,(r,h,n,m) in enumerate(((.74,.5,32,3),(.54,.46,24,3),(.35,.4,16,3))):
        with T(0,0,Z,sz=.8):
            cyl(0,y,0,r,h,'cream',['#ff8ac8','#8ad4ff','#ffd860'][k],n=40,b=.02)
            tiles(lambda u,v:(sin(tau*u+pi)*(r+.004),y+.06+(h-.1)*v,cos(tau*u+pi)*(r+.004)),n,m,MI,'chrome',gap=.1,h=.016)
            for i in range(int(r*17)):a=tau*i/int(r*17);sph(sin(a)*(r+.02),y+.03,cos(a)*(r+.02),.04,'cream','#fffaf4',n=6)
            tube([(sin(a)*(r-.02),y+h+.004+.0*a,cos(a)*(r-.02)) for a in [tau*i/40 for i in range(40)]],.034,'cream','#fffaf4',8,closed=True)
            c=int(r*13)
            for i in range(c):
                a=tau*(i+.5)/c;q=(r+[.54,.35,.05][k])/2+.02
                if k<2:cyl(sin(a)*q,y+h,cos(a)*q,.022,.13,'emit',NC[(i+k)%6],n=8);flame(sin(a)*q,y+h+.12,cos(a)*q,.07)
            y0=y+h
        y+=h
    # mirror ball
    B=(0,y+.34,Z);cyl(0,y,Z,.05,.09,'chrome',CH,n=14);sph(*B,.285,'chrome','#aab4c8',n=24)
    for j in range(12):
        t0,t1=pi*(j+.4)/12.8,pi*(j+1.4)/12.8;n=max(6,int(26*sin((t0+t1)/2)));tiles(lambda u,v:(B[0]+.295*sin(t0+(t1-t0)*v)*sin(tau*u+pi),B[1]+.295*cos(t0+(t1-t0)*v),B[2]+.295*sin(t0+(t1-t0)*v)*cos(tau*u+pi)),n,1,['#f6f8ff','#ffffff','#dfe6f2','#ffc0e4','#b8dcff','#ffe8a0'],'chrome',gap=.12,h=.008,sg=-1)
    for a,b,s in((-.17,.15,.1),(.16,.2,.075),(.02,-.12,.06)):ext(a,B[1]+b,Z+.26,reg(4,s,90,s*.16),.012,'emit','#ffffff',.002,back=True)
    # light towers and speakers
    for s in(-1,1):
        for x in(-.07,.07):[cyl(s*1.16+x,.08,z,.014,2.2,'steel',ST,n=6) for z in(-.42,-.28)]
        for k in range(11):tube([(s*1.16-.07,.15+k*.2,-.28),(s*1.16+.07,.35+k*.2,-.28)] if k%2 else [(s*1.16+.07,.15+k*.2,-.28),(s*1.16-.07,.35+k*.2,-.28)],.009,'steel',ST,5)
        for k in range(5):
            with T(s*1.02,1.02+k*.27,-.24,-s*24,14):cyl(0,0,-.1,.085,.2,'plastic',DG,rx=90,n=12);cyl(0,0,.1,.075,.012,'emit',NC[(k+(s>0)*2)%6],rx=90,n=12);tor(0,0,.11,.08,.01,'chrome',CH,rx=90,n=12,m=5)
        with T(s*1.0,.08,.12,-s*16):
            for y0,h,rr in((0,.56,.19),(.57,.36,.12)):
                box(0,y0,0,.48,h,.36,'plastic',DG,.03);cyl(0,y0+h/2,.175,rr,.02,'chrome',CH,rx=90,n=22);lathe(0,y0+h/2,.19,[(rr*.86,.02),(rr*.3,-.0),(rr*.28,.02),(0,.03)][::1],'rubber','#3a3a48',20,rx=90);sph(0,y0+h/2,.2,rr*.3,'gloss',NC[(1 if y0 else 0)+(s>0)*2],sz=.5,n=14);tor(0,y0+h/2,.2,rr*.96,.012,'emit',NC[(2 if y0 else 4)],rx=90,n=22,m=4)
            [cyl(-.17+.34*q,.83,.175,.028,.014,'chrome',CH,rx=90,n=10) for q in(0,1)]
    # light beam bar
    tube([(-1.16,2.24,-.35),(1.16,2.24,-.35)],.03,'steel',ST,8)
    for i in range(3):
        with T(-.7+.7*i if i!=1 else .0,2.16,-.33):
            if i!=1:box(0,-.06,.0,.3,.08,.1,'plastic',DG,.02);[cyl(-.1+.1*q,-.03,.05,.034,.02,'emit',NC[(q+i)%6],rx=90,n=12) for q in range(3)]
    # records on the floor
    for x,z,c in((-.46,.44,'#ff3a9a'),(.5,.46,'#38c8ff')):
        with T(x,.09,z,20):cyl(0,0,0,.13,.012,'gloss','#1a1a22',n=28);cyl(0,.012,0,.045,.004,'paint',c,n=16);[tor(0,.012,0,q,.003,'gloss','#3a3a46',n=18,m=3) for q in(.07,.09,.11)]

def neonp(pts,c,r=.018,z=.0,sm=0,closed=False,sh=True):
    tube([(p[0],p[1],p[2]+z if len(p)>2 else z) for p in pts],r,'emit',c,6,sm=sm,closed=closed)
def L_neon():
    # Long Noodle, forty metres of glass tube folded over a shop
    DK='#1e2230';GN='#1fe08a';OG='#ff6a1a';YE='#ffc820'
    for s in(-1,1):
        for z in(-.36,-.12):cyl(s*1.24,0,z,.03,2.36,'steel',ST,n=10);cyl(s*1.24,0,z,.07,.03,'steel',ST,n=12)
        for k in range(5):tube([(s*1.24,.3+k*.45,-.36),(s*1.24,.3+k*.45,-.12)],.018,'steel',ST,6);tube([(s*1.24,.3+k*.45,-.36),(s*1.24,.75+k*.45 if k<4 else 2.1,-.12)],.013,'steel',ST,6)
    for y in(.32,1.3,2.28):tube([(-1.34,y,-.12),(1.34,y,-.12)],.026,'steel',ST,8);[cyl(s*1.24,y-.04,-.12,.045,.08,'worn','#7a808c',n=10) for s in(-1,1)]
    box(0,.0,-.24,2.7,.06,.5,'steel','#5a606c',.015)
    ext(0,1.3,-.14,rrect(2.36,1.86,.1),.05,'paint',DK,.015,back=True)
    # dragon body: a fat painted ribbon with a neon edge both sides
    ctr=[(-.98,.62),(-.92,.98),(-.6,1.1),(-.3,.86),(.02,.70),(.36,.86),(.42,1.18),(.12,1.36),(-.26,1.38),(-.58,1.5),(-.62,1.78),(-.3,1.98),(.06,1.9),(.34,1.72)]
    p=np.array(ctr);q=[]
    for i in range(len(p)-1):
        a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)]
        for s in range(6):t=s/6;q.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    q.append(p[-1]);q=np.array(q);n=len(q);tg=np.gradient(q,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);nm=np.stack([-tg[:,1],tg[:,0]],1);w=np.array([.02+.12*min(1,i/n*2.6)**.8 for i in range(n)]);A=q+nm*w[:,None];B=q-nm*w[:,None]
    ext(0,0,-.05,[tuple(a) for a in A]+[tuple(b) for b in B[::-1]],.09,'gloss','#0f7a4c',.02)
    neonp(A,GN,.021,.01);neonp(B,GN,.021,.01)
    for i in range(4,n-3,3):
        c=q[i];t=tg[i];m=nm[i];neonp([c+m*w[i]*.55-t*.03,c+t*.045,c-m*w[i]*.55-t*.03],'#a8ff6a',.011,.005,sm=3)
    for i in range(3,n-4,4):
        a=A[i-1];b=A[i+1];t=(a+b)/2+nm[i]*(.05+w[i]*.62)-tg[i]*.05;neonp([a,t,b],OG,.015,.012)
    # tail flame, legs
    neonp([(-.98,.62),(-1.08,.5),(-1.0,.44),(-1.04,.36),(-.92,.44),(-.94,.52),(-.86,.5),(-.94,.64)],OG,.016,.01,sm=2)
    for x,y,s in((-.3,.74,1),(.46,1.0,1),(-.72,1.62,-1)):
        neonp([(x,y),(x+s*.1,y-.1),(x+s*.06,y-.2)],GN,.018,.02,sm=3);[neonp([(x+s*.06,y-.2),(x+s*.06+k*.06,y-.27)],YE,.012,.02) for k in(-1,0,1)]
    # head
    H=[(.26,1.74),(.3,1.95),(.46,2.04),(.6,1.96),(.72,1.92),(.92,1.93),(1.0,1.84),(.94,1.77),(.72,1.76),(.62,1.72),(.72,1.66),(.9,1.62),(.88,1.55),(.7,1.52),(.5,1.55),(.34,1.62)]
    ext(0,0,-.03,H,.13,'gloss','#149a5c',.025);neonp(H,GN,.022,.045,closed=True);cyl(.52,1.89,.03,.05,.02,'emit',YE,rx=90,n=16);sph(.535,1.89,.055,.022,'gloss','#17121c',n=8);neonp([(.42,1.96),(.52,1.99),(.62,1.92)],OG,.016,.06,sm=3);cyl(.93,1.87,.035,.018,.012,'emit',OG,rx=90,n=8)
    neonp([(.36,2.0),(.28,2.12),(.14,2.14)],YE,.018,.03,sm=4);neonp([(.44,2.05),(.42,2.14),(.32,2.2)],YE,.018,.03,sm=4);neonp([(.94,1.8),(1.06,1.76),(1.1,1.62),(1.02,1.54)],OG,.012,.05,sm=4);neonp([(.72,1.52),(.66,1.44),(.72,1.38),(.66,1.32)],OG,.013,.04,sm=3)
    [ext(.70+.07*k,1.755,.04,[(-.02,0),(.02,0),(0,-.045)],.012,'emit','#ffffff',.002) for k in range(3)]
    # noodles from the bowl
    for k in range(5):neonp([(.68+.035*k,.95+.02*k),(.66+.04*k,1.1),(.72+.035*k,1.25),(.66+.04*k,1.42),(.72+.03*k,1.64)],['#ffd84a','#ffe89a'][k%2],.014,.02+.012*(k%2),sm=5)
    ext(.78,.62,-.05,[(-.3,.3),(.3,.3),(.26,.14),(.14,.03),(-.14,.03),(-.26,.14)],.1,'gloss','#8a1a24',.02);neonp([(.48,.92),(1.08,.92),(1.04,.76),(.92,.65),(.64,.65),(.52,.76)],'#ff2a3a',.022,.02,closed=True);neonp([(.55,.8),(.62,.74),(.69,.8),(.76,.74),(.83,.8),(.9,.74),(.97,.8)],'#ff7a8a',.014,.02);neonp([(.92,.94),(1.12,1.32)],OG,.013,.03);neonp([(.98,.94),(1.17,1.26)],OG,.013,.03)
    # letters under
    ext(0,.2,-.06,rrect(1.9,.3,.08),.08,'paint','#141824',.015,back=True);txt('LONG NOODLE',0,.135,-.01,.13,'emit','#ff2a5a',.03);neonp([(x,y+.2) for x,y in rrect(1.82,.24,.06)],'#28a8ff',.012,-.01,closed=True)
    # cables, transformer, stool with paint, cat with a takeaway
    tube([(-1.1,.4,-.1),(-1.2,.2,.1),(-1.0,.03,.24),(-.6,.03,.3)],.018,'rubber','#22242c',7,sm=5);box(-.44,0,.3,.34,.24,.22,'iron','#5a6070',.02);box(-.44,.1,.41,.18,.09,.01,'paint',YE,.003);txt('ZZZT',-.44,.125,.415,.04,'paint','#22242c',.006);[cyl(-.54+.1*k,.24,.3,.02,.05,'gloss','#c8683c',n=8) for k in range(3)]
    with T(1.1,0,.34,-18):
        K='#f4f0ea';blob(0,.17,0,.17,'fabric',K,sy=1.1,amp=.03,n=18);sph(0,.42,.03,.145,'fabric',K,sx=1.1,n=18);[ext(k*.09,.5,.02,[(-.045,0),(.045,0),(k*.02,.09)],.04,'fabric',['#e8903a','#3a3440'][k>0],.012,back=True) for k in(-1,1)];eyes(0,.44,.155,.14,.45);sph(0,.4,.175,.017,'fabric','#ff8aa8',n=8);blob(.07,.49,.06,.08,'fabric','#e8903a',amp=.1,n=10);tube([(.1,.06,-.1),(.28,.06,-.04),(.34,.2,0),(.28,.3,.02)],[.035,.03,.035],'fabric','#3a3440',8,sm=4);ext(0,.09,.19,[(-.09,-.08),(.09,-.08),(.12,.08),(-.12,.08)],.14,'card','#fff8ee',.01,back=True);tor(0,.17,.19,.08,.006,'chrome',CH,rx=90,n=14,m=4);[tube([(-.06+.03*k,.16,.2),(-.05+.03*k,.24,.22),(-.02+.03*k,.18,.25)],.011,'dough','#f8dc90',5,sm=3) for k in range(5)]

def L_palace():
    # the wedding of Prince Praline: model, scale one to forty
    WH='#ffffff';PK='#f8a8c4';RO='#4a90c8';CH2='#6a3a24'
    # gilt table
    ext(0,.62,-.06,rrect(2.4,.96,.3),.09,'gold',GO,.02,rx=-90);ext(0,.68,-.06,rrect(2.3,.88,.27),.05,'marble','#f8eef0',.02,rx=-90)
    for sx in(-1,1):
        for sz in(-.36,.26):tube([(sx*.94,.6,sz-.0),(sx*1.02,.44,sz+.02),(sx*.9,.2,sz),(sx*1.02,.0,sz+.05)],[.07,.05,.035,.05],'gold',GO,10,sm=5);sph(sx*1.02,.04,sz+.06,.055,'gold',GO,n=10)
    for i in range(12):x=-1.0+i*2.0/11;grid(lambda u,v:(x+(u-.5)*.19,.58-.16*sin(pi*u)*v-.02*v,.405+.02*sin(u*pi)),7,3,'velvet','#c83a6a',both=True)
    [sph(-1.09+i*2.0/11,.55,.43,.028,'gold','#ffe07a',n=8) for i in range(12) if i]
    y=.73;Z=-.08
    # walls of cake
    def wall(w,h,d,y,z):
        box(0,y,z,w,h,d,'cream','#ffc8d8',.04);box(0,y,z,w+.04,.05,d+.04,'cream','#ffffff',.02);n=int(w/.1)
        for i in range(n):x=-w/2+w*(i+.5)/n;(box(x,y+h-.01,z+d/2-.03,w/n*.6,.07,.06,'cream',WH,.012) if i%2==0 else 0);sph(x,y+h*.8,z+d/2+.01,.028,'cream','#ffffff',n=8)
        for s in(-1,1):[box(s*(w/2-.03),y+h-.01,z-d/2+d*(j+.5)/5,.06,.07,d/5*.6,'cream',WH,.012) for j in range(5)]
    wall(1.6,.36,.66,y,Z);wall(1.0,.36,.46,y+.36,Z-.02);wall(.5,.3,.3,y+.72,Z-.03)
    def tower(x,z,y,r,h,c,fl):
        cyl(x,y,z,r,h,'cream','#fff0dc',n=20);tor(x,y+h,z,r*1.08,r*.2,'cream',PK,n=18,m=6);tor(x,y+.02,z,r*1.05,r*.16,'cream',PK,n=18,m=5)
        lathe(x,y+h+.02,z,[(r*1.28,0),(r*1.05,.05),(r*.55,r*1.3),(r*.2,r*2.1),(0,r*2.6)],'glaze',c,22);[tube([(x+r*1.24*sin(a),y+h+.03,z+r*1.24*cos(a)),(x+r*1.22*sin(a),y+h-.05-.03*(k%2),z+r*1.22*cos(a))],r*.16,'glaze',c,6) for k,a in enumerate([j*tau/9 for j in range(9)])]
        ext(x,y+h*.55,z+r*.98,arch(r*.55,r*.95,8),.02,'emit','#ffc84a',.004);ty=y+h+r*2.55;cyl(x,ty,z,.008,.2,'gold',GO,n=6);sph(x,ty+.2,z,.016,'gold',GO,n=7);grid(lambda u,v:(x+u*.16,ty+.10+v*.09*(1-u*.9)-.0+.045*u,z+.02*sin(u*7)),8,3,'fabric',fl,both=True)
    B=[RO,'#e8628a','#58b8a0'];F=['#ffd048','#e8385a','#58c8f0','#ffffff']
    for i,(x,z,yy,r,h,c) in enumerate(((-.8,.22,y,.13,.56,RO),(.8,.22,y,.13,.56,RO),(-.8,-.36,y,.12,.62,RO),(.8,-.36,y,.12,.62,RO),(-.5,.16,y+.36,.1,.48,'#e8628a'),(.5,.16,y+.36,.1,.48,'#e8628a'),(-.25,.08,y+.72,.075,.38,RO),(.25,.08,y+.72,.075,.38,RO))):tower(x,z,yy,r,h,c,F[i%4])
    tower(0,Z-.04,y+1.0,.13,.26,'#e8628a','#ffd048')
    # gate, windows, stairs, lawn
    ext(0,y,.26,arch(.36,.34),.06,'cream',PK,.015);ext(0,y+.01,.285,arch(.27,.28),.04,'glaze',CH2,.01);[box(-.09+.06*k,y+.02,.307,.008,.19+.05*(1-abs(k-1.5)/1.5),.006,'glaze','#8a5434',.001) for k in range(4)];sph(.03,y+.12,.31,.014,'gold','#ffe07a',n=7)
    for s in(-1,1):
        [ext(s*(.34+.2*k),y+.12,.255,arch(.1,.17,8),.02,'emit','#ffc84a',.004) for k in(0,1)];[ext(s*.24,y+.36+.1,.215,arch(.1,.18,8),.02,'emit','#ffc84a',.004)]
        for k in range(3):cyl(s*(.3+.16*k),y,.34,.055,.018,'bread',['#f49ac0','#a8dca0','#f8dc80'][k],n=14);cyl(s*(.3+.16*k),y+.018,.34,.048,.014,'cream',WH,n=12);cyl(s*(.3+.16*k),y+.032,.34,.055,.022,'bread',['#f49ac0','#a8dca0','#f8dc80'][k],n=14,b=.01)
        for k in range(4):lathe(s*(.96+.05*(k%2)),y,-.36+.2*k,[(.05,0),(.035,.07),(.0,.2)],'cream','#8ad070',10,wob=.1)
    ext(0,y+.42,.17,reg(12,.085,90,.07),.02,'gold',GO);ext(0,y+.42,.185,[(0,-.05),(.055,.01),(.035,.045),(0,.025),(-.035,.045),(-.055,.01)],.02,'glaze',RD)
    box(0,.735,.34,.24,.01,.12,'velvet','#c83a6a',.003)
    # piping bag and a plush mouse guard on the floor
    with T(1.06,0,.36,-24):sph(0,.12,0,.12,'fabric','#d8d0e0',sy=1.1,n=16);sph(0,.3,.02,.1,'fabric','#d8d0e0',n=16);[sph(k*.09,.39,.0,.06,'fabric','#ffb8cc',sz=.4,n=12) for k in(-1,1)];eyes(0,.31,.105,.09,.45);sph(0,.28,.125,.018,'fabric','#ff7a98',n=7);lathe(0,.36,0,[(.09,0),(.08,.05),(.03,.11),(0,.12)],'gold',GO,16);tube([(.15,0,.06),(.13,.62,.06)],.012,'gold',GO,6);ext(.13,.66,.06,[(-.05,0),(0,-.05),(.05,0),(0,.09)],.02,'chrome',CH,back=True)
    with T(-1.02,.0,.38,0,0,0):
        with T(0,.09,0,20,0,78):lathe(0,0,0,[(.0,0),(.02,0),(.1,.24),(.09,.32),(.03,.36),(.05,.42)],'fabric','#fff4dc',16);lathe(0,-.07,0,[(.012,0),(.03,.08)],'chrome',CH,10)
        sph(.12,.03,.03,.04,'cream',PK,n=8)

def gear(n,r,d,k=.16):
    p=[]
    for i in range(n):
        for o,q in((-.30,1-k),(-.17,1),(.17,1),(.30,1-k)):a=tau*(i+o)/n;p.append((r*q*cos(a),r*q*sin(a)))
    return p
def L_clockwork():
    # the solar system, as understood by a dishwasher
    with T(0,0,-.06,s=.95):
        IRR='#4a4c58'
        lathe(0,0,-.1,[(.86,0),(.86,.05),(.78,.1),(.7,.12)],'walnut',DW,40)
        ext(0,.17,-.1,gear(30,.72,.1,.1),.08,'brass',BR,.012,rx=-90,holes=[[(.5*cos(a)*q+0,.5*sin(a)*q) for a,q in [(tau*k/6+w,z) for w,z in((.12,1.08),(tau/6-.12,1.08),(tau/6-.2,.6),(.2,.6))]] for k in range(6)])
        ext(.62,.235,.26,gear(14,.27,.1,.18),.06,'copper',CU,.01,rx=-90,rz=6,holes=[[(.11*cos(a),.11*sin(a)) for a in [tau*i/16 for i in range(16)]]]);ext(-.66,.235,.2,gear(11,.21,.1,.2),.06,'steel',ST,.01,rx=-90);[cyl(x,.2,z,.05,.12,'brass','#f0c858',n=14) for x,z in((.62,.26),(-.66,.2))]
        lathe(0,.2,-.1,[(.2,0),(.16,.06),(.07,.14),(.06,.5),(.1,.54),(.06,.6),(.05,1.16),(.12,1.22),(.12,1.26)],'brass',BR,26)
        # upright gears at the back
        for x,y,n,r,c,f in((-.44,1.02,18,.36,CU,'copper'),(.36,.86,22,.42,BR,'brass'),(.8,1.42,14,.26,ST,'steel'),(-.86,1.5,16,.28,BR,'brass')):
            ext(x,y,-.44,gear(n,r,.1,.14),.07,f,c,.012,back=True,holes=[[(r*.62*cos(tau*k/5+a)*(q),r*.62*sin(tau*k/5+a)*q) for a,q in((.16,1.12),(tau/5-.16,1.12),(tau/5-.3,.56),(.3,.56))] for k in range(5)]);cyl(x,y,-.5,.05,.16,'steel',IRR,rx=90,n=14)
        for s in(-1,1):cyl(s*.62,.1,-.48,.03,1.9,'iron',IRR,n=10);tube([(-.9,1.0,-.48),(.9,1.0,-.48)],.02,'iron',IRR,7) if s>0 else None
        # the sun: a glowing pot with handles and rays
        with T(0,1.42,-.1,rz=-6):
            lathe(0,-.18,0,[(0,0),(.22,.0),(.29,.08),(.3,.28),(.32,.3)],'copper',CU,34);lathe(0,.12,0,[(.31,0),(.27,.12),(.14,.2),(0,.22)],'emit','#ff9410',30);sph(0,.37,0,.05,'gold','#ffe07a',n=12);[tor(k*.33,.02,0,.07,.02,'brass',BR,rx=90,n=16,m=6) for k in(-1,1)]
            for i in range(12):a=tau*i/12;lathe(.31*sin(a),.12,.31*cos(a),[(.035,0),(0,.16)],'gold','#ffd048',8,ry=math.degrees(a),rx=74)
            [sph(k*.09,.0,.29,.026,'gloss','#3a1a10',sy=1.3,n=8) for k in(-1,1)];tube([(-.06,-.07,.285),(0,-.1,.285),(.06,-.07,.285)],.01,'gloss','#3a1a10',5,sm=3)
        # arms with planets
        def arm(a,y,L,h,cw=True):
            x,z=sin(a)*L,-.1+cos(a)*L*.62;tube([(0,y,-.1),(x*.5,y+.01,(z+.1)*.5-.1),(x,y,z),(x,y+h,z)],[.022,.02,.016],'brass',BR,8,sm=5);cyl(0,y-.03,-.1,.085,.06,'brass','#f0c858',n=18);sph(x,y-.02,z,.03,'brass','#f0c858',n=8);return x,y+h,z
        x,y,z=arm(1.25,.72,1.16,.34)
        with T(x,y,z,10,0,12):# saucepan world with a lid ring
            lathe(0,-.12,0,[(0,0),(.15,0),(.18,.03),(.18,.22)],'gloss','#3a8ad8',28);tor(0,.02,0,.27,.02,'gold','#ffd868',n=34,m=6);tor(0,.02,0,.32,.01,'copper','#f0a878',n=34,m=5);lathe(0,.1,0,[(.19,0),(.12,.06),(0,.08)],'gloss','#f4f8ff',26);sph(0,.21,0,.03,'gloss',RD,n=10)
        x,y,z=arm(-1.3,.62,1.12,.36)
        with T(x,y,z,-16,0,-8):# kettle planet
            sph(0,0,0,.19,'gloss','#e04a3a',sy=.85,n=22);lathe(0,.14,0,[(.1,0),(.05,.04),(0,.05)],'gloss','#e04a3a',18);sph(0,.21,0,.028,'gloss','#22242c',n=8);tube([(-.14,.02,0),(-.26,.08,0),(-.3,.16,0)],[.04,.02],'gloss','#e04a3a',8,sm=3);tube(arcp(0,.08,0,.17,20,160,10,.24),.016,'gloss','#22242c',7)
        x,y,z=arm(.35,.88,.86,.12)
        with T(x,y+.08,z,0,14):sph(0,0,0,.12,'gloss','#58c078',n=18);[tor(0,q,0,math.sqrt(.0146-q*q),.01,'gloss','#d8f0c0',n=20,m=5) for q in(-.05,0,.05)];sph(.13,.1,.04,.035,'food','#fff8ec',n=10)
        x,y,z=arm(-.5,.76,.92,.14)
        with T(x,y+.09,z,0,30):# colander moon
            sph(0,0,0,.14,'chrome',CH,top=.5,n=22);tor(0,0,0,.145,.012,'chrome',CH,n=24,m=5);[sph(.14*sin(t)*sin(a),-.14*cos(t),.14*sin(t)*cos(a),.01,'paint','#2a2c36',n=5) for t in(.5,.9,1.25) for a in [k*tau/9 for k in range(9)]];sph(0,.0,0,.1,'cream','#fff4dc',n=14)
        x,y,z=arm(2.35,1.05,.9,.5);donut(x,y+.08,z,.1,.055,'#ff8ab8',ry=20,spr=16,seed=4)
        x,y,z=arm(-2.3,.98,.95,.62);sph(x,y+.1,z,.13,'glaze','#f0a030',n=18);leaf(x,y+.22,z,.12,.07,40,-40)
        # crank, oil can, loose cogs, spanner
        tube([(.7,.16,.1),(1.08,.16,.3),(1.08,.4,.3),(1.2,.4,.36)],.022,'iron',IRR,8);cyl(1.17,.4,.35,.03,.13,'gloss',RD,rx=90,rz=0,ry=60,n=12)
        with T(-1.06,0,.36):lathe(0,0,0,[(0,0),(.12,0),(.12,.09),(.03,.2),(.03,.23)],'copper',CU,20);tube([(0,.22,0),(.05,.32,0),(.19,.38,0)],[.018,.008],'copper',CU,7,sm=3);tor(-.12,.1,0,.05,.01,'copper',CU,rx=90,n=12,m=5)
        for x,z,r,n,c in((-.72,.52,.1,10,BR),(.36,.54,.08,9,CU),(.62,.56,.06,8,ST)):ext(x,.02,z,gear(n,r,.1,.2),.03,'brass',c,.006,rx=-90,holes=[[(r*.3*cos(a),r*.3*sin(a)) for a in [tau*i/10 for i in range(10)]]])
        for i in range(12):a=-1.3+2.6*i/11;sph(sin(a)*.8,.09,-.1+cos(a)*.8,.022,'brass','#f0c858',n=7)


def kernel(x,y,z,s,k=0,un=False):
    if un:sph(x,y,z,s*.42,'glaze','#e8a020',sy=1.3,n=7);return
    rr=random.Random(k*7+3)
    for i in range(3):a=i*tau/3+rr.random();blob(x+s*.42*sin(a),y+s*.3*(i%2)-s*.1,z+s*.42*cos(a),s*.62,'cream',['#fff6dc','#fffdf4','#ffe9a8'][(i+k)%3],amp=.22,f=3,n=7,seed=i+k)
def L_circus():
    # Madame Peanut, eleven stone of stuffing, never dropped a ball
    with T(0,0,-.1,s=.94):
        RE='#d8342c';CW='#fff4dc';EL='#8fa6c8';ED='#7890b6';BL='#2a6ac0'
        # half tent behind
        n=10
        for i in range(n):
            def f(u,v):
                a=((i+u)/n-.5)*pi*1.04;q=v;r=1.34*q**.8;return(sin(a)*r,2.42-.62*q**1.1-.02*sin(pi*u)*q,-.5+cos(a)*r*.52)
            grid(f,4,8,'fabric',[RE,CW][i%2],both=True,flip=True,jit=.02)
            def g(u,v):
                a=((i+u)/n-.5)*pi*1.04;return(sin(a)*1.35,1.81-v*(.13+.09*sin(pi*u)),-.5+cos(a)*1.35*.52)
            grid(g,7,3,'fabric',[CW,RE][i%2],both=True,flip=True,jit=.02);p=g(.5,1);sph(*p,.028,'gold',GO,n=8)
            # back wall drapes
            x0=-1.28+2.56*i/n;grid(lambda u,v:(x0+u*2.56/n,1.78-1.78*v,-.5+.03*sin(u*pi*2)),7,4,'fabric',[RE,CW][i%2],flip=True,jit=.02)
        sph(0,2.44,-.5,.06,'gold',GO,n=12)
        for s in(-1,1):cyl(s*1.28,0,-.4,.045,1.84,'paint',CW,n=12);[tube([(s*1.28+.047*cos(t+k*pi),.04+1.74*t/(tau*5),-.4+.047*sin(t+k*pi)) for t in [q*tau*5/50 for q in range(51)]],.014,'paint',RE,4) for k in(0,)];tube([(s*1.28,1.3,-.4),(s*1.06,1.2,-.42),(s*1.0,.9,-.44)],.02,'gold',GO,6,sm=3)
        # podium
        lathe(0,0,.0,[(.72,0),(.74,.05),(.66,.08),(.58,.44),(.64,.48),(.64,.55),(0,.56)],'gloss',BL,44);tor(0,.51,0,.645,.022,'gold',GO,n=44,m=7);tor(0,.05,0,.735,.025,'gold',GO,n=44,m=7)
        for i in range(12):
            a=tau*i/12;ext(sin(a)*.625,.26,cos(a)*.625,reg(5,.10,90,.045),.03,'paint','#ffd048' if i%2 else CW,ry=math.degrees(a),rx=-12)
        bulbs([(sin(a)*.67,.52,cos(a)*.67) for a in [tau*i/20 for i in range(20)]],.024,('#ffe6a0','#ff9a6a'))
        # elephant
        with T(.02,.56,-.06,-10):
            blob(0,.52,-.08,.40,'fabric',EL,sx=1.02,sy=.95,sz=1.12,amp=.025,n=28)
            for sx in(-1,1):
                for z in(.18,-.3):
                    cyl(sx*.21,0,z,.135,.36,'fabric',EL,r2=.15,n=18,b=.03);[sph(sx*.21+q*.07,.045,z+.115,.036,'gloss','#fff4e4',sy=.9,sz=.5,n=8) for q in(-1,0,1)];tor(sx*.21,.17,z,.142,.022,'fabric',RE if z>0 else '#ffd048',n=18,m=6)
            # saddle cloth
            grid(lambda u,v:((lambda a,z:(sin(a)*.43,.52+cos(a)*.405,z))((u-.5)*2.3,-.36+.5*v)),14,6,'velvet','#8a2a9a',both=True,flip=True);[sph(sin((i/9-.5)*2.3)*.437,.52+cos((i/9-.5)*2.3)*.41,.14,.024,'gold',GO,n=7) for i in range(10)]
            ext(.0,.95,-.1,reg(5,.09),.02,'gold',GO,rx=-90)
            with T(0,.86,.42,0,0):
                sph(0,0,0,.30,'fabric',EL,sy=.98,n=26)
                for k in(-1,1):
                    with T(k*.24,.03,-.04,k*-28):ext(k*.2,0,0,[(.27*cos(a)*(1+.10*sin(a*2)),.31*sin(a)) for a in [tau*i/22 for i in range(22)]],.06,'fabric',ED,.025,back=True);ext(k*.2,-.01,.03,[(.20*cos(a),.24*sin(a)) for a in [tau*i/20 for i in range(20)]],.02,'fabric','#f4a8bc',.008)
                    sph(k*.12,.07,.255,.05,'gloss','#17121c',n=12);sph(k*.12-.015,.09,.298,.015,'gloss','#ffffff',n=6);sph(k*.19,-.05,.22,.05,'fabric','#ff9ab0',sz=.4,n=10);tube([(k*.11,-.16,.22),(k*.15,-.22,.32),(k*.15,-.18,.42)],[.035,.03,.008],'gloss','#fff8ea',8,sm=3)
                T0=[(0,-.03,.24),(0,-.1,.42),(.02,-.02,.58),(.04,.2,.62),(.02,.38,.52),(.0,.48,.42)];tube(T0,[.115,.1,.085,.07,.06,.07],'fabric',EL,14,sm=5)
                c=np.array(T0)
                for t in(1.4,1.9,2.4,2.9,3.4,3.9):i=int(t);p=c[i]+(c[i+1]-c[i])*(t-i);d=c[i+1]-c[i];tor(*p,.092-.008*t,.009,'fabric',ED,n=16,m=5,rx=math.degrees(math.atan2(d[2],d[1])))
                # the ball
                with T(0,.72,.38,0,20,14):
                    cc=[RE,CW,'#ffd048',CW,BL,CW]
                    gore(lambda u,v,w:(sin(tau*u)*.235*sin(pi*v),-.235*cos(pi*v),cos(tau*u)*.235*sin(pi*v)),12,12,cc,fam='gloss',k=4);sph(0,.235,0,.04,'gloss','#ffd048',sy=.4,n=10)
                lathe(0,.25,-.06,[(.17,0),(.18,.02),(.12,.03),(.10,.14),(0,.15)],'velvet','#8a2a9a',20,rx=-14);tor(0,.285,-.07,.118,.016,'gold',GO,n=18,m=5,rx=-14)
            tube([(0,.55,-.5),(.06,.4,-.6),(.0,.26,-.6)],[.03,.02,.02],'fabric',EL,7,sm=3);sph(0,.24,-.6,.04,'fabric',ED,n=8)
        # popcorn cart bits, hoop, clubs, bucket of peanuts
        with T(-.98,.0,.28,14):
            for i in range(8):a0=tau*i/8;grid(lambda u,v:((.15+.05*v)*sin(a0+u*tau/8),.36*v,(.15+.05*v)*cos(a0+u*tau/8)),3,2,'paper',[RE,CW][i%2],jit=0)
            for i in range(12):a=i*2.4;q=.15*((i+.5)/12)**.5;kernel(q*sin(a),.37+.05*(1-q/.15),q*cos(a),.055,i)
        kernel(-.72,.04,.46,.05,3);kernel(-1.2,.04,.5,.05,5)
        with T(1.0,.0,.26,-20,-10):
            tor(0,.34,0,.31,.03,'paint',RE,rx=90,n=34,m=8);[flame(.31*cos(a),.34+.31*sin(a)+.02,0,.10) for a in [pi*i/6 for i in range(7)]];box(0,0,.02,.3,.04,.2,'paint',BL,.012)
        for i in range(3):
            with T(.6+.12*i,.045,.5-.02*i,30-20*i,0,90):lathe(0,-.12,0,[(0,0),(.018,.0),(.018,.1),(.045,.2),(.04,.28),(0,.31)],'gloss',[RE,'#ffd048',BL][i],12)

def L_microwave():
    # inside the magnetron: two minutes on high, and it is 0:01
    DG='#3a3e4c';WH='#e6eaf0';HO='#ff9a20'
    box(0,0,-.12,2.3,.16,.86,'steel','#8a909c',.03);[box(-1.0+i*.25,.05,.315,.14,.05,.02,'paint',['#ffc830','#22242c'][i%2],.004) for i in range(9)]
    with T(-.3,0,-.16):
        # end magnets, finned core, glowing cavity
        cyl(0,.16,0,.62,.16,'iron',DG,n=44);cyl(0,.32,0,.56,.08,'gloss','#d8342c',n=40);tor(0,.36,0,.56,.02,'chrome',CH,n=40,m=6)
        cyl(0,.4,0,.24,1.2,'emit','#ff7a14',n=28);cyl(0,.4,0,.27,.08,'copper',CU,n=28);cyl(0,1.52,0,.27,.08,'copper',CU,n=28)
        for i in range(5):
            y=.54+i*.215;ext(0,y,0,[(.47*cos(a),.47*sin(a)) for a in [tau*k/28 for k in range(28)]],.026,'copper',[CU,'#e08a54'][i%2],.006,rx=-90,back=True,holes=[[(.255*cos(a),.255*sin(a)) for a in [tau*k/24 for k in range(24)]]])
        for i in range(5):tor(0,.54+i*.215,0,.475,.022,'emit',['#ff5a10','#ff8a1c'][i%2],n=30,m=4)
        for k in range(6):a=k*tau/6+.3;cyl(sin(a)*.42,.4,cos(a)*.42,.022,1.2,'chrome',CH,n=10)
        cyl(0,1.6,0,.56,.09,'gloss','#d8342c',n=40);tor(0,1.645,0,.56,.02,'chrome',CH,n=40,m=6);cyl(0,1.69,0,.62,.13,'iron',DG,n=44);[cyl(sin(a)*.52,1.8,cos(a)*.52,.04,.04,'chrome',CH,n=6) for a in [k*tau/8 for k in range(8)]]
        lathe(0,1.82,0,[(.3,0),(.26,.1),(.13,.14),(.12,.2)],'gloss','#f0e4d0',28);cyl(0,2.02,0,.09,.12,'copper',CU,n=20);sph(0,2.2,0,.12,'emit','#ffc040',n=18);[tor(0,1.86+.05*k,0,.27-.045*k,.018,'gloss','#f0e4d0',n=26,m=6) for k in range(3)]
        # heavy coil round the outside
        tube([(.60*sin(t),.46+1.08*t/(tau*5),.60*cos(t)) for t in [q*tau*5/110 for q in range(111)]],.034,'copper','#f0a060',7)
        # waves of heat
        for k in range(3):
            q=.74+.12*k
            for s in(-1,1):tube([((q+.028*sin(v*26))*sin(s*(1.0+.12*k)),.66+v*.8,(q+.028*sin(v*26))*.6*cos(s*(1.0+.12*k))) for v in [i/26 for i in range(27)]],.014,'emit',['#ffb040','#ff8a3a','#ff5a4a'][k],5)
    # side boxes: transformer and clock
    with T(-1.08,.16,.0,14):
        box(0,0,0,.32,.5,.34,'plastic',WH,.04);[box(0,.1+.07*k,.172,.2,.025,.01,'plastic',DG,.004) for k in range(4)];coil(0,.5,0,.24,.10,6);tube([(0,.76,0),(.1,.96,-.05),(.34,.9,-.1)],.02,'rubber','#d8342c',7,sm=4)
    with T(.5,.16,-.36):
        box(.28,0,0,.94,2.0,.18,'plastic',WH,.05);box(.28,1.52,.09,.74,.32,.03,'paint','#0e1a1c',.03);txt('0:01',.28,1.585,.11,.19,'emit','#3affa0',.02,'crumb-bold')
        for i in range(12):box(.05+(i%3)*.23,1.32-(i//3)*.15,.095,.17,.1,.03,'gloss',['#f6f8fa','#f6f8fa','#f6f8fa'][i%3] if i<10 else ['#38c06a','#e8483a'][i%2],.015)
        txt('DING',.28,.62,.095,.12,'paint',DG,.012)
    # the bag bursting
    with T(.62,.16,.16,-10,0,-5):
        def bag(u,v):
            a=tau*u+pi;r=1+.10*sin(a*6)*v;w=.33*(1+.22*sin(pi*v)**.8);return(sin(a)*w*r,.92*v+.05*sin(a*7)*max(0,v-.8)*5*.6,cos(a)*w*.72*r)
        for i in range(14):grid(lambda u,v:bag((i+u)/14,v),4,12,'paper',['#e0342c','#fff6e4'][i%2],both=True,jit=.02)
        ext(0,.42,.285,reg(14,.26,90,.2),.03,'paint','#ffd040');txt('POP!',0,.36,.305,.135,'paint','#d8281c',.02)
        for i in range(22):a=i*2.4;q=.27*((i%11+.5)/11)**.5;kernel(q*sin(a),.86+.12*(1-q/.27)+.12*(i>10),q*.72*cos(a),.105,i)
    rr=random.Random(6)
    for i in range(30):
        t=(i+.5)/30;a=i*2.4;q=.12+.62*t;x=.70+q*sin(a)*.85;y=1.32+.85*t-.75*q*q*(.6+.4*abs(sin(i)));z=.2+.3*cos(a)*q
        if y>.2 and z<.6:kernel(x,min(2.28,y),max(-.12,z),.075,i,un=i%6==5)
    for i in range(9):kernel([-1.1,-.8,-.5,-.2,.1,.95,1.15,1.3][i%8]+rr.uniform(-.08,.08),.045,.42+.13*rr.random(),.065,i,un=i%5==4)
    for i in range(8):sph(-.55+.13*i,.19,.22+.04*sin(i*3),.026,'glaze','#e8a020',n=7)

def arrow2(s):return [(q*s,w*s) for q,w in((0,.5),(.46,.02),(.2,.02),(.2,-.46),(-.2,-.46),(-.2,.02),(-.46,.02))]
def L_arcade():
    # Bunny Hop Hero: two players, eight arrows, no mercy
    with T(0,0,-.05):
        DG='#262638';PU='#6a3ad0';PK='#ff3a9a';CY='#28c8ff';YE='#ffd030';GN='#58e85a'
        box(0,0,.02,2.36,.14,1.08,'plastic',DG,.03);box(0,.09,.565,2.3,.03,.015,'emit',PK,.004)
        for s in(-1,1):
            for i in range(3):
                for j in range(3):
                    x=s*.58+(i-1)*.33;z=.12+(j-1)*.3;up=(i,j) in((1,0),(0,1),(2,1),(1,2))
                    if up:
                        rot={(1,0):0,(0,1):90,(2,1):-90,(1,2):180}[(i,j)];c={(1,0):CY,(0,1):PK,(2,1):YE,(1,2):GN}[(i,j)]
                        box(x,.14,z,.31,.03,.28,'gloss','#1a1a28',.01)
                        with T(x,.175,z,rot):ext(0,0,0,arrow2(.23),.012,'emit',c,.003,rx=-90)
                        tube([(x+a,.172,z+b) for a,b in((-.145,-.13),(.145,-.13),(.145,.13),(-.145,.13))],.008,'emit',c,4,closed=True)
                    else:box(x,.14,z,.31,.025,.28,'steel','#b0b8c8',.01)
            # rear bars
            tube([(s*.58-.36,.14,-.30),(s*.58-.36,.86,-.30),(s*.58-.26,.94,-.30),(s*.58+.26,.94,-.30),(s*.58+.36,.86,-.30),(s*.58+.36,.14,-.30)],.035,'chrome',CH,10,sm=4);tube([(s*.58-.24,.94,-.30),(s*.58+.24,.94,-.30)],.048,'rubber','#e8342c',10)
        # cabinet
        box(0,.0,-.5,1.5,2.1,.3,'plastic',DG,.04)
        for s in(-1,1):
            ext(s*.77,0,-.42,[(-.3,0),(.12,0),(.12,.8),(.0,1.0),(.02,1.7),(.16,1.86),(.16,2.3),(-.3,2.3)],.07,'gloss',PU,.02,ry=-90,back=True);tube([(s*.77,y,z) for y,z in((.05,-.285),(.8,-.285),(1.0,-.40),(1.7,-.385),(1.86,-.25),(2.3,-.25))],.02,'emit',[CY,PK][s>0],6)
        with T(0,1.42,-.33,0,-8):
            box(0,-.38,0,1.34,.78,.06,'plastic','#14141e',.03);box(0,-.33,.03,1.22,.68,.012,'emit','#2a1458',.004);[cyl(x,y,.036,r,.004,'emit',c,rx=90,n=20) for x,y,r,c in((-.3,.05,.22,'#4a1c86'),(.34,-.08,.26,'#3a1870'))]
            cs=[PK,GN,CY,YE];rt=[90,180,0,-90]
            for s in(-1,1):
                for k in range(4):
                    x=s*.40+(k-1.5)*.1;ext(x,.27,.045,[(a,b) for a,b in arrow2(.085)],.006,'emit','#9a9ac0',.001,rz=rt[k])
                    for q in range(2):yy=.13-.17*q-.06*((k*2+q*3+(s>0))%3);ext(x,yy,.045,arrow2(.085),.008,'emit',cs[k],.001,rz=rt[k])
            # the hero on screen
            sph(0,-.12,.05,.10,'emit','#fff0f8',sz=.15,n=16);sph(0,.04,.05,.075,'emit','#fff0f8',sz=.15,n=16);[ext(k*.035,.15,.05,[(-.02,-.06),(.02,-.06),(.028,.04),(0,.09),(-.028,.04)],.01,'emit','#fff0f8',.002,rz=-k*12) for k in(-1,1)];[sph(k*.028,.05,.064,.011,'gloss','#17121c',sz=.4,n=6) for k in(-1,1)];[tube([(k*.08,-.07,.05),(k*.15,.01*k+.0,.05)],.018,'emit','#fff0f8',5) for k in(-1,1)];[sph(k*.05,-.22,.05,.03,'emit','#fff0f8',sz=.3,n=8) for k in(-1,1)]
            txt('PERFECT!',0,-.31,.04,.07,'emit',YE,.012)
        # button shelf and speakers
        box(0,.8,-.3,1.46,.12,.26,'plastic',PU,.03)
        for s in(-1,1):[cyl(s*.4+(k-1)*.12,.915,-.24,.04,.03,'emit',[PK,GN,CY][k],n=14) for k in range(3)];cyl(s*.42,.46,-.345,.26,.03,'chrome',CH,rx=90,n=34);cyl(s*.42,.46,-.325,.235,.02,'rubber','#30303e',rx=90,n=30);tor(s*.42,.46,-.30,.17,.012,'emit',[CY,PK][s>0],rx=90,n=28,m=5);sph(s*.42,.46,-.31,.08,'gloss',YE,sz=.5,n=14)
        box(0,.2,-.34,.24,.42,.04,'steel',ST,.015);[box(0,.44-.12*k,-.315,.08,.02,.01,'paint','#17121c',.002) for k in(0,1)];txt('1 BUN',0,.5,-.315,.045,'paint','#d8342c',.006)
        # marquee
        box(0,1.9,-.38,1.5,.42,.34,'plastic',DG,.05);box(0,1.94,-.215,1.36,.34,.03,'gloss',PK,.03);txt('HOP HOP HERO',0,2.055,-.195,.1,'paint','#ffffff',.025);bulbs([(-.68+i*.0972,y,-.19) for i in range(15) for y in(1.955,2.265)],.02,('#ffe48a','#ffffff'))
        for s in(-1,1):ext(s*.42,2.31,-.36,[(-.06,0),(.06,0),(.085,.13),(.0,.25),(-.085,.13)],.07,'gloss','#ffffff',.02,rz=-s*14,back=True);ext(s*.42,2.335,-.32,[(-.03,0),(.03,0),(.045,.1),(0,.17),(-.045,.1)],.01,'paint','#ff9ac8',.002,rz=-s*14)
        # snacks and tokens
        with T(1.32,0,.28,-12):lathe(0,0,0,[(0,0),(.1,0),(.13,.3),(.12,.3),(.11,.26),(0,.26)],'paper',CY,20);tube([(0,.2,0),(.04,.46,0)],.012,'paper','#ffffff',6);txt('FIZZ',0,.12,.115,.05,'paint','#ffffff',.008)
        for i in range(7):cyl(-1.28+.05*(i%2),.016*i,.3+.02*sin(i*2),.055,.014,'gold',['#ffd868',GO][i%2],n=16)
        ext(-1.3,.012,.5,reg(5,.0+.07,90,.03),.02,'gold','#ffd868',rx=-90)

def L_sprinkle():
    # tank number four: assorted
    SC=['#ff4a6a','#ff9a30','#ffd838','#5ad860','#38b8ff','#a868f0','#ffffff','#ff8ad0'];WH='#f4f0f6';PK='#ff7ab4'
    for sx in(-1,1):
        for z in(-.42,.06):
            tube([(-.42+sx*.52,0,z),(-.42+sx*.46,1.0,z)],.045,'paint',PK,10);cyl(-.42+sx*.52,0,z,.085,.04,'chrome',CH,n=16)
        tube([(-.42+sx*.49,.42,-.42),(-.42+sx*.49,.42,.06)],.025,'paint',PK,7)
    tube([(-.92,.42,.06),(.08,.42,.06)],.025,'paint',PK,7)
    # hopper: box on top, wedge below, glass in front
    X=-.42
    box(X,1.02,-.44,1.24,1.18,.06,'plastic',WH,.02);[box(X+s*.6,1.02,-.19,.06,1.18,.54,'plastic',WH,.02) for s in(-1,1)];box(X,2.18,-.42,1.36,.07,.12,'gloss',PK,.02);[box(X+s*.62,2.18,-.19,.12,.07,.6,'gloss',PK,.02) for s in(-1,1)];box(X,2.18,.09,1.36,.07,.08,'gloss',PK,.02);box(X,1.0,.09,1.36,.07,.08,'gloss',PK,.02)
    ext(X,1.0,-.18,[(-.62,0),(.62,0),(.16,-.42),(-.16,-.42)],.5,'gloss',PK,.02,back=True);cyl(X,.44,-.14,.15,.2,'chrome',CH,n=24)
    ext(X,1.62,.075,rrect(1.14,1.06,.02),.008,'glass','#eaf6ff')
    # layered sprinkles
    for k in range(6):
        y=1.05+k*.16;box(X,y,-.2,1.13,.165,.42,'glaze',SC[k],.01)
        for i in range(16):
            with T(X-.50+(i%8)*.143+R.uniform(-.03,.03),y+.045+.075*(i//8)+R.uniform(-.02,.02),.022,0,0,R.random()*180):cyl(0,-.035,0,.02,.07,'glaze',SC[(k+(i%4==0)*R.randrange(8))%8],n=5,b=.012)
    blob(X,2.02,-.2,.5,'glaze',SC[6],sx=1.05,sy=.26,sz=.38,amp=.1,n=20)
    for i in range(44):
        a=i*2.4;q=((i+.5)/44)**.5
        with T(X+.5*q*sin(a),2.03+.125*math.sqrt(1-q*q),-.2+.18*q*cos(a),R.random()*180,0,R.uniform(50,130)):cyl(0,-.04,0,.021,.08,'glaze',SC[i%8],n=5,b=.012)
    # portholes of trouble: face on the glass rim, sign, gauge, wheel
    sign('SPRINKLES',X,2.33,-.2,1.1,.2,.115,'#fff4dc','#d8307a',rx=-14,fam='paint');[cyl(X+s*.42,2.2,-.22,.018,.06,'chrome',CH,n=8) for s in(-1,1)]
    [eyes(X,.84,.075,.34,.42)];tube([(X-.09,.745,.075),(X,.71,.075),(X+.09,.745,.075)],.014,'gloss','#7a1a4a',5,sm=3)
    with T(X-.72,.92,-.12,-20):cyl(0,0,0,.085,.03,'chrome',CH,rx=90,n=22);cyl(0,0,.03,.07,.006,'paper','#ffffff',rx=90,n=20);box(0,-.005,.037,.008,.055,.005,'paint',RD,.001,rz=-40);tube([(0,0,0),(.1,-.0,-.02),(.16,.1,-.06)],.016,'chrome',CH,6)
    # rainbow chute
    P=[(X+.04,.66,-.04),(X+.34,.86,.02),(.24,.90,.06),(.62,.74,.12),(.84,.56,.17)];p=np.array(P);q=[]
    for i in range(4):
        a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,4)]
        for s in range(6):t=s/6;q.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    q.append(p[-1]);q=np.array(q);m=len(q);RB=['#ff4a5a','#ff9a30','#ffd838','#5ad860','#38b8ff','#a868f0']
    def ch(w,v):t=v*(m-1);i=min(m-2,int(t));c=q[i]+(q[i+1]-q[i])*(t-i);return(c[0],c[1]+.5*(abs(w)**2)*.34,c[2]+w*.46)
    for k in range(6):grid(lambda u,v:ch(-.5+(k+u)/6,v),3,22,'gloss',RB[k],both=True,flip=False)
    for s in(-1,1):tube([(lambda c:(c[0],c[1]+.01,c[2]))(ch(s*.5,j/21)) for j in range(22)],.026,'chrome',CH,8)
    for x,h in((.24,.8),(.66,.62)):[tube([(x,0,z),(x,h,z)],.022,'chrome',CH,7) for z in(-.12,.3)]
    for i in range(50):
        v=R.random();w=R.uniform(-.34,.34);c=ch(w,v)
        with T(c[0],c[1]+.03,c[2],R.random()*180,0,90):cyl(0,-.035,0,.018,.07,'glaze',SC[i%8],n=5,b=.01)
    # catching bowl with a giant doughnut in it
    with T(1.06,0,.2):
        lathe(0,0,0,[(0,0),(.2,0),(.21,.05),(.32,.2),(.36,.33),(.34,.33),(.3,.2)],'gloss','#38b8c8',34);tor(0,.33,0,.35,.014,'gloss','#ffffff',n=34,m=6);cyl(0,.2,0,.305,.05,'glaze','#ffd838',n=26);donut(0,.32,0,.165,.085,'#ff8ad0',rx=-90,spr=40,seed=7)
        for i in range(34):
            a=i*2.4;d=.29*((i+.5)/34)**.5
            with T(d*sin(a),.265,d*cos(a),i*50,0,90):cyl(0,-.035,0,.018,.07,'glaze',SC[i%8],n=5,b=.01)
    for i in range(9):t=i/9;c=(.84+.16*t,.56-.2*t*t,.17+.03*sin(i*2));cyl(c[0],c[1],c[2]+R.uniform(-.1,.1),.018,.07,'glaze',SC[i%8],n=6,rz=R.random()*180)
    # lever, steps, spill
    tube([(X+.6,1.2,-.1),(X+.8,1.24,.0),(X+.86,1.56,.1)],.02,'chrome',CH,7,sm=3);sph(X+.865,1.6,.11,.055,'gloss',RD,n=14)
    with T(X-.36,0,.36,0,-14):
        for s in(-1,1):box(s*.15,0,0,.035,1.06,.035,'oak',TN,.006)
        for k in range(5):cyl(-.15,.14+k*.2,0,.014,.3,'oak','#c89050',rz=-90,n=8)
    with T(X+.16,0,.38):cyl(0,0,0,.15,.26,'gloss','#a868f0',n=24);tor(0,.26,0,.15,.012,'chrome',CH,n=24,m=5);[cyl(.09*sin(k*2.4)*(k/14)**.4,.25,.09*cos(k*2.4)*(k/14)**.4,.018,.07,'glaze',SC[k%8],n=6,rz=70+k*17,ry=k*40) for k in range(14)]
    for i in range(34):
        with T(R.uniform(-1.1,1.4),.02,R.uniform(.4,.55),R.random()*180,0,90):cyl(0,-.035,0,.018,.07,'glaze',SC[i%8],n=5,b=.01)

def banana(x,y,z,s,ry=0,rx=0,rz=0,c='#ffd82a'):
    with T(x,y,z,ry,rx,rz,s):tube([(0,.0,0),(.05,.1,0),(.07,.22,0),(.03,.36,0),(-.03,.44,0)],[.022,.05,.058,.045,.02],'glaze',c,7,sm=3);cyl(-.03,.43,0,.018,.06,'bark','#7a5a28',n=6,rz=36);sph(0,.0,0,.022,'bark','#5a4020',n=6)
def bunch(x,y,z,s,n=7,ry=0):
    with T(x,y,z,ry,s=s):
        for i in range(n):a=(i/(n-1)-.5)*2.4;banana(.05*sin(a),-.44,.05*cos(a),1,ry=math.degrees(a)-90,rz=-16,c=['#ffd82a','#f8c818'][i%2])
        for i in range(max(2,n-2)):a=(i/(n-3)-.5)*2.0;banana(.04*sin(a),-.28,.04*cos(a)+.02,.85,ry=math.degrees(a)-90,rz=-24,c='#ffe04a')
        cyl(0,-.06,0,.045,.16,'bark','#7a5a28',n=8)
def L_bananalair():
    # all hail Bobo, who peeled first
    with T(0,0,-.02,s=.98):
        SA='#a89a78';SB='#8c8060';MO='#5f8a3c';AU='#ffc428'
        for i in range(3):box(0,i*.1,-.1,2.5-i*.24,.1,1.1-i*.18,'stone',[SB,SA,'#b8aa88'][i],.02)
        for s in(-1,1):
            for j in range(5):box(s*.92+.01*sin(j*3),.3+j*.29,-.2,.46-.02*(j%2),.28,.46,'stone',[SA,SB][j%2],.03)
            # carved banana and frowny block
            with T(s*.92,.98,.045):tube([(-s*.1,.17,0),(s*.06,.06,0),(s*.07,-.1,0),(-s*.08,-.2,0)],[.012,.045,.045,.012],'gold',AU,8,sm=4)
            ext(s*.92,.52,.045,reg(4,.12),.03,'stone','#c4b694');ext(s*.92,.52,.06,reg(4,.06),.03,'emit','#40e0a0',.005)
            box(s*.92,1.74,-.2,.58,.1,.56,'stone','#b8aa88',.025)
            # torch bowls
            lathe(s*.92,.0+1.84,-.12,[(.0,0),(.08,.0),(.17,.1),(.18,.13),(.14,.12),(0,.06)],'copper',CU,20);fire(s*.92,1.92,-.1,.2,.3,4,.06)
        ext(0,1.6,-.24,[(-1.1,.0),(-.42,.0),(-.3,.14),(.3,.14),(.42,.0),(1.1,.0),(1.0,.26),(.62,.34),(.5,.52),(-.5,.52),(-.62,.34),(-1.0,.26)],.4,'stone',SA,.03,back=True)
        # monkey crest on the lintel
        with T(0,1.93,-.02):
            sph(0,0,0,.16,'stone','#c4b694',sz=.45,n=18);[sph(k*.19,.01,-.01,.075,'stone','#c4b694',sz=.4,n=12) for k in(-1,1)];[sph(k*.055,.035,.065,.03,'emit','#40e0a0',sz=.5,n=8) for k in(-1,1)];tube([(-.07,-.06,.065),(0,-.085,.075),(.07,-.06,.065)],.012,'paint','#5a5040',5,sm=3)
        box(0,.3,-.46,1.4,1.5,.05,'paint','#1c3a2a',.005);[ext(0,1.05,-.42,[(sin(a-.06)*.2,cos(a-.06)*.2),(sin(a+.06)*.2,cos(a+.06)*.2),(sin(a+.09)*.72,cos(a+.09)*.72),(sin(a-.09)*.72,cos(a-.09)*.72)],.012,'emit','#d8a01c',.002) for a in [tau*i/14 for i in range(14)] if abs(sin(a))*.72<.7]
        # idol on his pedestal
        lathe(0,.3,.0,[(.4,0),(.4,.05),(.32,.09),(.3,.24),(.38,.3),(.38,.35),(0,.36)],'stone','#c4b694',8);[ext(sin(a)*.3,.46,cos(a)*.3,reg(3,.06),.02,'gold',AU,ry=math.degrees(a)) for a in [(i-1.5)*tau/8 for i in range(4)]]
        with T(0,.62,.06,-6,s=1.1):
            G='#f8b01c'
            blob(0,.27,0,.24,'gloss',G,sy=1.12,sz=.9,amp=.01,n=22);sph(0,.25,.1,.17,'gloss','#fff0b4',sz=.8,n=18)
            with T(0,.66,.03):
                sph(0,0,0,.21,'gloss',G,n=24);sph(0,-.05,.12,.135,'gloss','#fff0b4',sx=1.15,sy=.85,n=18);[sph(k*.065,.05,.13,.085,'gloss','#fff0b4',n=14) for k in(-1,1)];[sph(k*.065,.05,.205,.03,'gloss','#1a5a3a',sy=1.3,n=10) for k in(-1,1)];[(sph(k*.235,.01,-.01,.085,'gloss',G,sz=.45,n=14),sph(k*.235,.01,.025,.055,'gloss','#fff0b4',sz=.35,n=12)) for k in(-1,1)]
                tube([(-.07,-.08,.235),(0,-.105,.25),(.07,-.08,.235)],.012,'paint','#7a4a10',5,sm=3);sph(0,-.015,.25,.022,'paint','#7a4a10',sx=1.4,sy=.7,n=8);[leaf(0,.19,0,.13,.05,k*72,-64,G,.7,fam='glaze') for k in range(5)]
                tor(0,.13,.0,.165,.022,'gloss','#fff0b4',n=24,m=6,rx=-6);sph(0,.15,.17,.032,'glaze',RD,n=10)
            for k in(-1,1):tube([(k*.15,.08,.05),(k*.33,.12,.17),(k*.2,.03,.26)],[.09,.085,.06],'gloss',G,10,sm=4);sph(k*.19,.035,.29,.065,'gloss','#fff0b4',sz=1.3,sy=.7,n=10)
            tube([(-.18,.42,.04),(-.32,.28,.1),(-.2,.2,.22)],[.06,.055,.05],'gloss',G,9,sm=4);sph(-.18,.2,.23,.06,'gloss','#fff0b4',n=10)
            tube([(.18,.42,.04),(.36,.46,.1),(.37,.68,.14)],[.06,.055,.05],'gloss',G,9,sm=4);sph(.37,.72,.14,.065,'gloss','#fff0b4',n=12)
            banana(.36,.62,.18,1.15,rz=-4);tube([(-.05,.12,-.2),(-.3,.05,-.22),(-.4,.2,-.18),(-.3,.3,-.16)],.03,'gloss',G,8,sm=5)
            for i in range(8):t=i/7;sph(-.13+.26*t,.45-.13*sin(pi*t),.16+.07*sin(pi*t),.022,'glaze',['#e83a5a','#2ab0e8'][i%2],n=7)
        # offerings
        bunch(-.52,.7,.28,.75,7,-14);bunch(.55,.7,.28,.75,7,14)
        for s in(-1,1):lathe(s*.53,.2,.30,[(0,0),(.12,0),(.17,.04),(.0,.05)],'clay','#c8643c',20)
        for x,z,ry in((-.2,.5,40),(.24,.52,-30)):ext(x,.02,z,[(0,0)]+[(.15*cos(a)*(1 if i%2 else .35),.15*sin(a)*(1 if i%2 else .35)) for i,a in enumerate([tau*i/8 for i in range(8)])][1:],.03,'food','#ffe04a',rx=-90,ry=ry)
        # vines and leaves, moss
        for k,(x0,l) in enumerate(((-1.12,1.5),(-.62,.62),(-.32,.32),(.4,.42),(.66,.7),(1.14,1.35))):
            y0=1.94 if abs(x0)<1 else 1.8;pts=[(x0+.05*sin(i*1.4+k),y0-l*i/6,(.0 if abs(x0)<1 else .06)+.03*cos(i+k)) for i in range(7)];tube(pts,.017,'leaf','#4a7a2a',5,sm=2);[leaf(*p,.17,.1,i*97+k*40,-14,['#5a9a3a','#6cae48'][(i+k)%2]) for i,p in enumerate(pts)];[leaf(pts[i][0],pts[i][1],pts[i][2],.15,.09,i*97+180,-14,'#4a8a34') for i in(1,3,5)]
        for i,(x,y,z,r) in enumerate(((-1.0,.3,.06,.12),(1.06,.3,.08,.14),(-.6,2.1,-.1,.13),(.5,2.13,-.12,.12),(1.05,1.84,.04,.09),(-1.16,.1,.3,.12),(1.2,.1,.26,.12))):blob(x,y,z,r,'moss',MO,sy=.4,amp=.25,f=4,n=14,seed=i)
        for s in(-1,1):
            for k in range(7):leaf(s*1.2,.0,.0,.52-.03*k,.17,s*90+(k-3)*34,-62+4*(k%3),['#4a9a3a','#5cb048'][k%2],.7,n=8)

def L_attic():
    # Sir Bobbin rides again, mostly over the luggage
    with T(.03,0,-.04,s=.93):
        def trunk(x,y,z,w,h,d,c,ry=0,strap='#6a3e22'):
            with T(x,y,z,ry):
                box(0,0,0,w,h*.72,d,'leather',c,.025);box(0,h*.74,0,w+.02,h*.26,d+.02,'leather',c,.05)
                [box(q*w*.32,-.003,0,.06,h+.012,d+.034,'leather',strap,.012) for q in(-1,1)];[box(q*w*.32,h*.55,d/2+.02,.08,.09,.02,'brass',BR,.008) for q in(-1,1)];box(0,h*.6,d/2+.01,.12,.14,.025,'brass',BR,.012);cyl(0,h*.62,d/2+.03,.016,.012,'paint','#2a1a10',rx=90,n=8)
                for sx in(-1,1):
                    for yy in(0,h*.62):box(sx*(w/2-.02),yy,d/2-.02,.07,.07,.07,'brass',BR,.012)
                tube([(-.1,h*.36,d/2+.01),(-.07,h*.30,d/2+.05),(.07,h*.30,d/2+.05),(.1,h*.36,d/2+.01)],.014,'leather',strap,6,sm=3)
        trunk(-.12,0,-.12,1.36,.44,.72,'#8a4a34',0);trunk(-.16,.44,-.12,1.12,.36,.60,'#3f7a78',4,'#c89048')
        for x,y,c,t in((.3,.2,'#ffe8b0','JAM'),(-.36,.62,'#f8c8c0','PIE')):ext(x,y-.0,.262 if y<.5 else .222,rrect(.22,.13,.02),.012,'paper',c,.002,rz=6);txt(t,x,y-.03,.27 if y<.5 else .23,.055,'paint','#a83a2a',.008,rz=6)
        # rocking horse
        with T(-.16,.82,-.1,14):
            HO='#e8b878';MA='#8a3a2a';RK='#c8342c'
            for s in(-1,1):tube([(-.68,.2,s*.19),(-.4,.06,s*.19),(0,.02,s*.19),(.4,.06,s*.19),(.68,.2,s*.19)],.035,'gloss',RK,9,sm=4)
            for x in(-.36,.36):cyl(x,.08,-.21,.022,.42,'gloss','#ffd048',rx=90,n=9)
            blob(0,.58,0,.25,'fabric',HO,sx=1.5,sy=.86,sz=.82,amp=.03,n=26)
            for x,sx in((-.28,-1),(.28,1)):
                for s in(-1,1):tube([(x,.5,s*.12),(x+sx*.08,.3,s*.16),(x+sx*.10,.1,s*.19)],[.09,.06,.05],'fabric',HO,10,sm=3);cyl(x+sx*.10,.05,s*.19,.06,.07,'gloss','#4a2a1c',n=14)
            tube([(.24,.64,0),(.38,.84,0),(.44,1.04,0)],[.17,.13,.115],'fabric',HO,14,sm=4)
            tube([(.40,1.08,0),(.54,1.06,0),(.70,.96,0)],[.125,.115,.085],'fabric',HO,14,sm=4);sph(.70,.955,0,.095,'fabric','#f8dcb0',n=14)
            for s in(-1,1):
                ext(.36,1.17,s*.07,[(-.04,0),(.04,0),(0,.13)],.03,'fabric',HO,.008,ry=30,back=True);sph(.52,1.10,s*.10,.035,'gloss','#17121c',n=10);sph(.53,1.115,s*.13,.011,'gloss','#ffffff',n=5);sph(.76,.98,s*.05,.014,'gloss','#5a2a1a',n=6)
                tube([(.66,1.04,s*.09),(.60,.93,s*.105),(.42,.98,s*.12),(.40,1.14,s*.10)],.014,'leather',RK,6,sm=3);tube([(.62,.93,s*.105),(.4,.82,s*.17),(.16,.86,s*.09)],.012,'leather',RK,5,sm=4);tube([(.05,.72,s*.18),(.05,.4,s*.24)],.012,'leather','#6a3e22',5);tor(.05,.36,s*.24,.045,.012,'brass',BR,rx=90,ry=90,n=12,m=5)
            for i in range(16):t=i/15;x,y=.40-.24*t+.06*sin(pi*t),1.20-.44*t;tube([(x,y,0),(x-.09,y+.03-.0*t,.05*(-1)**i),(x-.13,y-.1,.10*(-1)**i)],[.04,.035,.015],'fabric',MA,7,sm=3)
            for i in range(8):a=(i-3.5)*.05;tube([(-.36,.66,a*.4),(-.52,.70,a),(-.60,.48,a*1.6),(-.56,.28,a*1.8)],[.03,.035,.03,.01],'fabric',MA,6,sm=3)
            grid(lambda u,v:((v-.5)*.36,.60+.235*cos((u-.5)*2.5)+.05*abs(2*v-1)**2,.235*sin((u-.5)*2.5)),12,6,'velvet','#3a62b4',both=True);[sph(-.17+.34*q,.60+.24*cos(1.25)+.05,s*.235*sin(1.25),.018,'gold',GO,n=6) for q in(0,.33,.66,1) for s in(-1,1)]
            ext(.02,.56,.222,reg(5,.05,90,.022),.02,'gold',GO);box(-.24,.46,.2,.10,.09,.02,'quilt','#e88a9a',.004,rz=10)
        # floor lamp with fringed shade
        with T(1.12,0,-.22):
            lathe(0,0,0,[(.2,0),(.2,.03),(.06,.08),(.03,.14),(.05,.3),(.025,.4),(.025,1.5)],'brass',BR,20);cyl(0,1.55,0,.06,.16,'emit','#ffe2a0',n=12)
            grid(lambda u,v:((lambda a,r:(sin(a)*r,2.05-.52*v+.0*sin(a*8),cos(a)*r))(tau*u+pi,(.13+.23*v**1.5)*(1+.035*cos((tau*u)*8)*v))),65,8,'fabric','#e87a5a',both=True,flip=True);[tor(0,y,0,r,.016,'fabric','#ffe0a8',n=36,m=6) for y,r in((1.53,.365),(2.05,.13))]
            for i in range(26):a=tau*i/26;tube([(sin(a)*.365,1.52,cos(a)*.365),(sin(a)*.37,1.42,cos(a)*.37)],[.008,.016],'fabric','#ffe0a8',4)
            tube([(.08,1.5,.05),(.1,1.28,.06)],.005,'brass',BR,4);sph(.1,1.27,.06,.018,'brass',BR,n=7);lathe(0,2.06,0,[(.03,0),(.02,.05),(.035,.08),(0,.12)],'brass',BR,12)
        # gramophone on a hatbox stack
        with T(.86,0,.26,-24):
            cyl(0,0,0,.24,.2,'quilt','#f0c8d0',n=30);tor(0,.2,0,.245,.02,'fabric','#8a5a9a',n=30,m=6);cyl(0,.2,0,.25,.03,'quilt','#f0c8d0',n=30)
            box(0,.23,0,.4,.17,.36,'walnut','#74452a',.02);box(0,.23,0,.44,.03,.4,'walnut',DW,.01);cyl(0,.40,0,.16,.015,'gloss','#1a1a22',n=28);cyl(0,.415,0,.05,.004,'paint','#e8483a',n=16);[tor(0,.415,0,q,.0025,'gloss','#3a3a46',n=26,m=4) for q in(.08,.11,.14)];tube([(.2,.31,0),(.27,.31,0),(.27,.23,.04)],.012,'brass',BR,6);sph(.27,.22,.05,.022,'gloss',RD,n=8)
            C0=[np.array(c) for c in((-.15,.42,-.14),(-.17,.60,-.2),(-.08,.74,-.16),(.0,.80,.0),(.03,.84,.12))];tube(C0,[.022,.03,.045,.075,.11],'brass',BR,14,sm=5,caps=False);sph(.03,.84,.12,.10,'paint','#3a2410',n=12)
            with T(.03,.84,.11,14,68):
                grid(lambda u,v:((lambda a,r:(sin(a)*r,.28*v,cos(a)*r))(tau*u+pi,.105+.24*v**2.0*(1+.05*cos(tau*u*8)))),57,8,'brass','#f0c050',both=True,flip=True);tube([(sin(a)*(.345+.012*cos(a*8+pi*8)),.28,cos(a)*(.345+.012*cos(a*8+pi*8))) for a in [tau*i/56 for i in range(56)]],.012,'brass',BR,5,closed=True)
            for k,(x,y,z) in enumerate(((.3,1.18,.3),(.44,1.06,.3))):sph(x,y,z,.035,'gloss','#2a2a34',sx=1.3,n=8);tube([(x+.035,y,z),(x+.035,y+.14,z),(x+.09,y+.1,z)],.009,'gloss','#2a2a34',5)
        # old frame, ball, books, birdhouse of dust
        with T(-1.12,0,-.26,16,-10,3):
            ext(0,.62,0,rrect(.7,.92,.05),.06,'gold',GO,.02,back=True,holes=[rrect(.52,.74,.03)]);box(0,.24,-.015,.54,.76,.02,'paint','#8ab0a0',.002);sph(0,.62,.0,.16,'fabric','#e8a84a',sz=.2,n=16);sph(-.12,.77,0,.05,'fabric','#e8a84a',sz=.3,n=10);sph(.12,.77,0,.05,'fabric','#e8a84a',sz=.3,n=10);blob(0,.34,0,.2,'fabric','#7a3a5a',sz=.15,sy=.7,n=14);eyes(0,.64,.035,.13,.45);tube([(-.05,.57,.035),(0,.555,.036),(.05,.57,.035)],.008,'paint','#5a2a1a',4,sm=2)
        for i,(c,w,ry) in enumerate((('#a83a3a',.36,8),('#3a6a8a',.32,-10),('#c8a040',.3,16))):
            with T(-.98,.075*i,.32,ry):box(0,0,0,w,.07,.26,'leather',c,.01);box(0,.01,.012,w-.03,.05,.25,'paper','#f4e8c8',.003)
        with T(-.98,.225,.32):lathe(0,0,0,[(0,0),(.05,0),(.045,.05),(.02,.08),(.03,.13),(0,.15)],'brass',BR,12)
        with T(.3,.1,.5,30,20,15):gore(lambda u,v,w:(sin(tau*u)*.1*sin(pi*v),-.1*cos(pi*v),cos(tau*u)*.1*sin(pi*v)),6,9,['#e8483a','#ffe8b0','#3a8ac8'],fam='gloss',k=4)
        with T(-.5,.0,.46):cyl(-.0,.03,0,.03,.1,'pine','#e8c890',rz=-90,n=10);[cyl(q,.03,0,.045,.015,'pine','#d8a868',rz=-90,n=12) for q in(-.01,.1)]

def L_cabin():
    # Uncle Bramble watches the kettle so nobody has to
    SC=['#8e8a86','#a09a92','#7c7874','#b0a89c'];rr=random.Random(3)
    def st(x,y,z,w,h,k):blob(x,y,z,.5,'stone',SC[k%4],sx=w,sy=h,sz=.34,amp=.10,f=2.4,n=12,seed=k)
    box(0,0,-.42,1.5,2.36,.34,'stone','#6a6662',.03);k=0
    for j in range(9):
        y=.13+j*.262;W=1.62 if j<5 else 1.36;n=5 if j%2 else 6
        for i in range(n):
            w=W/n;x=-W/2+w*(i+.5)
            if j<3 and abs(x)<.44:continue
            st(x+rr.uniform(-.02,.02),y,-.24,w*1.02,.27,k);k+=1
        for s in(-1,1):st(s*(W/2-.02),y,-.42,.22,.27,k);k+=1
    # wings of logs with shelf
    for s in(-1,1):
        for j in range(8):cyl(s*(.80 if s>0 else 1.36),.10+j*.17,-.42,.088,.56,'bark',['#8a6446','#7a583c'][j%2],rz=-90,n=12);cyl(s*1.365 if s>0 else -1.375,.10+j*.17,-.42,.07,.02,'oak',TN,rz=-90,n=12)
    # hearth
    ext(0,.1,-.12,arch(.94,.80),.08,'stone','#5a5450',.02);ext(0,.14,-.07,arch(.80,.70),.02,'emit','#6a1c06',.004);n=9
    for i in range(n):
        a=pi*(i+.5)/n
        with T(cos(a)*.46,.46+sin(a)*.46,-.07,rz=math.degrees(a)-90):box(0,-.09,0,.15,.18,.16,'stone',SC[(i*3)%4],.03)
    ext(0,.05,.18,[(-.86,-.3),(.86,-.3),(.8,.34),(-.8,.34)],.1,'stone','#8e8a86',.03,rx=-90)
    fire(0,.14,.04,.52,.40,7,.08);[tube([(-.28,.15+.05*q,.0+.08*q),(.28,.17-.03*q,.10-.05*q)],.05,'bark','#6a4a34',8) for q in range(2)]
    # crane and kettle
    tube([(-.44,.16,.10),(-.44,.86,.10),(-.38,.92,.10),(.06,.92,.10)],.018,'iron',IR,7,sm=3);tube([(.04,.92,.10),(.04,.80,.10)],.01,'iron',IR,5)
    with T(.04,.50,.10):sph(0,.09,0,.135,'iron','#3a4450',sy=.8,n=20);cyl(0,.185,0,.06,.02,'iron','#4a5460',n=14);sph(0,.215,0,.02,'brass',BR,n=8);tube([(.1,.08,0),(.2,.15,0),(.23,.22,0)],[.032,.018],'iron','#3a4450',8,sm=3);tube(arcp(0,.12,0,.13,15,165,10,.19),.012,'iron','#3a4450',6);puff(.27,.27,0,.04,'#ffffff',3)
    # mantel log
    cyl(-.98,1.14,-.06,.09,1.96,'bark','#7a583c',rz=-90,n=16);[cyl(s*.98-(.0 if s>0 else .02),1.14,-.06,.078,.02,'oak',TN,rz=-90,n=16) for s in(-1,1)];box(0,1.195,-.06,1.9,.03,.24,'oak',TN,.01)
    for x,c in((-.84,'#c8342c'),(.86,'#3a7a4a')):cyl(x,1.225,-.04,.06,.13,'gloss',c,n=16);tor(x+.07,1.29,-.04,.035,.01,'gloss',c,rx=90,n=12,m=5);puff(x,1.355,-.04,.03,'#fffaf0',3)
    with T(-.6,1.225,-.04):cyl(0,0,0,.07,.02,'brass',BR,n=14);cyl(0,.02,0,.05,.12,'emit','#ffc050',n=12);[tube([(.062*sin(a),.02,.062*cos(a)),(.062*sin(a),.15,.062*cos(a))],.006,'brass',BR,4) for a in(.5,2.1,3.7,5.3)];lathe(0,.14,0,[(.07,0),(.03,.05),(0,.06)],'brass',BR,12)
    # plush moose
    with T(0,1.66,-.06):
        ext(0,.06,-.06,[(-.24,.28),(.24,.28),(.27,-.06),(0,-.38),(-.27,-.06)],.06,'walnut','#74452a',.02,back=True)
        M='#9a6238';ML='#c89868'
        tube([(0,-.02,-.05),(0,.06,.10),(0,.14,.2)],[.19,.17,.16],'fabric',M,16,sm=3);sph(0,.18,.2,.19,'fabric',M,sy=1.02,n=22);sph(0,.02,.36,.17,'fabric',ML,sx=1.02,sy=.86,sz=.95,n=22)
        [sph(q*.07,.05,.50,.026,'gloss','#3a1e12',n=8) for q in(-1,1)];tube([(-.09,-.05,.485),(0,-.085,.51),(.09,-.05,.485)],.013,'fabric','#6a3a20',5,sm=3);eyes(0,.24,.35,.2,.45);[sph(q*.15,.10,.35,.04,'fabric','#f0906a',sz=.4,n=8) for q in(-1,1)]
        blob(0,-.17,.28,.07,'fabric',M,sy=1.6,amp=.15,n=10)
        for s in(-1,1):
            ext(s*.24,.24,.12,[(-.05,-.05),(s*.16,.0),(s*.17,.06),(0,.07)],.05,'fabric',M,.015,back=True);tube([(s*.1,.34,.12),(s*.26,.42,.1),(s*.42,.42,.1)],[.045,.045,.05],'fabric',ML,9,sm=3)
            ext(s*.60,.50,.10,[(s*a,b) for a,b in((-.22,-.12),(.02,-.16),(.22,-.08),(.36,.02),(.27,.03),(.33,.17),(.2,.10),(.19,.27),(.08,.13),(.02,.28),(-.05,.12),(-.14,.18),(-.17,.0))],.07,'fabric',ML,.025,ry=s*-14,back=True)
        cs=['#c8342c','#fff4dc'];[tor(0,-.045+.03*i,.06+.02*i,.185,.028,'quilt',cs[i%2],n=22,m=6,rx=52) for i in range(3)];[grid(lambda u,v:(.10+(u-.5)*.13,-.12-.34*v,.19+.02*sin(v*5)),4,6,'quilt','#c8342c',both=True)]
        lathe(0,.33,.14,[(.17,0),(.165,.05),(.1,.13),(0,.16)],'quilt','#c8342c',22);tor(0,.345,.14,.17,.032,'quilt','#fff4dc',n=24,m=7);sph(0,.52,.14,.05,'fabric','#fff4dc',n=10)
    # crossed snowshoes on the left wing, frying pans on the right
    for s in(-1,1):
        with T(-1.10,.98,-.27 +.03*s,0,0,s*24):
            pts=[(.13*sin(a)*(1 if cos(a)>-.3 else .55),.30*cos(a)+(0 if cos(a)>-.6 else -.10)) for a in [tau*i/24 for i in range(24)]];tube([(x,y,0) for x,y in pts],.018,'oak',TN,7,closed=True)
            for q in range(-3,4):w=.13*math.sqrt(max(0,1-(q*.075/.3)**2));tube([(-w,q*.075,0),(w,q*.075,0)],.005,'straw','#fff0d0',4)
            [tube([(q*.05,-.24,0),(q*.05,.26,0)],.005,'straw','#fff0d0',4) for q in(-1,0,1)];box(0,-.03,.012,.2,.045,.02,'leather','#8a3a2a',.006)
    for x,y,r,c in((1.0,1.16,.14,CU),(1.24,1.02,.10,IR)):cyl(x,y,-.33,r,.04,'copper' if c==CU else 'iron',c,rx=90,n=24);tor(x,y,-.285,r*.93,.012,'copper' if c==CU else 'iron',c,rx=90,n=24,m=5);box(x-.015,y+r-.01,-.32,.03,.2,.015,'iron',IR,.004)
    # wood pile, rug, slippers, marshmallow stick
    with T(1.08,0,.14,-10):[ (cyl(-.24+.125*q+.0625*r_,.065+.11*r_,-.16,.062,.36,'bark','#8a6446',rx=90,n=9),cyl(-.24+.125*q+.0625*r_,.065+.11*r_,.195,.052,.012,'oak',TN,rx=90,n=12)) for r_ in range(4) for q in range(5-r_)]
    with T(1.12,.46,.12):sph(0,.03,0,.07,'fabric','#c87a3a',sx=1.3,n=12);sph(.09,.09,.03,.05,'fabric','#c87a3a',n=10);tube([(-.07,.03,0),(-.17,.08,0),(-.15,.2,0),(-.2,.24,0)],[.03,.05,.06,.03],'fabric','#e09a5a',8,sm=3);eyes(.10,.10,.075,.045,.5)
    ext(-.98,.014,.24,[(.36*cos(a),.22*sin(a)) for a in [tau*i/28 for i in range(28)]],.022,'quilt','#c8342c',rx=-90);ext(-.98,.03,.24,[(.24*cos(a),.14*sin(a)) for a in [tau*i/24 for i in range(24)]],.012,'quilt','#fff4dc',rx=-90)
    for s in(-1,1):blob(-.98+s*.09,.07,.24,.08,'fabric','#5a7ab0',sx=.75,sy=.7,sz=1.4,amp=.05,n=12);sph(-.98+s*.09,.12,.17,.05,'fabric','#fff4dc',sy=.5,n=10)
    tube([(.74,.12,.44),(.36,.36,.2),(.24,.42,.14)],.01,'bark','#6a4a34',5);[cyl(.36-.07*q,.33+.035*q,.2-.03*q,.034,.05,'cream',['#fffaf0','#f0d0a0'][q%2],rz=50,n=10) for q in range(3)]

def _fit(f):
    """keep every piece within the wall space: 2.9 m wide, about 1.1 m deep, front at .55"""
    def g():
        f();V=np.concatenate([v for L in P.values() for v,_,_,_ in L]);lo=V.min(0);hi=V.max(0);s=min(1,2.9/(hi[0]-lo[0]),2.5/hi[1]);d=(hi[2]-lo[2])*s;k=s*min(1,max(.78,1.12/d));o=min(0,.55-hi[2]*k);cx=(lo[0]+hi[0])/2*s if s<1 else 0
        for fam,L in P.items():
            for i,(v,n,F,c) in enumerate(L):v=v*np.array([s,s,k])+np.array([-cx,0,o]);n=n/np.array([s,s,k]);n=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9);L[i]=(v,n,F,c)
    return g
for _n in [n for n in dir() if n.startswith('L_')]:globals()[_n]=_fit(globals()[_n])
