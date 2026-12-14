import sys; sys.path.insert(0,'/tmp/claude-0/s/072624460108/scratchpad/ex2')
from lib import *
CROPS=[
 ('l4_quilt',23,410,650,600,786,False),
 ('l4_ball',24,55,315,262,445,False),
 ('l4_t8',24,50,672,252,815),
 ('l4_t9',24,430,672,600,800),
 ('l4_x10',24,80,925,252,1062),
 ('l4_x11',24,440,925,600,1062),
 ('l4_epcot',26,52,675,300,988,False),
]
make_crops(CROPS)
if __name__=='__main__':
    from PIL import Image
    ims=[Image.open(f'{HERE}/img/{c[0]}.png') for c in CROPS]
    S=Image.new('RGB',(1500,520),'#ddd'); x=0
    for im in ims:
        s=min(1,330/im.width,500/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
        S.paste(im,(x,0)); x+=im.width+8
    S.save(f'{SCR}/ex2/out/sheet4.png')
