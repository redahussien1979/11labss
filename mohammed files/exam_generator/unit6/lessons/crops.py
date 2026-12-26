from lib import make_crops
CROPS=[('l1_act2',30,155,135,362,349),('l1_act3',30,157,640,364,854),('l1_lab1',31,770,228,868,328),('l1_lab2',31,148,252,218,296),
('l1_lab3',31,85,470,196,630),('l1_lab4',31,530,470,646,630),('l1_lab5',31,95,692,250,936),('l1_lab6',31,546,692,796,862),
('l1_lab8',32,344,247,488,404),('l1_lab9',32,656,247,846,404),('l1_tA',2,632,852,828,1051),('l1_tB',2,380,852,577,1051),
('l1_ball',3,156,743,335,922),('l1_zoo',5,60,880,272,1091,False),('l1_dna',5,360,1157,656,1227),('l1_t19',6,222,418,401,597),
('l2_mid5',14,167,1066,346,1246),('l2_sun',9,137,128,350,344),('l2_flower',9,249,603,463,818),('l2_frog',8,390,962,534,1106),
('l2_quilt',10,57,952,230,1126),('l2_bfly',12,63,986,236,1159),('l2_t20',13,200,130,414,344),('l2_t21',13,236,390,414,569),
('l3_s1',15,368,188,460,279),('l3_s2',15,590,190,744,308),('l3_s3',15,816,174,992,373),('l3_tire',19,648,927,861,1141),
('l3_12a',21,110,774,311,962,False),('l3_12b',21,352,774,603,962,False),('l3_12c',21,645,774,790,965,False),
('l4_lab1',53,556,230,896,484),('l4_lab2',53,122,230,462,484),('l4_lab3',53,390,656,538,754),('l4_lab4',53,385,980,754,1188),
('l4_pent',26,496,163,632,296),('l4_t14',28,175,132,391,349),('l4_t15',28,216,386,346,533),
('l4_car',29,770,602,985,802),('l4_girl',29,480,602,677,801),('l4_koala',29,165,604,363,801)]
if __name__=='__main__':
    import sys; from PIL import Image; from lib import HERE
    make_crops(CROPS)
    from PIL import ImageDraw
    f=f'{HERE}/img/l3_s3.png'; im=Image.open(f); ImageDraw.Draw(im).rectangle((236,352,im.width,im.height),fill='white'); im.save(f)   # stray answer line
    W=1900; x=y=rh=0; pos=[]
    for q in CROPS:
        im=Image.open(f'{HERE}/img/{q[0]}.png'); s=min(1,300/im.width,340/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
        if x+im.width>W: x=0; y+=rh+8; rh=0
        pos.append((im,x,y)); x+=im.width+8; rh=max(rh,im.height)
    S=Image.new('RGB',(W,y+rh+8),'#ddd')
    for im,x,y in pos: S.paste(im,(x,y))
    S.save(f'{HERE}/out/crops.png')
