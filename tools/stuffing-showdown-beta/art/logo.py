# Stuffing Showdown Beta logo: puffy felt letters sewn on a cloth patch. Produced by Jack Orville Rose Jr.
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ni
W,H=2480,1120
rng=np.random.default_rng(7)
def felt(w,h,s=1.):
    n=rng.normal(size=(h,w)); a=ni.gaussian_filter(n,(1.2,5));b=ni.gaussian_filter(rng.normal(size=(h,w)),(5,1.2));c=ni.gaussian_filter(rng.normal(size=(h,w)),14)
    t=a/a.std()+b/b.std()+.8*c/c.std();return t*s
F=lambda s:ImageFont.truetype('/tmp/dough.ttf',s)
def word(t,size,cx,cy,bend,rot,gap=0):
    f=F(size);m=Image.new('L',(W,H));ws=[f.getlength(c)+gap for c in t];tot=sum(ws);x=-tot/2
    for c,w in zip(t,ws):
        u=(x+w/2)/(tot/2);g=Image.new('L',(size*2,size*2));ImageDraw.Draw(g).text((size,size),c,font=f,fill=255,anchor='mm')
        a=-u*bend*28+rot+(rng.random()-.5)*5;g=g.rotate(a,resample=Image.BICUBIC)
        px=cx+(x+w/2);py=cy+bend*(u*u)*110-math.tan(math.radians(rot))*(x+w/2)
        m.paste(255,(int(px-size),int(py-size)),g);x+=w
    return np.asarray(m,float)/255
def dil(m,r): return np.clip(1-(ni.distance_transform_edt(m<.5)-r),0,1)
out=np.zeros((H,W,4))
def over(rgb,a):
    global out
    a=np.clip(a,0,1)[...,None];out[...,:3]=out[...,:3]*(1-a)+rgb*a;out[...,3:]=out[...,3:]*(1-a)+a
def hexc(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
def light(m,puff,r):
    d=ni.distance_transform_edt(m>.5);z=np.sqrt(np.clip(1-(1-np.clip(d/r,0,1))**2,0,1))*r*puff;z=ni.gaussian_filter(z,2.2);gy,gx=np.gradient(z);nz=1/np.sqrt(gx*gx+gy*gy+1);L=np.array([-.45,-.72,.62]);L/=np.linalg.norm(L)
    df=np.clip((-gx*L[0]*-1*-1-gy*L[1])*nz+L[2]*nz,0,1.4);hx=np.array([-.25,-.45,1.]);hx/=np.linalg.norm(hx);sp=np.clip((-gx*hx[0]-gy*hx[1]+hx[2])*nz,0,1)**26
    return df,sp,d
A=word("STUFFING",350,W/2-40,330,-.62,3);B=word("SHOWDOWN",318,W/2+20,650,.42,2)
allm=np.maximum(A,B)
back=dil(allm,64);back=(ni.gaussian_filter(back,10)>.5).astype(float);back=ni.binary_fill_holes(back>.5).astype(float);back=ni.gaussian_filter(back,1.2)
# shadow under the patch
sh=ni.shift(ni.gaussian_filter(back,16),(20,8));over(np.zeros(3),sh*.55)
ft=felt(W,H)
def lay(m,col,puff,r,tex=.05,spec=.12,shadow=None,edge=None):
    df,sp,d=light(m,puff,r)
    if shadow: over(np.zeros(3),ni.shift(ni.gaussian_filter(m,shadow),(shadow*.9,shadow*.35))*.62*back)
    c=hexc(col)*(.42+.72*df[...,None])*(1+tex*ft[...,None])+sp[...,None]*spec
    over(np.clip(c,0,1),m);return d
lay(back,'#3a1f3d',.6,26,.06,.05)
rim=back*(1-ni.gaussian_filter((ni.distance_transform_edt(back>.5)>9).astype(float),1));over(hexc('#f3dcae')*(1+.05*ft[...,None]),rim*.95)
# running stitch along the patch edge
def stitch(m,dist,col,ln=26,gp=16,w=7):
    d=ni.distance_transform_edt(m>.5);import skimage.measure as sm
    for c in sm.find_contours(d,dist):
        if len(c)<120: continue
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];n=max(4,round(L[-1]/(ln+gp)));st=L[-1]/n;im=Image.new('L',(W,H));q=ImageDraw.Draw(im)
        for i in range(n):
            t=np.linspace(i*st,i*st+st*ln/(ln+gp),6);p=[(float(np.interp(v,L,c[:,1])),float(np.interp(v,L,c[:,0]))) for v in t];q.line(p,fill=255,width=w,joint='curve')
            for e in (p[0],p[-1]): q.ellipse([e[0]-w/2,e[1]-w/2,e[0]+w/2,e[1]+w/2],fill=255)
        s=np.asarray(im.filter(ImageFilter.GaussianBlur(1)),float)/255;over(np.zeros(3),ni.shift(ni.gaussian_filter(s,2.5),(4,1.5))*.6);df,sp,_=light(s,1.1,w/2);over(np.clip(hexc(col)*(.55+.6*df[...,None])+sp[...,None]*.2,0,1),s)
