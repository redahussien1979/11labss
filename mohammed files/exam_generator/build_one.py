import sys, importlib
sys.path.insert(0, '/tmp/claude-0/s/072624460108/scratchpad/ex2'); sys.path.insert(0, '/tmp/claude-0/s/072624460108/scratchpad/ex2/lessons')
from render import *
n = sys.argv[1]
mod = importlib.import_module(f'l{n}')
p = build(mod.L, f'lesson{n}')
to_pdf(p, f'{HERE}/out/lesson{n}.pdf')
print(mod.L.stats, 'mcq', mod.L.n_mcq, 'marks2', mod.L.marks2)
