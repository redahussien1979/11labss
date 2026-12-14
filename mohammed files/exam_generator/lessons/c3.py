import sys; sys.path.insert(0,'/tmp/claude-0/s/072624460108/scratchpad/ex2')
from lib import *
CROPS=[
 ('l3_flag',15,445,496,676,662,False),
 ('l3_ex3',16,270,829,488,932),
 ('l3_ext',16,570,590,812,732),
 ('l3_chkc',17,130,98,360,215),
 ('l3_gp1',17,605,350,765,455),
 ('l3_gp2',17,255,392,447,590,False),
 ('l3_gp4',17,520,742,702,815),
 ('l3_hw1',18,598,232,848,352,False),
 ('l3_hw2',18,125,192,335,368,False),
 ('l3_hw5',18,75,740,295,800),
 ('l3_hw6',18,345,740,525,832),
 ('l3_hw7',18,555,740,805,800),
 ('l3_t10',19,160,120,312,195),
 ('l3_t11',19,420,118,548,195),
 ('l3_t12',19,675,112,812,246),
 ('l3_h13',19,170,352,352,482),
 ('l3_e16',20,68,176,232,247),
 ('l3_e17',20,338,165,518,242),
 ('l3_e18',20,585,168,742,258),
 ('l3_e24',20,78,795,252,845),
 ('l3_e25',20,345,778,472,870),
 ('l3_e26',20,570,788,775,868),
 ('l3_e27',20,50,908,262,972),
 ('l3_m38',27,222,549,432,697),
]
make_crops(CROPS)
if __name__=='__main__':
    from PIL import Image
    ims=[Image.open(f'{HERE}/img/{c[0]}.png') for c in CROPS]
    W=1500; y=x=rh=0; pos=[]
    for im in ims:
        s=min(1,360/im.width); im=im.resize((int(im.width*s),int(im.height*s)))
        if x+im.width>W: x=0; y+=rh+8; rh=0
        pos.append((im,x,y)); x+=im.width+8; rh=max(rh,im.height)
    S=Image.new('RGB',(W,y+rh+8),'#ddd')
    for im,x,y in pos: S.paste(im,(x,y))
    S.save(f'{SCR}/ex2/out/sheet3.png'); print(S.size)
