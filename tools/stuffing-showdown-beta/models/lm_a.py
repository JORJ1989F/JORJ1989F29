from lm import *
BR='#d8a838';GO='#f0b830';ST='#c4c8ce';CU='#d07a48';WD='#9a6236';DW='#5e3820';CR='#f2e6cf';RD='#c8302c';IR='#3a3c44'
def bulbs(pts,r=.03,c=('#ffd98a',)):
    for i,p in enumerate(pts):sph(*p,r,'emit',c[i%len(c)],n=8)
def L_night():
    # a tall-case clock with a moon dial, between two plate racks
    box(0,0,0,.86,.34,.5,'walnut',DW,.02);box(0,.34,0,.74,.05,.44,'walnut','#74452a',.015);box(0,.39,-.02,.62,1.12,.36,'walnut',DW,.015);box(0,1.51,0,.78,.05,.46,'walnut','#74452a',.015);box(0,1.56,0,.76,.62,.42,'walnut',DW,.02)
    for s in(-1,1):cyl(s*.34,1.56,.2,.028,.62,'walnut','#8a5532',n=12);cyl(s*.27,.42,.17,.022,1.06,'walnut','#8a5532',n=12)
    ext(0,2.18,.0,[(-.44,0),(.44,0),(.44,.06),(.3,.12),(.2,.3),(.08,.2),(0,.24),(-.08,.2),(-.2,.3),(-.3,.12),(-.44,.06)],.4,'walnut','#74452a',.02);sph(0,2.5,.05,.05,'brass',BR,n=14);sph(-.42,2.3,.05,.04,'brass',BR,n=12);sph(.42,2.3,.05,.04,'brass',BR,n=12)
    cyl(0,1.86,.205,.265,.02,'brass',BR,rx=90,n=40);cyl(0,1.86,.222,.235,.012,'paper','#f6ecd4',rx=90,n=40)
    for i in range(12):a=tau*i/12;box(sin(a)*.195,1.86+cos(a)*.195-.018,.237,.012 if i%3 else .02,.036,.006,'paint','#2a1c18',.002,rz=-math.degrees(a))
    box(0,1.86,.243,.014,.17,.006,'paint','#1c1412',.003,rz=0);box(.05,1.83,.243,.018,.12,.006,'paint','#1c1412',.003,rz=-62);sph(0,1.86,.245,.018,'brass',BR,n=10)
    ext(0,1.62,.21,[(-.2,0),(.2,0),(.16,.06),(-.16,.06)],.02,'brass',BR)
    ext(0,.95,.165,rrect(.4,.94,.03),.012,'glass','#cfe4ff');box(0,.46,.12,.44,.98,.02,'paint','#1a1010',.004)
    for s in(-1,1):cyl(s*.12,.62+.1*s,.15,.035,.2,'brass',BR,n=16);cyl(s*.12,.8+.1*s,.15,.004,.6-.1*s,'brass',BR,n=6)
    for s in(-1,1):
        with T(s*1.12,0,0):
            box(0,.0,0,1.2,.9,.46,'paint','#e9ddc6',.02);box(0,.9,.0,1.26,.045,.5,'oak','#b87840',.015)
            for k in(-1,1):box(k*.29,.08,.225,.52,.74,.03,'paint','#f2e8d4',.02);sph(k*.07,.5,.255,.022,'brass',BR,n=10)
            for k in(-.57,.57):box(k,.945,-.1,.05,1.1,.26,'paint','#e9ddc6',.012)
            for j in range(3):
                y=1.0+j*.35;box(0,y+.0,-.1,1.12,.03,.26,'oak','#b87840',.008)
                if j<3:
                    for i in range(4):cyl(-.4+i*.27,y+.15,-.11,.115,.018,'gloss','#dfe8f4',r2=.115,rx=78,n=26);tor(-.4+i*.27,y+.152,-.098,.082,.008,'gloss','#3a62b4',rx=78,n=26,m=6)
            box(0,2.04,-.08,1.24,.05,.34,'oak','#b87840',.015)
    for i in range(5):lathe(-1.5+i*.2,.945,.05,[(0,0),(.035,0),(.045,.03),(.045,.07),(.04,.075),(.036,.03),(0,.02)],'gloss',['#f4d8c0','#c84a3a','#4a7ab0','#e8c050','#6aa06a'][i],14)
