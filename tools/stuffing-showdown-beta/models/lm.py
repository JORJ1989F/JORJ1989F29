# A small modelling kit: solid shapes in, a packed model out. X is right, Y is up, Z comes towards the camera. Produced by Jack Orville Rose Jr.
import math,json,gzip,random,struct,os
import numpy as np
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import geometry as MG,Vector
from fontTools.ttLib import TTFont
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.environ.get('LMOUT','/home/claude/jorj1989f29/games/stuffing-showdown-beta/data/m')
pi=math.pi;tau=2*pi;sin=math.sin;cos=math.cos
P={};stack=[np.eye(4)];R=random.Random(1)
def hexc(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def start(seed=1):
    global R;P.clear();stack[:]=[np.eye(4)];R=random.Random(seed)
def mat(x=0,y=0,z=0,ry=0,rx=0,rz=0,s=1,sx=1,sy=1,sz=1):
    a,b,c=[math.radians(v) for v in(rx,ry,rz)];X=np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]]);Y=np.array([[cos(b),0,sin(b)],[0,1,0],[-sin(b),0,cos(b)]]);Z=np.array([[cos(c),-sin(c),0],[sin(c),cos(c),0],[0,0,1]])
    M=np.eye(4);M[:3,:3]=Y@X@Z@np.diag([s*sx,s*sy,s*sz]);M[:3,3]=(x,y,z);return M
class T:
    def __init__(s,*a,**k):s.m=mat(*a,**k)
    def __enter__(s):stack.append(stack[-1]@s.m)
    def __exit__(s,*a):stack.pop()
def add(V,N,F,fam,col,M=None,jit=.05,grad=None):
    V=np.asarray(V,float).reshape(-1,3);N=np.asarray(N,float).reshape(-1,3);F=np.asarray(F,int).reshape(-1,3);W=stack[-1] if M is None else stack[-1]@M
    V2=V@W[:3,:3].T+W[:3,3];N2=N@np.linalg.inv(W[:3,:3]);N2/=np.linalg.norm(N2,axis=1,keepdims=True)+1e-9
    if np.linalg.det(W[:3,:3])<0:F=F[:,::-1]
    c=np.tile(hexc(col)*(1+(R.random()-.5)*2*jit),(len(V),1))
    if grad is not None:
        t=np.clip((V[:,1]-V[:,1].min())/(np.ptp(V[:,1])+1e-9),0,1)[:,None];c=c*(1-t)+hexc(grad)*t
    P.setdefault(fam,[]).append((V2,N2,F,np.clip(c,0,255)))
def quads(nu,nv,wu=False,wv=False):
    f=[]
    for j in range(nv-(0 if wv else 1)):
        for i in range(nu-(0 if wu else 1)):
            a=j*nu+i;b=j*nu+(i+1)%nu;c=((j+1)%nv)*nu+(i+1)%nu;d=((j+1)%nv)*nu+i;f+=[(a,b,c),(a,c,d)]
    return f
def nrm(V,F):
    N=np.zeros_like(V);F=np.asarray(F);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    for k in range(3):np.add.at(N,F[:,k],n)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def box(x,y,z,w,h,d,fam='pine',col='#b8794a',r=.012,ry=0,rx=0,rz=0,cell=.45,**k):
    """x z centre, y bottom"""
    r=min(r,w*.45,h*.45,d*.45);H=[w/2,h/2,d/2];V=[];N=[];F=[]
    def line(e):
        n=max(1,int(math.ceil((2*e-2*r)/cell)));return [(-1,-(e-r))]+[(0,-(e-r)+(2*e-2*r)*i/n) for i in range(0,n+1)][0:]+[(1,e-r)]
    for ax in range(3):
        u,v=(ax+1)%3,(ax+2)%3;Lu,Lv=line(H[u]),line(H[v])
        for sg in(1,-1):
            b=len(V)
            for(tv,pv)in Lv:
                for(tu,pu)in Lu:
                    n=np.zeros(3);n[ax]=sg;n[u]=tu;n[v]=tv;n/=np.linalg.norm(n);p=np.zeros(3);p[ax]=sg*(H[ax]-r);p[u]=pu;p[v]=pv;V.append(p+n*r);N.append(n if(tu or tv)else n)
            for a,c,e in quads(len(Lu),len(Lv)):F.append((b+a,b+c,b+e) if sg>0 else(b+a,b+e,b+c))
    add(V,N,F,fam,col,mat(x,y+h/2,z,ry,rx,rz),**k)
