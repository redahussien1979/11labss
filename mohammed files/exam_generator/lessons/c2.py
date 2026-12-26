from PIL import Image
import sys; sys.path.insert(0,'/tmp/claude-0/s/072624460108/scratchpad/ex2')
from lib import *
CROPS=[
 ('l2_ex1',9,120,698,402,812),
 ('l2_chka',10,255,120,535,268),
 ('l2_ex2',10,270,655,420,730),
 ('l2_chkb',11,105,95,302,186),
 ('l2_gp1',11,125,525,255,645),
 ('l2_hw1',12,150,115,250,195),
 ('l2_hw2',12,70,375,265,434),
 ('l2_hw4',13,255,45,420,158),
 ('l2_h5',13,165,545,305,655),
 ('l2_h7',13,150,960,335,1085),
 ('l2_e8',14,60,120,170,240),
 ('l2_e9',14,30,355,205,495),
 ('l2_e10',14,125,750,250,880),
]
make_crops(CROPS)
crop('l2_h6',13,(135,690,610,860))
_a=Image.open(f'{HERE}/img/l2_h6.png'); _k=SCALE
from PIL import ImageDraw
ImageDraw.Draw(_a).rectangle([int((538-135)*_k),0,_a.width,int((792-690)*_k)],fill='white'); _a.save(f'{HERE}/img/l2_h6.png')
CROPS.append(('l2_h6',))
from PIL import Image
ims=[Image.open(f'{HERE}/img/{c[0]}.png') for c in CROPS]
W=1500; y=0; x=0; rowh=0; pos=[]
for im in ims:
    s=min(1,380/im.width)
    if s<1: im=im.resize((int(im.width*s),int(im.height*s)))
    if x+im.width>W: x=0; y+=rowh+8; rowh=0
    pos.append((im,x,y)); x+=im.width+8; rowh=max(rowh,im.height)
S=Image.new('RGB',(W,y+rowh+8),'#ddd')
for im,x,y in pos: S.paste(im,(x,y))
S.save(f'{SCR}/ex2/out/sheet2.png'); print(S.size)