def L_c0():
    # the Roomba's lair: a charging throne built from lost socks, buttons and dust
    box(0,0,0,1.5,.12,.7,'plastic','#3a3e4c',.04);box(0,.12,-.22,1.3,1.5,.22,'plastic','#454a5a',.06);box(0,1.5,-.2,1.5,.2,.3,'plastic','#3a3e4c',.05)
    cyl(0,.95,-.1,.42,.05,'plastic','#262934',rx=90,n=40);tor(0,.95,-.07,.4,.03,'emit','#38b8ff',rx=90,n=40);cyl(0,.95,-.07,.12,.04,'emit','#4affa0',rx=90,n=24)
    txt('CHARGE',0,1.54,-.03,.1,'emit','#8ae0ff',.02)
    for s in(-1,1):
        box(s*.42,.12,.12,.12,.05,.3,'brass',BR,.01)
        with T(s*.98,0,0):
            for i in range(26):
                a=R.random()*tau;r=R.random()**.5*.42;h=.28*(1-r/.45);c=R.choice(['#d84a4a','#4a7ac8','#e8c040','#5aa86a','#f0e8dc','#c86aa8','#8a6ac8'])
                with T(sin(a)*r,h*.7+.03,cos(a)*r*.7,R.random()*360,R.uniform(-30,30),R.uniform(-20,20)):
                    tube([(-.12,0,0),(0,.02,0),(.05,0,.02),(.07,0,.1)],[.045,.048,.045,.03],'fabric',c,8,sm=4);tor(-.12,0,0,.046,.014,'fabric','#f4f0e8',rz=90,n=12,m=6)
    for i in range(16):
        x=-1.35+R.random()*2.7;blob(x,.07,.2+R.random()*.18,.05+R.random()*.06,'fabric',R.choice(['#8a8890','#9c98a0','#74727c']),amp=.45,f=4,n=10,seed=i)
    for i in range(22):cyl(-1.3+R.random()*2.6,.0+R.random()*.02,.28+R.random()*.12,.035,.014,'gloss',R.choice(['#e84a4a','#4a9ae8','#f0c840','#58b868','#f4f0e6']),n=14)
    tube([(.6,.3,-.15),(1.1,.1,.1),(1.5,.03,-.1),(1.7,.6,-.3)],.02,'rubber','#22242c',8,sm=8)
    for i in range(5):
        with T(-.52+i*.26,1.7,-.18):cyl(0,0,0,.05,.03,'brass',BR,n=14);sph(0,.09,0,.06,'gloss',['#e84a4a','#f0c840','#4a9ae8','#58b868','#f4f0e6'][i],n=12)
def L_c1():
    # fresh pasta: a brass press as big as a wardrobe and racks of drying noodles
    box(0,0,0,1.3,.75,.6,'steel','#b8bcc4',.02);box(0,.75,0,1.4,.05,.66,'steel','#d0d4da',.015)
    box(0,.8,-.05,.8,.8,.42,'brass',BR,.05)
    for y in(1.0,1.3):cyl(-.36,y,.17,.075,.72,'steel','#e2e6ea',rz=-90,n=24)
    with T(.52,1.25,.0):tor(0,0,0,.3,.028,'iron',IR,rz=90,n=36);[tube([(0,0,0),(0,sin(a)*.3,cos(a)*.3)],.018,'iron',IR,8) for a in [k*tau/6 for k in range(6)]];sph(0,.3,0,.05,'gloss',RD,n=14);cyl(-.1,0,0,.06,.2,'brass',BR,rz=-90)
    lathe(0,1.6,-.05,[(.12,0),(.14,.05),(.34,.3),(.36,.3),(.36,.34),(.33,.34)],'steel','#d0d4da',28);blob(0,1.88,-.05,.27,'dough','#f0dca0',sy=.6,amp=.12,n=18)
    for i in range(30):x=-.33+i*.0228;tube([(x,1.02,.24),(x,.94,.3),(x,.84,.33+.02*sin(i)),(x+.004*sin(i*3),.82,.36)],.007,'dough','#f0d890',5,sm=3)
    for s in(-1,1):
        with T(s*1.22,0,-.02):
            for k in(-.4,.4):cyl(k,0,-.05,.022,2.1,'oak',WD,n=10)
            for j in range(3):
                y=2.05-j*.62;cyl(-.48,y,-.05+.03*j,.016,.96,'oak','#b87840',rz=-90,n=10)
                for i in range(22):x=-.36+i*.034;z=-.05+.03*j;L=.42+.05*R.random();tube([(x,y-L,z+.045),(x,y+.0,z+.03),(x,y+.024,z),(x,y-.0,z-.03),(x,y-L*.9,z-.045)],.008,'dough',['#f0d890','#e8c878','#e8a060','#8ab060'][j%4],5,sm=2)
            cyl(0,0,.1,.2,.38,'pine','#c08a52',n=22);blob(0,.38,.1,.18,'dough','#f6ecd8',sy=.35,n=14)
