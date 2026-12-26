import sys; sys.path.insert(0,'/tmp/claude-0/s/072624460108/scratchpad/ex2')
from lib import *
CROPS=[
 ('l5_ex1',28,170,590,274,702),
 ('l5_ex2',29,305,78,500,162),
 ('l5_chka',29,298,562,448,680),
 ('l5_chkb',29,455,562,578,680),
 ('l5_chkc',29,600,562,805,680),
 ('l5_gp1',30,138,655,322,762),
 ('l5_gp2',30,520,655,800,762),
 ('l5_hw1',31,85,232,262,303),
 ('l5_hw2',31,325,228,472,296),
 ('l5_hw3',31,572,228,745,314),
 ('l5_wy',31,38,603,272,772,False),
 ('l5_tab',32,160,55,405,247,False),
 ('l5_box',32,280,298,450,470),
 ('l5_iso',32,145,778,302,885),
 ('l5_e15',33,80,225,240,324),
 ('l5_e16',33,360,222,478,330),
 ('l5_e17',33,580,225,702,335),
 ('l5_map',33,35,765,255,925,False),
 ('l5_sq',34,135,855,287,935),
]
make_crops(CROPS)
if __name__=='__main__':
    from PIL import Image
    ims=[Image.open(f'{HERE}/img/{c[0]}.png') for c in CROPS]
    W=1500; y=x=rh=0; pos=[]
    for im in ims:
        s=min(1,340/im.width); im=im.resize((int(im.width*s),int(im.height*s)))
        if x+im.width>W: x=0; y+=rh+8; rh=0
        pos.append((im,x,y)); x+=im.width+8; rh=max(rh,im.height)
    S=Image.new('RGB',(W,y+rh+8),'#ddd')
    for im,x,y in pos: S.paste(im,(x,y))
    S.save(f'{SCR}/ex2/out/sheet5.png'); print(S.size)
