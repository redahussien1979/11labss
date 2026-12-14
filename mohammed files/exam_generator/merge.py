from pypdf import PdfReader, PdfWriter
import subprocess
def first_key(n):
    r=PdfReader(f'out/lesson{n}.pdf')
    for i in range(len(r.pages)):
        t=subprocess.run(['pdftotext','-f',str(i+1),'-l',str(i+1),f'out/lesson{n}.pdf','-'],capture_output=True,text=True).stdout
        if 'لولي الأمر' in t: return i
nex={n:first_key(n) for n in range(1,8)}
print(nex)
titles={1:'المستقيمات (القواطع والزوايا)',2:'البرهان الهندسي',3:'زوايا المثلثات',4:'المضلعات والزوايا',5:'نظرية فيثاغورس',6:'استخدام نظرية فيثاغورس',7:'المسافة على المستوى الإحداثي'}
w=PdfWriter(); rd={n:PdfReader(f'out/lesson{n}.pdf') for n in nex}
for n in nex: assert len(rd[n].pages)>nex[n]
bk=[]
for n in nex:
    bk.append((f'الأسئلة – الدرس {n}: {titles[n]}',len(w.pages)))
    for i in range(nex[n]): w.add_page(rd[n].pages[i])
for n in nex:
    bk.append((f'مفتاح الإجابات – الدرس {n}: {titles[n]}',len(w.pages)))
    for i in range(nex[n],len(rd[n].pages)): w.add_page(rd[n].pages[i])
for t,p in bk: w.add_outline_item(t,p)
out='combined.pdf'; w.write(out); print(len(w.pages),bk)
