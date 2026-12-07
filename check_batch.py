import json, sys, re
n=sys.argv[1].zfill(2)
src=json.load(open(f'/home/claude/arq/batches/batch_{n}.json',encoding='utf-8'))
try: out=json.load(open(f'/home/claude/arq/out/batch_{n}.json',encoding='utf-8'))
except Exception as e: print('ERROR cannot read output:',e); sys.exit(1)
err=[]
if len(out)!=len(src): err.append(f'count {len(out)} != {len(src)}')
for i,(s,o) in enumerate(zip(src,out)):
    p=f"[{i}] {s['id']}: "
    if o.get('id')!=s['id']: err.append(p+'id mismatch/order'); continue
    if o.get('verdict') not in ('ok','fixed','remove'): err.append(p+'bad verdict')
    if o.get('confidence') not in ('high','medium','low'): err.append(p+'bad confidence')
    opts=o.get('options',[])
    if len(opts)!=4: err.append(p+f'{len(opts)} options (need 4)')
    if len(set(x.strip() for x in opts))!=len(opts): err.append(p+'duplicate options')
    if not isinstance(o.get('answer'),int) or not 0<=o['answer']<len(opts): err.append(p+'bad answer index')
    q=o.get('question','')
    if not q.strip(): err.append(p+'empty question')
    ex=o.get('explanation','')
    if not ex.strip(): err.append(p+'empty explanation')
    for f,t in (('question',q),('explanation',ex),('options',' '.join(opts))):
        if 'ـ' in t: err.append(p+f'kashida in {f}')
        if re.search('[یک]',t): err.append(p+f'Persian letter in {f}')
        if re.search(r'(?<!\d),|,(?!\d)',t): err.append(p+f'Latin comma in {f} (use ، ; 1,000 in numbers is fine)')
        if re.search(r'\s{2,}',t) or (f!='options' and t!=t.strip()): err.append(p+f'extra spaces in {f}')
    if re.search(r'[.!؟?،]\s*[؟?]$|؟\s*؟',q): err.append(p+'double punctuation at end of question')
    if o.get('verdict')=='ok':
        if q!=s['question'] or opts[:len(s['options'])]!=s['options'] or o['answer']!=s['answer'] or len(opts)!=len(s['options']):
            err.append(p+'verdict ok but question/options/answer changed (use fixed)')
    if o.get('verdict')!='ok' and not o.get('changes','').strip(): err.append(p+'changes note missing')
print('\n'.join(err) if err else f'OK batch {n}: {len(out)} questions')
