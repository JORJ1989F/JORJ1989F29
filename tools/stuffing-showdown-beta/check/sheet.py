import sys
from PIL import Image,ImageDraw
# sheet.py out cols w files...
o,c,w,*f=sys.argv[1:];c=int(c);w=int(w);h=w*9//16
r=(len(f)+c-1)//c;S=Image.new('RGB',(c*w,r*h));d=ImageDraw.Draw(S)
for i,x in enumerate(f):
    m=Image.open(x).convert('RGB');
    if m.width/m.height<1.7: m=m.crop((0,0,m.width,m.width*9//16))
    S.paste(m.resize((w,h),3),(i%c*w,i//c*h));d.text((i%c*w+4,i//c*h+4),x.split('/')[-1][:-4],fill=(255,255,0))
S.save(o,quality=85)