def lathe(x,y,z,prof,fam='clay',col='#c98',n=28,ry=0,rx=0,rz=0,hard=40,arc=360,wob=0,**k):
    """prof: (radius,height) from the bottom up; corners sharper than `hard` stay crisp"""
    p=[np.array(q,float) for q in prof];segs=[];cur=[p[0]]
    for i in range(1,len(p)):
        cur.append(p[i])
        if i<len(p)-1:
            a=p[i]-p[i-1];b=p[i+1]-p[i];an=abs(math.degrees(math.atan2(a[0]*b[1]-a[1]*b[0],a@b)))
            if an>hard:segs.append(cur);cur=[p[i]]
    segs.append(cur);V=[];N=[];F=[];full=arc>=360;m=n if full else n+1
    for s in segs:
        b=len(V);t=[]
        for i in range(len(s)):
            d=(s[min(i+1,len(s)-1)]-s[max(i-1,0)]);t.append(d/(np.linalg.norm(d)+1e-9))
        for i,q in enumerate(s):
            for j in range(m):
                a=math.radians(arc)*j/n;w=1+wob*sin(a*3+i)*.5+wob*sin(a*5+i*2)*.5;V.append((q[0]*w*sin(a),q[1],q[0]*w*cos(a)));N.append((t[i][1]*sin(a),-t[i][0],t[i][1]*cos(a)))
        F+=[(b+a,b+c,b+e) for a,c,e in quads(m,len(s),wu=full)]
    add(V,N,F,fam,col,mat(x,y,z,ry,rx,rz),**k)
def cyl(x,y,z,r,h,fam='steel',col='#c8c8cc',r2=None,n=24,b=.008,cap=True,**k):
    r2=r if r2 is None else r2;b=min(b,h*.3,max(r,r2)*.4);pr=[(r-b,0),(r,b),(r2,h-b),(max(0,r2-b),h)]
    if cap:pr=[(0,0)]+pr+[(0,h)]
    lathe(x,y,z,pr,fam,col,n,**k)
def sph(x,y,z,r,fam='gloss',col='#d33',sx=1,sy=1,sz=1,n=22,top=1,ry=0,rx=0,rz=0,**k):
    m=max(6,n//2);pr=[(r*sin(pi*i/m*top) if top<1 else r*sin(pi*i/m),-r*cos(pi*i/m*(top if top<1 else 1))) for i in range(m+1)]
    lathe(0,0,0,pr,fam,col,n,hard=181,**k) if False else _sph(x,y,z,pr,fam,col,n,sx,sy,sz,ry,rx,rz,k)
def _sph(x,y,z,pr,fam,col,n,sx,sy,sz,ry,rx,rz,k):
    with T(x,y,z,ry,rx,rz,1,sx,sy,sz):lathe(0,0,0,pr,fam,col,n,hard=181,**k)
def hnoise(V,f,seed=0):
    q=V*f+seed*7.3;return (np.sin(q[:,0]*1.7+np.sin(q[:,1]*2.1)*1.3)+np.sin(q[:,1]*2.3+np.sin(q[:,2]*1.9)*1.4)+np.sin(q[:,2]*2.0+np.sin(q[:,0]*2.4)*1.2))/3
def blob(x,y,z,r,fam='rock',col='#888',sx=1,sy=1,sz=1,amp=.18,f=1.6,n=26,seed=0,ry=0,flat=None,ridge=0,**k):
    """a lumpy ball; flat cuts it off below that height"""
    m=n//2+1;V=[];
    for i in range(m+1):
        for j in range(n):
            t=pi*i/m;a=tau*j/n;V.append((sin(t)*sin(a),-cos(t),sin(t)*cos(a)))
    V=np.array(V);d=hnoise(V,f,seed)*.65+hnoise(V,f*2.3,seed+3)*.35
    if ridge:d=d*(1-ridge)+ridge*(1-2*np.abs(hnoise(V,f*1.5,seed+9)))
    V=V*(1+amp*d)[:,None]*np.array([sx,sy,sz])*r
    if flat is not None:V[:,1]=np.maximum(V[:,1],flat*r)
    F=quads(n,m+1,wu=True);add(V,nrm(V,F),F,fam,col,mat(x,y,z,ry),**k)
def tube(pts,r,fam='steel',col='#ccc',n=10,closed=False,sm=0,caps=True,r2=None,**k):
    """a pipe along points; sm rounds the corners; r may be a list"""
    p=np.array(pts,float)
    if sm:
        q=[];m=len(p);rng=range(m if closed else m-1)
        for i in rng:
            a,b,c,d=p[(i-1)%m] if closed or i else p[0],p[i],p[(i+1)%m],p[(i+2)%m] if closed or i+2<m else p[-1]
            for s in range(sm):
                t=s/sm;q.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        if not closed:q.append(p[-1])
        p=np.array(q)
    m=len(p);rad=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(r)),r) if isinstance(r,(list,tuple)) else np.linspace(r,r2 if r2 is not None else r,m)
    t=np.roll(p,-1,0)-np.roll(p,1,0) if closed else np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9
    u=np.cross(t[0],[0,1,0]);u=np.cross(t[0],[1,0,0]) if np.linalg.norm(u)<.1 else u;u/=np.linalg.norm(u);V=[];N=[]
    for i in range(m):
        u=u-t[i]*(u@t[i]);u/=np.linalg.norm(u)+1e-9;w=np.cross(t[i],u)
        for j in range(n):
            a=tau*j/n;d=u*cos(a)+w*sin(a);V.append(p[i]+d*rad[i]);N.append(d)
    F=[(a,c,b) for a,b,c in quads(n,m,wu=True,wv=closed)]
    if caps and not closed:
        for i,s in((0,-1),(m-1,1)):
            b=len(V);V.append(p[i]);N.append(t[i]*s)
            for j in range(n):V.append(V[i*n+j]);N.append(t[i]*s)
            for j in range(n):F.append((b,b+1+j,b+1+(j+1)%n) if s<0 else(b,b+1+(j+1)%n,b+1+j))
    F=np.array(F);V=np.array(V);N=np.array(N);c=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);bad=np.einsum('ij,ij->i',c,N[F[:,0]])<0;F[bad]=F[bad][:,::-1];add(V,N,F,fam,col,**k)
