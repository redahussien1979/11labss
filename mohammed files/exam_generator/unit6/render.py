# -*- coding: utf-8 -*-
import sys, subprocess, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def build(L, out_name):
    css = open(f'{HERE}/style.css').read(); js = open(f'{HERE}/paginate.js').read()
    n1 = L.n_mcq; n2 = L.marks2; tot = n1 + n2
    hdr = dict(title='امتحان تدريبي شامل', lesson=f'الدرس {L.num}: {L.title}',
               cont=f'تابع / امتحان تدريبي – الرياضيات – الصف الثامن – الوحدة 6 – الدرس {L.num}',
               keyline=f'مفتاح الإجابات – الدرس {L.num}: {L.title}')
    q1h = (f'<div class="item qhead" data-keep="1"><div class="markbox"><div></div><div>{n1}</div></div>'
           f'<div class="qlabel">السؤال الأول</div></div>'
           f'<div class="item instr" data-keep="1">ضع دائرة حول رمز الإجابة الصحيحة فيما يأتي :</div>')
    q2h = (f'<div class="item qhead" data-keep="1"><div class="markbox"><div></div><div>{n2}</div></div>'
           f'<div class="qlabel">السؤال الثاني</div></div>'
           f'<div class="item instr" data-keep="1">أجب عن الأسئلة الآتية موضحًا خطوات الحل :</div>')
    # first mcq carries q1 header (keep=1 chain), first written item carries q2 header
    pool = q1h + ''.join(L.q1) + q2h + ''.join(L.q2) + '<div class="item end" data-barrier="1">انتهت الأسئلة &nbsp;–&nbsp; بالتوفيق والنجاح</div>'
    st = L.stats
    cover = f'''
<div class="page cover"><div class="frame">
 <div class="stud"><div class="tri"></div><div class="studf">
  <div>اسم الطالب: ..............................</div><div>المدرسة: ..............................</div>
  <div>الصف / الشعبة: ........................</div><div>التاريخ: ..............................</div></div></div>
 <div class="ctitle">
  <div class="big">امتحان تدريبي</div>
  <div>الصف الثامن – الفصل الدراسي الثالث</div>
  <div>الوحدة 6: التحويلات</div>
  <div class="lesson">الدرس {L.num}: {L.title}</div>
  <div>المادة: الرياضيات</div>
 </div>
 <div class="band"></div>
 <div class="note"><b>محتوى الامتحان:</b> جميع أمثلة وتمارين الدرس في الكتاب (الصفحات {L.pages}) {L.intro}،
 ويلي ذلك أسئلة إضافية من خارج الكتاب بمستوى متوسط وصعب على غرار اختبارات أمريكية وبريطانية (GCSE / SAT / AMC 8 / Common Core).<br>
 <b>كل سؤال من الكتاب</b> مكتوب بجانبه رقم الصفحة والتمرين لتسهل مراجعة الإجابة من الكتاب.<br>
 <b>مفتاح الإجابات</b> في آخر الملف يتضمن إجابات «مسائل مهارات التفكير العليا» (★) والأسئلة الإضافية فقط.</div>
 <div class="tcap">يملأ هذا الجدول بدقة تامة من قبل لجنة التقدير</div>
 <table class="grade">
  <tr><th rowspan="2">رقم السؤال</th><th rowspan="2">درجة السؤال</th><th colspan="3">درجة المقدر</th></tr>
  <tr><th>بالأرقام</th><th>بالحروف</th><th>الاسم</th></tr>
  <tr><td>الأول<br>( الموضوعي )</td><td class="n">{n1}</td><td></td><td></td><td></td></tr>
  <tr><td>الثاني<br>( المقالي )</td><td class="n">{n2}</td><td></td><td></td><td></td></tr>
  <tr><td>المجموع</td><td class="n">{tot}</td><td></td><td></td><td></td></tr>
 </table>
</div></div>'''
    keyhead = ('<div class="keyh">مفتاح الإجابات (لولي الأمر)</div>'
               '<div class="keysub">إجابات «مسائل مهارات التفكير العليا» (★) والأسئلة الإضافية فقط – أما أسئلة الكتاب فتراجع من الكتاب بحسب الصفحة المكتوبة بجانب كل سؤال</div>')
    doc = (f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>الدرس {L.num}</title>'
           f'<style>{css}</style></head><body>{cover}<div id="src-exam" class="src-pool">{pool}</div>'
           f'<div id="src-key" class="src-pool"><div class="keyhead-src" data-keep="1">{keyhead}</div></div>'
           f'<script>window.HDR={json.dumps(hdr, ensure_ascii=False)};{js}</script></body></html>')
    if getattr(L, 'kpad', None):      # roomier answer key when its last page would be half empty
        doc = doc.replace('</head>', f'<style>.kitem{{padding:{L.kpad}mm 0 !important}}</style></head>')
    # key header must be a block that sticks to the first key item
    doc = doc.replace('<div class="keyhead-src" data-keep="1">', '<div class="keyhead-src" data-keep="1" style="display:block">')
    html_path = f'{HERE}/{out_name}.html'
    open(html_path, 'w').write(doc)
    return html_path

def to_pdf(html_path, pdf_path, tag=''):
    """tries several answer-line heights and prints the layout whose last exam page and last key page are fullest"""
    js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch(); let best = null;
  const run = async (h) => {{
    const p = await b.newPage(); p.on('pageerror', e => console.log('PAGEERROR', e.message));
    await p.addInitScript(v => document.addEventListener('DOMContentLoaded', () => document.documentElement.style.setProperty('--dl', v + 'mm')), h);
    await p.goto('file://{html_path}');
    await p.waitForFunction(() => window.DONE === true, null, {{timeout: 60000}});
    const r = await p.evaluate(() => ({{pages: window.PAGES, nexam: window.NEXAM, nq: window.NQ, over: window.OVERFLOW, left: window.LEFT}}));
    return [p, r];
  }};
  for (let h = 7.4; h < 9.01; h += 0.2) {{
    const [p, r] = await run(h); await p.close();
    const gap = Math.max(...r.left.slice(1, r.nexam)), last = r.left[r.nexam];
    const score = r.over * 1e6 + last + gap * 1.5; if (!best || score < best[0]) best = [score, h];
  }}
  const [p, r] = await run(best[1]); r.dl = best[1]; console.log(JSON.stringify(r));
  await p.pdf({{ path: '{pdf_path}', width: '210mm', height: '297mm', printBackground: true, margin: {{top:0,bottom:0,left:0,right:0}} }});
  await b.close();
}})();"""
    open(f'{HERE}/out/_r{tag}.js', 'w').write(js)
    r = subprocess.run(['node', f'{HERE}/out/_r{tag}.js'], capture_output=True, text=True, cwd=HERE)
    print(r.stdout.strip(), r.stderr.strip()[:500])