def L_c2():
    # the freezer's fan coil, iced over, with Frosty's waffle iron frozen beneath it
    box(0,1.5,-.05,2.7,.7,.55,'steel','#aebcc8',.03)
    for s in(-1,0,1):
        cyl(s*.86,1.85,.22,.3,.05,'iron','#4a5a66',rx=90,n=32);[box(s*.86+cos(a)*.13,1.85+sin(a)*.13-.05,.28,.24,.1,.012,'steel','#d8e4ee',.004,rz=math.degrees(a)) for a in [k*tau/5 for k in range(5)]]
        for q in(.1,.17,.24):tor(s*.86,1.85,.3,q,.006,'chrome','#eef4f8',rx=90,n=28,m=5)
    for i in range(46):
        x=-1.33+i*.059;l=.08+.34*abs(sin(i*1.9))*R.random();cyl(x,1.5-l,.18+R.random()*.06,.004,l,'ice','#dff2ff',r2=.028,n=8)
    box(0,2.2,-.05,2.76,.06,.6,'snow','#f4faff',.025)
    with T(0,0,.05):
        blob(0,.42,0,.78,'ice','#bfe4fa',sx=1.15,sy=.75,sz=.42,amp=.12,f=2,n=30,flat=-.7)
        cyl(0,.3,0,.36,.09,'iron','#5a4038',n=32);cyl(0,.42,-.08,.36,.07,'iron','#5a4038',rx=-24,n=32);box(0,.34,.42,.09,.05,.3,'walnut',DW,.02)
    for i in range(12):x=-1.4+i*.255;blob(x,.02,.15+R.random()*.15,.12+.1*R.random(),'snow','#f0f8ff',sy=.6,amp=.2,n=12,seed=i)
    for s in(-1,1):tube([(s*1.2,1.6,-.2),(s*1.42,1.2,-.2),(s*1.42,0,-.2)],.045,'copper',CU,12,sm=5);[tor(s*1.42,.2+j*.25,-.2,.055,.018,'snow','#f4faff',n=12,m=6) for j in range(4)]
def swag(x0,x1,y,z,dip,r,fam,col,n=9):
    for i in range(n):t=i/(n-1);sph(x0+(x1-x0)*t,y-dip*4*t*(1-t),z,r,fam,col,n=10)
def L_c3():
    # the Cupcake Queen's throne, five tiers of it
    prof=[(1.12,.34),(.92,.36),(.74,.38),(.56,.36),(.40,.34)];y=0;cs=['#f8b8d4','#fff2f6','#f49ac0','#fff2f6','#f8b8d4']
    for i,(r,h) in enumerate(prof):
        cyl(0,y,-.1,r,h,'cream',cs[i],b=.04,n=44);n=int(r*26)
        for k in range(n):a=tau*k/n;sph(sin(a)*r,y+.03,-.1+cos(a)*r,.045,'cream','#fffaf4',n=9)
        for k in range(int(r*8)):a=tau*k/int(r*8);tube([(sin(a)*r*1.01,y+h-.03,-.1+cos(a)*r*1.01),(sin(a+.2)*r*1.03,y+h-.15,-.1+cos(a+.2)*r*1.03),(sin(a+.4)*r*1.01,y+h-.03,-.1+cos(a+.4)*r*1.01)],.018,'cream',['#fffaf4','#f27ab0'][i%2],6,sm=3)
        y+=h
        if i<4:
            for k in range(int(r*9)):a=tau*(k+.5)/int(r*9);rr=(r+prof[i+1][0])/2;sph(sin(a)*rr,y+.035,-.1+cos(a)*rr,.045,'glaze','#d82848',n=10)
    lathe(0,y,-.1,[(.34,0),(.3,.1),(.36,.16),(.24,.24),(.28,.3),(.14,.38),(.15,.42),(0,.52)],'cream','#ffd8e8',28,wob=.08);sph(0,y+.55,-.1,.09,'glaze','#d82848',n=16)
    box(0,.72,.62,.5,.1,.34,'velvet','#a81848',.04);box(0,.8,.42,.56,.5,.08,'velvet','#a81848',.04);tor(0,1.3,.42,.27,.03,'gold',GO,rx=90,arc=180,rz=0,n=24)
    for s in(-1,1):
        with T(s*1.3,0,.1):lathe(0,0,0,[(0,0),(.14,0),(.16,.03),(.04,.07),(.03,.5),(.16,.54),(.18,.56),(0,.57)],'gold',GO,24);lathe(0,.57,0,[(.09,0),(.13,.12),(.15,.12),(.1,.2),(.11,.23),(.04,.32),(0,.35)],'cream',['#a8e0f0','#c8f0b8'][s>0],20,wob=.06)
