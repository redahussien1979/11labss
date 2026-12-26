import sys, os, importlib
B = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [B, B + '/lessons']
from render import *
n = sys.argv[1]; os.makedirs(f'{HERE}/out', exist_ok=True)
mod = importlib.import_module(f'l{n}')
to_pdf(build(mod.L, f'lesson{n}'), f'{HERE}/out/lesson{n}.pdf', n)
print(mod.L.stats, 'mcq', mod.L.n_mcq, 'marks2', mod.L.marks2)
