import sys,glob
from PIL import Image,ImageDraw
fs=sys.argv[2:];c=int(3 if len(fs)<10 else 4);w=1920//c;h=w*9//16
r=(len(fs)+c-1)//c;o=Image.new('RGB',(w*c,(h+18)*r))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h));x,y=i%c*w,i//c*(h+18);o.paste(im,(x,y+18));ImageDraw.Draw(o).text((x+4,y+3),f.split('/')[-1][:-4],fill='white')
o.save(sys.argv[1],quality=85)