def tor(x,y,z,Rr,r,fam='steel',col='#ccc',rx=0,ry=0,rz=0,n=32,m=10,arc=360,**k):
    """a ring lying flat; rx=90 stands it up"""
    q=int(n*arc/360)+(0 if arc>=360 else 1)
    with T(x,y,z,ry,rx,rz):tube([(Rr*sin(math.radians(arc)*i/(q if arc>=360 else q-1)),0,Rr*cos(math.radians(arc)*i/(q if arc>=360 else q-1))) for i in range(q)],r,fam,col,m,closed=arc>=360,**k)
def ext(x,y,z,poly,d,fam='pine',col='#b87',b=.008,holes=(),ry=0,rx=0,rz=0,s=1,back=False,**k):
    """a flat shape (points in x,y) cut from a board d thick; its middle is at z"""
    def area(q):return sum(a[0]*c[1]-c[0]*a[1] for a,c in zip(q,q[1:]+q[:1]))
    Rg=[];
    for i,q in enumerate([list(poly)]+[list(h) for h in holes]):
        q=[(p[0]*s,p[1]*s) for p in q];
        if(area(q)<0)==(i==0):q=q[::-1]
        Rg.append(q)
    V=[];N=[];F=[];ins=[]
    for q in Rg:
        m=len(q);o=[]
        for i in range(m):
            a,c,e=np.array(q[i-1]),np.array(q[i]),np.array(q[(i+1)%m]);n1=np.array([(c-a)[1],-(c-a)[0]]);n2=np.array([(e-c)[1],-(e-c)[0]]);n1/=np.linalg.norm(n1)+1e-9;n2/=np.linalg.norm(n2)+1e-9;h=n1+n2;L=h@h/2;o.append(tuple(c-h/max(L,.35)*b))
        ins.append(o)
        for i in range(m):
            a,c=q[i],q[(i+1)%m];n=np.array([c[1]-a[1],-(c[0]-a[0]),0.]);n/=np.linalg.norm(n)+1e-9;ia,ic=o[i],o[(i+1)%m];nb=(n+[0,0,1])/2**.5
            bs=len(V);V+=[(*a,-d/2),(*c,-d/2),(*a,d/2-b),(*c,d/2-b),(*ia,d/2),(*ic,d/2)];N+=[n,n,(n*2+[0,0,1])/5**.5,(n*2+[0,0,1])/5**.5,nb,nb];F+=[(bs,bs+1,bs+3),(bs,bs+3,bs+2),(bs+2,bs+3,bs+5),(bs+2,bs+5,bs+4)]
    tr=MG.tessellate_polygon([[Vector((*p,0)) for p in q] for q in ins]);fl=[p for q in ins for p in q];bs=len(V);V+=[(*p,d/2) for p in fl];N+=[(0,0,1)]*len(fl)
    def cc(a,c,e):A,B,C=[np.array(fl[i]) for i in(a,c,e)];return (B-A)[0]*(C-A)[1]-(B-A)[1]*(C-A)[0]
    for a,c,e in tr:F.append((bs+a,bs+c,bs+e) if cc(a,c,e)>0 else(bs+a,bs+e,bs+c))
    if back:
        fo=[p for q in Rg for p in q];bs=len(V);V+=[(*p,-d/2) for p in fo];N+=[(0,0,-1)]*len(fo)
        for a,c,e in tr:F.append((bs+a,bs+e,bs+c) if cc(a,c,e)>0 else(bs+a,bs+c,bs+e))
    add(V,N,F,fam,col,mat(x,y,z,ry,rx,rz),**k)