def L_c4():
    # the Golden Whisk under glass
    for i,(w,h) in enumerate([(2.3,.16),(1.9,.16),(1.5,.16)]):box(0,i*.16,-.05,w,h,.95-i*.12,'marble',['#ece2d0','#f6eede','#ece2d0'][i],.02);box(0,i*.16+.13,-.05+(.95-i*.12)/2,w,.02,.012,'gold',GO,.004)
    lathe(0,.48,-.05,[(.34,0),(.34,.06),(.2,.12),(.17,.5),(.22,.56),(.32,.6),(.32,.66),(0,.66)],'marble','#f6eede',32);ext(0,.72,.14,reg(5,.09,90,.04),.02,'gold',GO)
    with T(0,1.2,-.05):
        cyl(0,0,0,.035,.42,'gold',GO,r2=.028,n=16);sph(0,.0,0,.045,'gold',GO,n=14);[tor(0,.08+j*.05,0,.036,.006,'gold','#ffd868',n=16,m=6) for j in range(6)]
        for k in range(6):
            a=pi*k/6;tube([(0,.40,0)]+[(sin(t)*.19*cos(a),.40+.36*(1-cos(t))*1.02,sin(t)*.19*sin(a)) for t in [pi*j/14 for j in range(1,14)]]+[(0,1.13,0)],.011,'gold',GO,7)
            tube([(0,.40,0)]+[(-sin(t)*.19*cos(a),.40+.36*(1-cos(t))*1.02,-sin(t)*.19*sin(a)) for t in [pi*j/14 for j in range(1,14)]]+[(0,1.13,0)],.011,'gold',GO,7)
    lathe(0,1.14,-.05,[(.3,0),(.31,.1),(.31,.95),(.26,1.13),(.14,1.24),(0,1.27)],'glass','#e8f4ff',36);sph(0,2.44,-.05,.035,'gold',GO,n=12)
    for i in range(13):
        a=math.radians(-78+i*13);l=1.05 if i%2 else 1.3;ext(0,1.55,-.42,[(sin(a-.03)*.45,cos(a-.03)*.45),(sin(a+.03)*.45,cos(a+.03)*.45),(sin(a)*l,cos(a)*l)],.03,'gold',GO,.008)
    for s in(-1,1):
        cyl(s*1.3,0,.1,.16,.04,'gold',GO);cyl(s*1.3,0,.1,.03,.95,'gold',GO,n=12);sph(s*1.3,.98,.1,.06,'gold',GO,n=14);tube([(s*1.3,.9,.1),(s*1.0,.66,.35),(s*.62,.62,.45)],.035,'velvet','#a01838',10,sm=6)
def L_diner():
    # the soda fountain: chrome counter, stools, taps and a three-storey pie case
    box(0,.0,-.05,3.0,.92,.5,'gloss','#d83a34',.03);[box(0,.14+i*.22,.205,3.02,.05,.02,'chrome','#f0f2f4',.008) for i in range(4)];box(0,.92,0,3.14,.06,.66,'marble','#f6f2ec',.025);box(0,.9,.32,3.14,.06,.03,'chrome','#f0f2f4',.01)
    for i in range(5):
        with T(-1.2+i*.6,0,.55):cyl(0,0,0,.13,.03,'chrome','#f0f2f4');cyl(0,.03,0,.03,.5,'chrome','#f0f2f4',n=14);cyl(0,.5,0,.17,.05,'chrome','#f0f2f4');lathe(0,.55,0,[(.165,0),(.18,.04),(.16,.08),(0,.1)],'leather',['#d83a34','#38a8a0'][i%2],24)
    with T(-.9,.98,-.05):
        box(0,0,0,.6,.42,.26,'chrome','#f0f2f4',.05)
        for i in range(3):tube([(-.2+i*.2,.42,.05),(-.2+i*.2,.62,.05),(-.2+i*.2,.62,.2),(-.2+i*.2,.52,.2)],.018,'chrome','#f0f2f4',10,sm=5);cyl(-.2+i*.2,.62,.05,.02,.13,'gloss',['#e84a5a','#7a4a2a','#f0d060'][i],r2=.028,n=12)
        txt('SODA',0,.12,.14,.12,'gloss','#d83a34',.02)
    with T(.95,.98,-.02):
        cyl(0,0,0,.3,.04,'chrome','#f0f2f4',n=36);cyl(0,0,0,.025,1.2,'chrome','#f0f2f4',n=12)
        for j in range(3):
            y=.04+j*.36;cyl(0,y,0,.29,.015,'chrome','#f0f2f4',n=36)
            for k in range(4):
                a=k*tau/4+j*.4
                with T(sin(a)*.16,y+.015,cos(a)*.16,math.degrees(a)):ext(0,.03,0,[(-.07,0),(.07,0),(0,.0001)],.001,'bread','#c88a48') if False else lathe(0,0,0,[(.0,0),(.1,0),(.12,.05),(.11,.06),(0,.07)],'bread',['#d89a50','#c87a40'][j%2],16);sph(0,.08,0,.03,'cream','#fff6ea',n=10);sph(0,.11,0,.018,'glaze','#d82848',n=8)
        lathe(0,.03,0,[(.31,0),(.31,1.0),(.26,1.14),(.05,1.22),(0,1.22)],'glass','#e8f4ff',36)
    for i in range(3):lathe(-.2+i*.2,.98,.05,[(.05,0),(.055,.02),(.02,.05),(.04,.09),(.065,.26),(.06,.26),(.035,.09)],'glass','#ffffff',16);lathe(-.2+i*.2,1.03,.05,[(0,.03),(.034,.04),(.058,.2),(0,.24)],'cream',['#f8b8c8','#8a5434','#fff2d8'][i],14);sph(-.2+i*.2,1.28,.05,.02,'glaze','#d82848',n=8)
