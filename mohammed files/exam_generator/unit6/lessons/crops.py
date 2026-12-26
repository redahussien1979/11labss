from lib import make_crops
CROPS=[

('l1_tA',2,632,852,828,1051),('l1_tB',2,380,852,577,1051),
('l1_ball',3,156,743,335,922),('l1_zoo',5,60,880,272,1091,False),('l1_dna',5,360,1157,656,1227),('l1_t19',6,222,418,401,597),
('l2_mid5',14,167,1066,346,1246),('l2_sun',9,137,128,350,344),('l2_flower',9,249,603,463,818),('l2_frog',8,390,962,534,1106),
('l2_quilt',10,57,952,230,1126),('l2_bfly',12,63,986,236,1159),('l2_t20',13,200,130,414,344),('l2_t21',13,236,390,414,569),
('l3_tire',19,648,927,861,1141),
('l3_12a',21,110,774,311,962,False),('l3_12b',21,352,774,603,962,False),('l3_12c',21,645,774,790,965,False),

('l4_pent',26,496,163,632,296),('l4_t14',28,175,132,391,349),('l4_t15',28,216,386,346,533),
('l4_car',29,770,602,985,802),('l4_girl',29,480,602,677,801),('l4_koala',29,165,604,363,801)]
if __name__=='__main__':
    import sys; from PIL import Image; from lib import HERE
    make_crops(CROPS)
    from PIL import ImageDraw
    W=1900; x=y=rh=0; pos=[]
    for q in CROPS:
        im=Image.open(f'{HERE}/img/{q[0]}.png'); s=min(1,300/im.width,340/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
        if x+im.width>W: x=0; y+=rh+8; rh=0
        pos.append((im,x,y)); x+=im.width+8; rh=max(rh,im.height)
    S=Image.new('RGB',(W,y+rh+8),'#ddd')
    for im,x,y in pos: S.paste(im,(x,y))
    S.save(f'{HERE}/out/crops.png')
