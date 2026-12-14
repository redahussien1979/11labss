import sys; sys.path.insert(0,'/tmp/claude-0/s/072624460108/scratchpad/ex2')
from lib import *
CROPS=[
 ('l6_ex1',35,140,265,250,414,False),
 ('l6_ex2',35,160,625,295,722,False),
 ('l6_chka',36,440,177,650,285,False),
 ('l6_ex3',36,258,598,418,792,False),
 ('l6_chkb',37,150,108,298,218,False),
 ('l6_gp1',37,650,468,792,558,False),
 ('l6_gp2',37,132,472,432,536,False),
 ('l6_gp3',37,660,698,862,832,False),
 ('l6_hw1',38,590,198,782,352,False),
 ('l6_hw2',38,240,198,402,332,False),
 ('l6_hw3',38,78,452,302,612,False),
 ('l6_hw4',38,455,440,592,602,False),
 ('l6_hw5',38,52,618,302,782,False),
 ('l6_hw7',39,155,85,692,302),
 ('l6_h9',39,358,618,862,660),
 ('l6_h10',39,128,738,292,928,False),
 ('l6_e12',40,185,168,318,372,False),
 ('l6_e13',40,268,382,432,520,False),
 ('l6_e14',40,498,658,802,872,False),
 ('l6_e15',40,108,652,398,912,False),
 ('l6_e16',40,98,968,262,1112,False),
 ('l6_e17',40,458,962,642,1112,False),
]
make_crops(CROPS)
if __name__=='__main__':
    from PIL import Image
    ims=[Image.open(f'{HERE}/img/{c[0]}.png') for c in CROPS]
    W=1500; y=x=rh=0; pos=[]
    for im in ims:
        s=min(1,330/im.width,300/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
        if x+im.width>W: x=0; y+=rh+8; rh=0
        pos.append((im,x,y)); x+=im.width+8; rh=max(rh,im.height)
    S=Image.new('RGB',(W,y+rh+8),'#ddd')
    for im,x,y in pos: S.paste(im,(x,y))
    S.save(f'{SCR}/ex2/out/sheet6.png'); print(S.size)