def L_haunted():
    # a spiral stair that goes nowhere, with a sheet ghost halfway up
    cyl(0,0,0,.09,2.7,'iron','#2c2a34',n=16);sph(0,2.76,0,.11,'iron','#2c2a34',n=16)
    for i in range(17):
        a=-150+i*24;y=.14+i*.155
        with T(0,y,0,a):ext(0,0,0,[(.05,-.05),(.78,-.17),(.78,.17),(.05,.05)],.045,'walnut',['#4a3428','#523a2c'][i%2],.008,rx=-90);cyl(.72,.02,0,.014,.62,'iron','#3a3844',n=8);tor(.72,.34,0,.045,.009,'iron','#3a3844',rx=90,n=12,m=5)
    tube([(cos(math.radians(-(-150+i*8)))*.72,.78+i*.155/3,sin(math.radians(-(-150+i*8)))*.72) for i in range(50)],.026,'iron','#2c2a34',8)
    with T(.55,.95,.45):
        def f(u,v):
            a=tau*u;r=.2*(sin(min(1,v*1.7)*pi/2))**.8+v*.1;w=1+.22*max(0,v-.35)*sin(a*7+v*4);return(sin(a)*r*w,.62-.72*v+.05*max(0,v-.6)*sin(a*5),cos(a)*r*w)
        grid(f,40,16,'fabric','#eceaf4',both=True);[sph(s*.07,.44,.185,.034,'gloss','#17131c',sy=1.4,n=12) for s in(-1,1)];sph(0,.34,.215,.03,'gloss','#17131c',sy=1.3,n=12)
    for s in(-1,1):box(s*1.05,0,-.12,.5,1.9+.2*s,.34,'weather','#4e4038',.02,rz=2*s);[box(s*1.05,.25+j*.52,-.08,.42,.03,.34,'weather','#6a5748',.006,rz=2*s) for j in range(4)];[lathe(s*1.05-.13+.13*i,.28+j*.52,.0,[(0,0),(.05,0),(.055,.12),(.03,.16),(.03,.19),(0,.19)],'glassd',R.choice(['#6a9a5a','#8a5aa8','#b06040','#5a7a9a']),12) for j in range(3) for i in range(3)]
def L_space():
    # a ring garden: salad under pink lights
    box(0,0,0,2.8,.3,.7,'plastic','#dfe4ec',.05);box(0,.0,.36,2.6,.06,.02,'emit','#58c8ff',.004)
    for s in(-1,1):box(s*1.3,.3,-.05,.18,1.9,.5,'plastic','#dfe4ec',.05);box(s*1.3,1.0,.21,.06,.5,.012,'emit','#58c8ff',.004)
    box(0,2.15,-.05,2.8,.22,.6,'plastic','#dfe4ec',.06);box(0,2.12,.05,2.3,.03,.2,'emit','#ff7ad8',.01);txt('HYDRO-SALAD 9',0,2.2,.26,.09,'paint','#2a3a52',.01,'crumb-bold')
    for j in range(3):
        y=.45+j*.55;box(0,y,-.05,2.4,.1,.36,'steel','#aab4c4',.03);box(0,y+.46,-.05,2.3,.02,.1,'emit','#ff8ae0',.006)
        for i in range(9):
            x=-1.05+i*.262
            with T(x,y+.09,-.03):
                q=(i+j*2)%3
                if q==0:[leaf(0,0,0,.2+.05*R.random(),.13,k*51+R.random()*20,-60+R.random()*20,R.choice(['#6ab83a','#86cc50'])) for k in range(8)]
                elif q==1:[leaf(0,0,0,.16,.07,k*60,-68,'#3f8a3a') for k in range(6)];[sph(.06*sin(k*2.1),.12+.03*k,.07*cos(k*2.1),.034,'glaze','#e84a34',n=10) for k in range(4)]
                else:[leaf(0,0,0,.24,.05,k*45,-74,'#9a4aa0') for k in range(8)]
    tube([(1.05,.35,.2),(1.05,.7,.25),(-1.05,.8,.25),(-1.05,1.25,.25),(1.05,1.4,.25),(1.05,2.1,.2)],.018,'glassd','#7ad0ff',8,sm=6)
