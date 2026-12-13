window.addEventListener('load', () => document.fonts.ready.then(function(){
  const body = document.body;
  const HDR = 'تابع / امتحان تدريبي – الرياضيات – الصف الثامن – الوحدة 5 – الدرس 1: المستقيمات';
  let pageNo = 0;
  const examPages = [];
  function newPage(first, keyMode){
    pageNo++;
    const p = document.createElement('div'); p.className = 'page';
    let head;
    if (first) head = `<div class="h1"><div class="r">الصف : الثامن<br>الفصل الدراسي الثالث</div>
      <div class="c">امتحان تدريبي – الدرس الأول<br>المستقيمات (القواطع والزوايا)</div>
      <div class="l">المـــادة : الرياضيات<br>عدد صفحات الأسئلة : ( <span class="npg"></span> )</div></div>`;
    else head = `<div class="h2">${keyMode ? 'مفتاح الإجابات – امتحان تدريبي – الدرس 1: المستقيمات' : HDR}</div>`;
    p.innerHTML = `<div class="frame">${head}<div class="content"></div><div class="pno">${pageNo}</div></div>`;
    body.appendChild(p);
    if (!keyMode) examPages.push(p);
    return p.querySelector('.content');
  }
  function flow(pool, keyMode){
    let c = newPage(!keyMode, keyMode);
    for (const it of Array.from(pool.children)) {
      if (it.classList.contains('pb')) { c = newPage(false, keyMode); continue; }
      c.appendChild(it);
      if (c.scrollHeight > c.clientHeight + 1) {
        if (c.children.length === 1) continue;   // too tall even alone: keep
        c.removeChild(it); c = newPage(false, keyMode); c.appendChild(it);
      }
    }
    pool.remove();
  }
  pageNo = 0;
  flow(document.getElementById('src-exam'), false);
  const nExam = examPages.length;
  document.querySelectorAll('.npg').forEach(e => e.textContent = nExam);
  flow(document.getElementById('src-key'), true);
  // overflow report for checking
  window.OVERFLOW = Array.from(document.querySelectorAll('.content')).filter(c => c.scrollHeight > c.clientHeight + 1).length;
  window.PAGES = document.querySelectorAll('.page').length;
  window.DONE = true;
}));
