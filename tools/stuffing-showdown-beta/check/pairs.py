import json,sys,os
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
F='/home/claude/jorj1989f29/games/stuffing-showdown-beta/fonts/'
for n in ['dough','crumb-bold']:
    if not os.path.exists(f'/tmp/{n}.ttf'):
        t=TTFont(F+n+'.woff2');t.flavor=None;t.save(f'/tmp/{n}.ttf')
big=ImageFont.truetype('/tmp/dough.ttf',50);mid=ImageFont.truetype('/tmp/crumb-bold.ttf',30)
N=json.loads(json.loads(open('/tmp/names.json').read()));N.update(night='Night Kitchen',diner='Retro Diner',haunted='Haunted Pantry',space='Space Galley',c0='Chapter 1 Kitchen',c1='Chapter 2 Kitchen',c2='Chapter 3 Freezer',c3='Chapter 4 Cupcake Room',c4='Final Chapter Hall')
DONE=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
O='/mnt/project-files/stuffing-showdown-beta/pairs/';os.makedirs(O,exist_ok=True)
rs=sys.argv[1].split(',');ims=[]
for i,r in enumerate(rs):
    I=Image.new('RGB',(2580,800),'#241a1c');d=ImageDraw.Draw(I)
    for k,(p,t) in enumerate([('pb','Before'),('pa','After')]):
        I.paste(Image.open(f'shots/{p}/{r}.jpg').resize((1280,720)),(k*1300,80));d.text((k*1300+1280-(120 if k else 130),24),t,font=mid,fill='#ffd76a' if k else '#d9cfc4',anchor='la')
    d.text((20,12),f'{i+1}. {N[r]}',font=big,fill='#fff4e0')
    d.text((1320,24),'Arena finished' if r in DONE else 'In progress',font=mid,fill='#9be08a' if r in DONE else '#ffb27a')
    I.save(f'{O}{i+1:02d}-{r}.jpg',quality=88);ims.append(I)
for s in range(0,len(ims),4):
    q=ims[s:s+4];S=Image.new('RGB',(1806,560*len(q)),'#241a1c')
    for j,I in enumerate(q):S.paste(I.resize((1806,560),Image.LANCZOS),(0,560*j))
    S.save(f'{O}sheet-{s//4+1}.jpg',quality=88)
print(os.listdir(O))