def L_cottage():
    # an inglenook hearth of field stone with bread, kettle and a mantel full of family treasures
    for s in(-1,1):
        for j in range(6):
            for i in range(2):blob(s*(1.02+i*.3-.15*(j%2)*0),.14+j*.27,.0+.03*R.random(),.19,'stone',R.choice(['#b8a894','#a89684','#c4b49e','#9a8a7a']),sx=.95,sy=.78,sz=1.1,amp=.12,n=12,seed=i+j*3+s)
    box(0,1.62,.03,3.0,.18,.62,'oak',DW,.04)
    for i in range(22):blob(-1.25+(i%8)*.355+(i//8)*.12,1.95+(i//8)*.26,-.1,.19,'stone',R.choice(['#b8a894','#a89684','#c4b49e']),sy=.75,sz=.9,amp=.12,n=12,seed=i) if (i//8<2 or 1<i%8<6) else 0
    box(0,0,-.28,1.7,1.65,.06,'brick','#5a3a30',.01);box(0,0,.12,1.9,.07,.9,'stone','#a89684',.03)
    for i in range(3):tube([(-.35+i*.1,.17+.08*(i%2),-.02+i*.06),(.35-i*.05,.16+.1*((i+1)%2),.0-i*.05)],.06,'bark','#7a5a40',8)
    for i in range(13):x=-.3+i*.05;h=.2+.24*R.random();cyl(x,.2,-.02+.06*sin(i*2),.05,h,'emit',R.choice(['#ff8a2a','#ffb040','#ff6a1a']),r2=.004,n=7)
    tube([(-.75,1.45,-.1),(-.2,1.42,.02),(0,1.4,.05)],.018,'iron',IR,8);tube([(0,1.4,.05),(0,1.02,.05)],.008,'iron',IR,6);lathe(0,.66,.05,[(0,0),(.16,.0),(.21,.08),(.2,.2),(.11,.27),(.05,.29),(0,.31)],'copper',CU,26);tube([(.17,.82,.05),(.3,.9,.05),(.33,.98,.05)],.028,'copper',CU,10,sm=4,r2=.018);tor(0,.96,.05,.13,.012,'copper',CU,rx=90,arc=180,rz=0,n=22)
    for i,x in enumerate((-1.2,-.85,-.4,.1,.5,.95,1.25)):
        if i%3==0:cyl(x,1.8,.08,.035,.16,'brass',BR);cyl(x,1.96,.08,.02,.12,'cream','#f6ecd4',n=10);sph(x,2.1,.08,.016,'emit','#ffc860',sy=1.8,n=8)
        elif i%3==1:lathe(x,1.8,.08,[(0,0),(.05,0),(.08,.07),(.05,.14),(.06,.17),(0,.17)],'gloss',['#4a7ab0','#c8584a','#e8c050'][i%3],16)
        else:box(x,1.8,.06,.2,.24,.03,'walnut','#74452a',.01,rx=-8);box(x,1.83,.08,.15,.18,.012,'paper','#e8d8b8',.003,rx=-8)
    for s in(-1,1):box(s*1.02,.0,.5,.4,.28,.3,'oak','#b87840',.03);blob(s*1.02,.32,.5,.17,'quilt',['#c85a50','#5a80b0'][s>0],sy=.4,sz=.8,amp=.05,n=14)
def L_pantry():
    # a wall of preserves with a rolling ladder and one enormous pickle crock
    box(0,0,-.12,3.0,2.5,.05,'pine','#8a6038',.01)
    for x in(-1.48,-.5,.5,1.48):box(x,0,.0,.05,2.5,.3,'pine','#a87444',.01)
    for j in range(6):box(0,.02+j*.42,.0,3.0,.035,.32,'pine','#b8824c',.008)
    cs=['#d8482c','#e89a2c','#7aa03c','#8a3058','#f0c850','#c86a3a']
    for j in range(5):
        for i in range(15):
            x=-1.36+i*.195
            if abs(x+.5)<.06 or abs(x-.5)<.06 or R.random()<.08:continue
            h=.17+.1*R.random();c=cs[(i//5+j*2+R.randrange(2))%6];cyl(x,.055+j*.42,.02,.068,h,'syrup',c,n=14,b=.012);cyl(x,.055+j*.42+h,.02,.06,.03,'fabric' if (i+j)%3==0 else 'brass',R.choice(['#d84a4a','#f4e8d0','#6a8ab8']) if (i+j)%3==0 else BR,r2=.056,n=14);box(x,.055+j*.42+h*.3,.088,.06,.05,.004,'paper','#f8f0dc',.001)
    with T(-.75,0,.34,0,-9):
        for s in(-1,1):box(s*.2,0,0,.05,2.35,.05,'oak','#c89050',.01)
        for j in range(8):cyl(-.2,.2+j*.27,0,.018,.4,'oak','#c89050',rz=-90,n=10)
    tube([(-1.5,2.3,.2),(1.5,2.3,.2)],.02,'brass',BR,10)
    lathe(.95,0,.42,[(0,0),(.27,0),(.32,.06),(.34,.3),(.31,.52),(.26,.58),(.28,.62),(.25,.62),(.23,.56),(0,.54)],'clay','#d8c4a0',32);txt('PICKLES',.95,.26,.755,.085,'paint','#4a6a2a',.012,'dough');[tube([(.95+.1*sin(k*2),.5,.42+.1*cos(k*2)),(.95+.13*sin(k*2),.62+.03*k,.42+.13*cos(k*2))],.05,'wet','#6a9a34',9,r2=.035) for k in range(4)]
def L_nook():
    # a bay window seat
    for x,z,ry in((-1.05,-.05,28),(0,-.3,0),(1.05,-.05,-28)):
        with T(x,0,z,ry):
            box(0,.78,-.02,1.1,.06,.12,'paint','#fbf6ea',.015);box(0,2.15,-.02,1.1,.1,.12,'paint','#fbf6ea',.015);[box(s*.53,.78,-.02,.07,1.45,.1,'paint','#fbf6ea',.015) for s in(-1,1)];box(0,.8,-.02,.035,1.36,.06,'paint','#fbf6ea',.008);[box(0,.8+k*.45,-.02,1.04,.03,.06,'paint','#fbf6ea',.008) for k in(1,2)];ext(0,1.48,-.03,rrect(1.0,1.34,.01),.006,'glass','#d8ecff')
            for s in(-1,1):grid(lambda u,v:(s*(.55-.26*u*(1-.55*sin(v*pi)*.9)),2.2-1.38*v,.08+.03*sin(u*22)),18,10,'fabric','#f2b84a',both=True)
            tube([(-.56,2.24,.08),(.56,2.24,.08)],.018,'brass',BR,8)
    ext(0,.0,.0,[(-1.55,.35),(-.55,-.12),(.55,-.12),(1.55,.35),(1.55,.62),(-1.55,.62)],.42,'paint','#fbf3e2',.02,rx=-90) if False else None
    ext(0,.21,0,[(-1.5,-.5),(1.5,-.5),(1.5,-.05),(.58,.28),(-.58,.28),(-1.5,-.05)],.42,'paint','#fbf3e2',.02,rx=-90);ext(0,.48,0,[(-1.52,-.52),(1.52,-.52),(1.52,-.05),(.58,.3),(-.58,.3),(-1.52,-.05)],.13,'quilt','#e8a050',.04,rx=-90)
    for i,x in enumerate((-1.2,-.8,-.05,.75,1.18)):
        with T(x,.76,.02+.1*(abs(x)>.5),-20*(x>0)+15*(x<0),-18,i*9-18):box(0,-.17,0,.36,.36,.12,'fabric',['#e8644a','#fbf3e2','#6aa0c8','#f2c84a','#fbf3e2'][i],.055)
    for x in(-.35,.35):lathe(x,.55,.32,[(0,0),(.06,0),(.075,.06),(.05,.08),(0,.08)],'gloss','#f8f4ea',18);tor(x+.08,.59,.32,.025,.008,'gloss','#f8f4ea',rx=90,n=14,m=6)
def L_bakery():
    # a beehive oven with loaves on peels
    lathe(0,0,-.05,[(1.0,0),(1.02,.05),(1.0,.78),(1.04,.82),(1.04,.9),(.98,.9),(.95,1.1),(.86,1.45),(.66,1.8),(.36,2.05),(.22,2.12)],'plaster','#f0e2c8',40,wob=.012);cyl(0,2.05,-.05,.2,.6,'brick','#b86a48',n=20);cyl(0,2.6,-.05,.25,.06,'brick','#c87a54',n=20)
    n=15
    for i in range(n+1):
        a=pi*i/n
        with T(cos(a)*.47,1.0+sin(a)*.47,.86-.16*sin(a),0,-10*sin(a),math.degrees(a)-90):box(0,-.06,0,.1,.14,.2,'brick',R.choice(['#c06a48','#b05a3c','#cc7c54']),.012)
    box(0,.92,.93,1.2,.07,.24,'stone','#c8b8a0',.02);ext(0,.98,.80,arch(.86,.5),.1,'emit','#ff8a34');[cyl(-.25+i*.07,.98,.86,.03,.12+.14*R.random(),'emit',R.choice(['#ffb040','#ffd070']),r2=.004,n=7) for i in range(8)]
    ext(0,.06,.98,arch(.7,.62),.02,'paint','#3a2620');[tube([(-.26+(i%5)*.13,.12+(i//5)*.12,.96),(-.26+(i%5)*.13,.12+(i//5)*.12,1.02)],.055,'bark',R.choice(['#8a6a4a','#a07c54']),9) for i in range(15)]
    for i,(x,rz) in enumerate(((-1.28,6),(1.25,-7),(1.45,-4))):
        with T(x,0,.12,0,-6,rz):cyl(0,0,0,.022,1.6,'oak','#c89050',n=10);ext(0,1.8,0,rrect(.36,.5,.1),.025,'oak','#d8a468')
    for i in range(5):blob(-.45+i*.23,1.0,1.02,.1,'bread',['#c8803a','#d89448'][i%2],sx=1.05,sy=.62,sz=.8,amp=.06,n=14,seed=i);[box(-.45+i*.23,1.055,.98+k*.04,.12,.008,.01,'bread','#f0d8a8',.002,ry=25) for k in(0,1,2)]
def L_farmhouse():
    # a village pump over a stone trough, and a rooster for a weathervane
    ext(0,.26,.06,rrect(1.9,.52,.05),.72,'stone','#b8ac98',.03);box(0,.44,.06,1.66,.09,.5,'water','#7ab8c8',.01)
    for i in range(16):blob(-.88+i*.118,.06,.44,.07,'stone',R.choice(['#a89c88','#c4b8a4']),amp=.15,n=10,seed=i)
    cyl(0,.5,-.16,.11,.12,'iron','#2f5a48');cyl(0,.6,-.16,.075,.9,'iron','#3a6e58',n=20);cyl(0,1.45,-.16,.11,.14,'iron','#2f5a48');lathe(0,1.59,-.16,[(.1,0),(.05,.08),(.03,.16),(0,.2)],'iron','#3a6e58',18);tube([(0,1.2,-.12),(0,1.24,.12),(0,1.14,.2),(0,1.04,.21)],.045,'iron','#3a6e58',12,sm=5);tube([(0,1.52,-.2),(.28,1.62,-.24),(.55,1.28,-.24),(.6,.95,-.24)],.022,'iron','#2f5a48',9,sm=6);cyl(0,.5,.21,.011,.54,'water','#cfeaf4',n=8)
    with T(-1.0,0,-.1):
        cyl(0,0,0,.05,2.0,'weather','#7a6248');tube([(-.32,2.02,0),(.32,2.02,0)],.012,'iron',IR,8);tube([(0,2.0,-.3),(0,2.0,.3)],.012,'iron',IR,8);cyl(0,2,0,.014,.3,'iron',IR,n=8)
        ext(.02,2.32,0,[(-.3,.0),(-.2,.02),(-.1,-.06),(.08,-.06),(.18,.04),(.22,.2),(.3,.2),(.24,.27),(.26,.34),(.2,.31),(.17,.36),(.13,.31),(.1,.3),(.06,.14),(-.08,.1),(-.18,.3),(-.3,.34),(-.36,.2)],.025,'copper','#c88040',.008)
    for i in range(3):
        with T(1.15,.0,-.1,8):box(0,i*.36,0,.62,.35,.42,'straw','#d8b860',.03);[box(k*.16,i*.36-.003,0,.02,.357,.43,'fabric','#8a5a38',.004) for k in(-1,1)]
    with T(1.15,1.08,-.05):blob(0,.13,0,.17,'fabric','#d8703a',sx=1.2,amp=.05,n=16);sph(.17,.29,.03,.09,'fabric','#d8703a',n=14);ext(.17,.39,.03,[(-.05,-.02),(-.04,.05),(0,.02),(.03,.06),(.06,0)],.025,'fabric','#c8302c');cyl(.25,.275,.05,.022,.05,'gloss','#f0b040',r2=.003,rz=-90,n=8);sph(.21,.31,.10,.013,'gloss','#181014',n=8);[leaf(-.18,.16,.0,.24,.1,-90+k*16,-50,['#6a3a28','#b0522c'][abs(k)%2],.3,fam='fabric') for k in(-2,-1,0,1,2)]
