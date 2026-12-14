import sys, subprocess, glob, os
from PIL import Image
n, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); dpi = sys.argv[4] if len(sys.argv) > 4 else '70'
O = f'/tmp/claude-0/s/072624460108/scratchpad/ex2/out/s{n}'
for f in glob.glob(O + '-*.png'): os.remove(f)
subprocess.run(['pdftoppm', '-r', dpi, '-png', '-f', str(a), '-l', str(b), f'/tmp/claude-0/s/072624460108/scratchpad/ex2/out/lesson{n}.pdf', O], check=True)
fs = sorted(glob.glob(O + '-*.png')); ims = [Image.open(f) for f in fs]
w, h = ims[0].size; k = len(ims)
S = Image.new('RGB', (w * k, h), 'white')
for i, im in enumerate(ims): S.paste(im, (i * w, 0))
S.save(O + '_sheet.png'); print(S.size, [os.path.basename(f) for f in fs])