try: stitch(back,24,'#f3dcae')
except ImportError: print('no skimage')
for m,c1,c2 in ((A,'#ffc93c','#f7a92a'),(B,'#f2553a','#d93a2c')):
    base=dil(m,17);base=ni.gaussian_filter(base,.8);lay(base,'#fff2d6',.5,12,.05,.06,shadow=11)
    g=ni.gaussian_filter(m,.9);df,sp,d=light(g,1.0,34);over(np.zeros(3),ni.shift(ni.gaussian_filter(g,5),(5,2))*.35*base)
    yy=np.linspace(0,1,H)[:,None];ys=np.where(m.any(1))[0];t=np.clip((np.arange(H)-ys[0])/(ys[-1]-ys[0]),0,1)[:,None,None];col=hexc(c1)*(1-t)+hexc(c2)*t
    over(np.clip(col*(.40+.78*df[...,None])*(1+.055*ft[...,None])+sp[...,None]*.20,0,1),g)
    try: stitch(m,11,'#fff2d6' if m is B else '#a8451c',13,11,4)
    except ImportError: pass
# the Beta label, a woven tag
tw,th=430,150;tag=Image.new('L',(W,H));cx,cy=W//2+640,900;q=Image.new('L',(tw+80,th+80));ImageDraw.Draw(q).rounded_rectangle([40,40,40+tw,40+th],16,fill=255);q=q.rotate(-7,resample=Image.BICUBIC,expand=False);tag.paste(255,(cx-q.width//2,cy-q.height//2),q);T=np.asarray(tag,float)/255
over(np.zeros(3),ni.shift(ni.gaussian_filter(T,9),(11,4))*.6);df,sp,d=light(T,.35,10);wv=.04*np.sin(np.arange(W)[None,:]*.9)*np.sin(np.arange(H)[:,None]*1.1);over(np.clip(hexc('#63c9a8')*(.55+.55*df[...,None])*(1+wv[...,None]+.03*ft[...,None]),0,1),T)
try: stitch(T,14,'#fff2d6',18,12,5)
except ImportError: pass
q=Image.new('L',(tw+80,th+80));ImageDraw.Draw(q).text((40+tw/2,42+th/2),'BETA',font=F(118),fill=255,anchor='mm');q=q.rotate(-7,resample=Image.BICUBIC);t=Image.new('L',(W,H));t.paste(255,(cx-q.width//2,cy-q.height//2),q);m=np.asarray(t,float)/255;df,sp,_=light(m,.6,9);over(np.clip(hexc('#2f1b33')*(.7+.5*df[...,None]),0,1),m)
im=np.concatenate([np.where(out[...,3:]>0,out[...,:3]/np.maximum(out[...,3:],1e-3)*1,0),out[...,3:]],-1);im[...,:3]=np.clip(out[...,:3]/np.maximum(out[...,3:],1e-3),0,1)
I=Image.fromarray((np.clip(im,0,1)*255).astype('uint8'),'RGBA');I=I.crop(I.getbbox());I.save('logo.png');print(I.size)
