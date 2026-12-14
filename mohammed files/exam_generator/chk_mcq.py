import sys, importlib, re
sys.path.insert(0,'.'); sys.path.insert(0,'lessons')
import lib
rec=[]
orig=lib.Lesson.mcq
def mcq(self,text_,opts,ans,why,**kw):
    rec.append((self.num,text_,opts,ans,why)); return orig(self,text_,opts,ans,why,**kw)
lib.Lesson.mcq=mcq
for n in range(1,8):
    importlib.import_module(f'l{n}')
def nums(s): return re.findall(r'\d+(?:\.\d+)?',re.sub(r'[$\\{}^]','',str(s)))
bad=0
for n,t,o,a,w in rec:
    on=nums(o[a])
    # all numbers of correct option appear in why
    wn=set(nums(w))
    miss=[x for x in on if x not in wn]
    # does any wrong option's numeric set equal correct? 
    if on and miss:
        bad+=1; print(n,'|',t[:60],'| ans',o[a],'| miss',miss,'| why:',w[:110])
print(len(rec),'mcqs; flagged',bad)
