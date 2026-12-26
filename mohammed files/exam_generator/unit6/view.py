import sys,subprocess,glob,os
from PIL import Image
n=sys.argv[1]; per=int(sys.argv[2]) if len(sys.argv)>2 else 3
for f in glob.glob(f'out/v{n}-*')+glob.glob(f'out/V{n}_*'): os.remove(f)
subprocess.run(['pdftoppm','-r','95','-png',f'out/lesson{n}.pdf',f'out/v{n}'],check=True)
fs=sorted(glob.glob(f'out/v{n}-*.png'))
for i in range(0,len(fs),per):
    im=[Image.open(f) for f in fs[i:i+per]]; W=im[0].width
    S=Image.new('RGB',(W*per,im[0].height),'white')
    for j,a in enumerate(im): S.paste(a,(j*W,0))
    S.save(f'out/V{n}_{i//per:02d}.png')
print(len(fs))