_f={}
def txt(t,x,y,z,size,fam='gloss',col='#fff',d=.03,font='dough',align='c',ry=0,rx=0,rz=0,sp=0,**k):
    """raised letters, size = height of a capital in metres; y is the foot of the line"""
    f=_f.get(font) or _f.setdefault(font,TTFont(HERE+'/fonts/'+font+'.ttf'));cm=f.getBestCmap();gl=f['glyf'];hm=f['hmtx'];s=size/640;pen=0;items=[]
    for ch in t:
        n=cm.get(ord(ch),'space');g=gl[n]
        if g.numberOfContours>0:
            c,e,_=g.getCoordinates(gl);i=0;rs=[]
            for q in e:rs.append([(p[0]*s,p[1]*s) for p in list(c)[i:q+1]]);i=q+1
            items.append((pen,rs))
        pen+=hm[n][0]*s+sp
    o=-pen/2 if align=='c' else -pen if align=='r' else 0
    from shapely.geometry import Polygon
    with T(x,y,z,ry,rx,rz):
        for px,rs in items:
            ps=[Polygon(q).simplify(size*.008) for q in rs];ps.sort(key=lambda q:-q.area);outs=[]
            for q in ps:
                h=[u for u in outs if u[0].contains(q.representative_point())]
                if h:h[0][1].append(q)
                else:outs.append((q,[]))
            for q,hs in outs:ext(o+px,0,0,list(q.exterior.coords)[:-1],d,fam,col,b=min(size*.04,d*.4),holes=[list(h.exterior.coords)[:-1] for h in hs],jit=0,**k)
    return pen
def grid(fn,nu,nv,fam='fabric',col='#c33',flip=False,both=False,**k):
    """a bent sheet: fn(u,v) with u,v 0..1 gives a point"""
    V=np.array([fn(i/(nu-1),j/(nv-1)) for j in range(nv) for i in range(nu)],float);F=quads(nu,nv);F=[(a,c,b) for a,b,c in F] if flip else F;add(V,nrm(V,F),F,fam,col,**k)
    if both:
        G=[(a,c,b) for a,b,c in F];n=nrm(V,G);add(V+n*.004,n,G,fam,col,**k)
def reg(n,r,a0=90,r2=None):
    """points of a regular shape or, with r2, a star"""
    m=n*(2 if r2 else 1);return [((r if not r2 or i%2==0 else r2)*cos(math.radians(a0)+tau*i/m),(r if not r2 or i%2==0 else r2)*sin(math.radians(a0)+tau*i/m)) for i in range(m)]
def arch(w,h,n=14):
    """a doorway shape: w wide, h tall, round on top, foot at 0"""
    r=w/2;return [(-r,0),(r,0),(r,h-r)]+[(r*cos(pi*i/n),h-r+r*sin(pi*i/n)) for i in range(1,n)]+[(-r,h-r)]
