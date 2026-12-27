import sys,os
from PIL import Image,ImageDraw
# g.py out cols w dir rooms...
o,c,w,d=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];rs=[r for r in sys.argv[5:] if os.path.exists(f'shots/{d}/{r}.jpg')];h=w*9//16
n=-(-len(rs)//c);I=Image.new('RGB',(c*w,n*h))
for i,r in enumerate(rs):
  im=Image.open(f'shots/{d}/{r}.jpg').resize((w,h));ImageDraw.Draw(im).text((6,4),r,fill='yellow');I.paste(im,(i%c*w,i//c*h))
I.save(o,quality=88);print(rs)