def rrect(w,h,r,n=5):
    o=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):o+=[(cx+r*cos(math.radians(a+90*i/n)),cy+r*sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return o
def leaf(x,y,z,l,w,ry=0,rx=-50,col='#4a8a34',bend=.5,n=5,fam='leaf',**k):
    with T(x,y,z,ry,0,0):
        a=math.radians(-rx)
        def f(u,v):
            t=v;ww=w*sin(pi*min(1,t*.92+.06))**.8;ang=a-bend*t*1.6;return ((u-.5)*ww,l*t*sin(a-bend*t*.8),l*t*cos(a-bend*t*.8)+abs(u-.5)*ww*.25)
        grid(f,3,n+1,fam,col,**k)
def finish(name,rays=20,dist=1.1,floor=True,quiet=False,ao=True):
    """join, shade the corners, pack"""
    AV=[];AF=[];o=0
    for fam,L in P.items():
        if fam in('glass','emit'):continue
        for V,N,F,C in L:AV.append(V);AF.append(F+o);o+=len(V)
    allV=np.concatenate([v for L in P.values() for v,_,_,_ in L]);lo=allV.min(0);hi=allV.max(0);bv=None
    if ao and AV:
        AV=np.concatenate(AV);AF=np.concatenate(AF)
        if floor:
            y=lo[1];b=len(AV);AV=np.concatenate([AV,[[-20,y,-20],[20,y,-20],[20,y,20],[-20,y,20]]]);AF=np.concatenate([AF,[[b,b+2,b+1],[b,b+3,b+2]]])
        bv=BVHTree.FromPolygons(AV.tolist(),AF.tolist())
    ga=pi*(3-5**.5);D=[(math.sqrt((i+.5)/rays),ga*i) for i in range(rays)];D=np.array([(r*cos(a),r*sin(a),math.sqrt(1-r*r)) for r,a in D])
    ms=[];blob_=b'';B=lambda a:a.tobytes();lb=np.array([lo[0],-hi[2],lo[1]]);hb=np.array([hi[0],-lo[2],hi[1]]);span=np.maximum(hb-lb,1e-6);tri=0
    for fam,L in P.items():
        V=np.concatenate([l[0] for l in L]);N=np.concatenate([l[1] for l in L]);C=np.concatenate([l[3] for l in L]);F=[];o=0
        for l in L:F.append(l[2]+o);o+=len(l[0])
        F=np.concatenate(F);n=len(V);A=np.ones(n)
        if bv and fam not in('glass','emit','water'):
            cache={}
            for i in range(n):
                k=tuple(np.round(np.concatenate([V[i]*200,N[i]*4])).astype(int))
                if k in cache:A[i]=cache[k];continue
                nn=N[i];t=np.cross(nn,[0,1,0] if abs(nn[1])<.9 else [1,0,0]);t/=np.linalg.norm(t);b=np.cross(nn,t);w=D@np.array([t,b,nn]);p=Vector(V[i]+nn*.006);h=0.
                for q in w:
                    r=bv.ray_cast(p,Vector(q),dist)
                    if r[3] is not None:h+=1-(r[3]/dist)**.7
                A[i]=cache[k]=max(.12,1-h/rays*1.05)
        X=np.stack([V[:,0],-V[:,2],V[:,1]],1);NN=np.stack([N[:,0],-N[:,2],N[:,1]],1);an=np.abs(NN);ax=np.where((an[:,0]>=an[:,1])&(an[:,0]>=an[:,2]),0,np.where(an[:,1]>=an[:,2],1,2)).astype(np.uint8)
        # one side of a triangle, one picture direction
        T0=ax[F];
        q=np.clip(np.round((X-lb)/span*65535),0,65535).astype(np.uint16);r=np.clip(np.round(NN*127),-127,127).astype(np.int8);c=np.clip(np.round(C),0,255).astype(np.uint8);a=np.round(A*255).astype(np.uint8);I=F.reshape(-1);w=n>65535
        d={'f':fam,'n':n,'t':len(I)}
        def put(k,by):
            nonlocal blob_;blob_+=b'\0'*((4-len(blob_)%4)%4);d[k]=len(blob_);blob_+=by
        put('p',B(q.T));put('r',B(r.T));put('c',B(c.T));put('a',B(a));put('ax',B(ax));put('i',B(I.astype(np.uint32 if w else np.uint16)));
        if w:d['w']=1
        ms.append(d);tri+=len(F)
    h=json.dumps({'lo':[round(float(v),5) for v in lb],'hi':[round(float(v),5) for v in hb],'m':ms},separators=(',',':')).encode();h+=b' '*((4-(4+len(h))%4)%4)
    os.makedirs(OUT,exist_ok=True);by=gzip.compress(struct.pack('<I',len(h))+h+blob_,9,mtime=0);open(f'{OUT}/{name}.bin','wb').write(by)
    if not quiet:print(f'{name:18s} {tri:6d} tris {len(by)//1024:4d} KB  size {hi[0]-lo[0]:.2f} x {hi[1]-lo[1]:.2f} x {hi[2]-lo[2]:.2f}')
