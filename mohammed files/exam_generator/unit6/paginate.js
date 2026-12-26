(function(){
 window.addEventListener('load', () => document.fonts.ready.then(function(){
  const body = document.body;
  const MM = 96 / 25.4;
  let pageNo = 1;                      // cover = page 1 (not numbered)
  const examPages = [];
  function newPage(first, mode){
    pageNo++;
    const p = document.createElement('div'); p.className = 'page';
    const hdr = window.HDR;
    let head;
    if (first && mode === 'exam') head = `<div class="h1"><div class="r">الصف : الثامن<br>الفصل الدراسي الثالث</div>
      <div class="c">${hdr.title}<br>${hdr.lesson}</div>
      <div class="l">المـــادة : الرياضيات<br>عدد صفحات الأسئلة : ( <span class="npg"></span> )</div></div>`;
    else head = `<div class="h2">${mode === 'key' ? hdr.keyline : hdr.cont}</div>`;
    p.innerHTML = `<div class="frame">${head}<div class="content"></div><div class="pno">${pageNo - 1}</div></div>`;
    body.appendChild(p);
    if (mode === 'exam') examPages.push(p);
    return p.querySelector('.content');
  }
  const over = c => c.scrollHeight > c.clientHeight + 1;
  function used(c){
    const last = c.lastElementChild; if (!last) return 0;
    const cs = getComputedStyle(last);
    return last.getBoundingClientRect().bottom - c.getBoundingClientRect().top + parseFloat(cs.marginBottom || 0);
  }
  function stretch(c, isLast){
    let left = c.clientHeight - used(c);
    if (left < 4) return;
    const lines = c.querySelectorAll('.dl');
    if (lines.length){
      const add = Math.min(left * 0.55 / lines.length, 7 * MM);
      lines.forEach(l => l.style.height = (l.getBoundingClientRect().height + add) + 'px');
      left = c.clientHeight - used(c);
    }
    const kids = Array.from(c.children);
    if (left > 4 && kids.length){
      const add = Math.min(left / kids.length, 11 * MM);
      kids.forEach(k => k.style.marginBottom = (parseFloat(getComputedStyle(k).marginBottom) + add) + 'px');
      for (let g = 0; g < 40 && over(c); g++) kids.forEach(k => k.style.marginBottom = Math.max(0, parseFloat(getComputedStyle(k).marginBottom) - 1) + 'px');
    }
  }
  function makeBlocks(pool){
    const kids = Array.from(pool.children), blocks = []; let carry = [];
    for (const k of kids){
      if (k.dataset.keep){ carry.push(k); continue; }
      if (carry.length){
        const w = document.createElement('div'); w.className = 'blk';
        if (carry.some(c => c.classList.contains('qhead'))) w.dataset.barrier = '1';
        carry.forEach(c => w.appendChild(c)); w.appendChild(k); blocks.push(w); carry = [];
      } else blocks.push(k);
    }
    return blocks;
  }
  function flow(pool, mode, doStretch){
    const remaining = makeBlocks(pool);
    if (mode === 'exam'){ const e = remaining.pop(), q = remaining.pop(); const w = document.createElement('div'); w.className = 'blk'; w.dataset.barrier = '1'; w.appendChild(q); w.appendChild(e); remaining.push(w); }
    let c = null, first = true;
    while (remaining.length){
      c = newPage(first, mode); first = false;
      c.appendChild(remaining.shift());
      let progressed = true;
      while (progressed && remaining.length){
        progressed = false;
        const b = remaining[0];
        c.appendChild(b);
        if (!over(c)){ remaining.shift(); progressed = true; continue; }
        c.removeChild(b);
        if (mode === 'exam' && (c.clientHeight - used(c)) > 0.07 * c.clientHeight){
          // fill the gap with the largest *added* (non-book) item that still fits; book/HOT items keep their order
          const elig = [];
          for (let j = 1; j < remaining.length; j++){
            const cand = remaining[j];
            if (cand.dataset.barrier || cand.querySelector('.qhead') || cand.classList.contains('end')) break;
            const kind = cand.dataset.kind;
            if (kind === 'mcq' || kind === 'new') elig.push(cand);
          }
          const sized = elig.map(e => { c.appendChild(e); const h = e.getBoundingClientRect().height; const ok = !over(c); c.removeChild(e); return {e, h, ok}; })
                            .filter(x => x.ok).sort((a, b) => b.h - a.h);
          if (sized.length){
            const e = sized[0].e; remaining.splice(remaining.indexOf(e), 1); c.appendChild(e); progressed = true;
          }
        }
      }
      if (doStretch) stretch(c);
    }
    pool.remove();
    return c;
  }
  document.querySelectorAll('.qn').forEach(q => q.textContent = '000)');
  // 1) exam pages
  const lastExam = flow(document.getElementById('src-exam'), 'exam', true);
  const nExam = examPages.length;
  document.querySelectorAll('.npg').forEach(e => e.textContent = nExam);
  // 2) number the questions in final order and gather answers
  let n = 0; const keyItems = [];
  document.querySelectorAll('.page .item').forEach(it => {
    it.querySelectorAll(':scope > .row .qn, :scope > .qt .qn, :scope > .sub .qn, :scope .qn').forEach(()=>{});
  });
  document.querySelectorAll('.page .qn').forEach(q => { n++; q.textContent = n + ')'; q.dataset.n = n; });
  document.querySelectorAll('.page .item').forEach(it => {
    const a = it.querySelector(':scope > .ans'); if (!a) return;
    const q = it.querySelector('.qn');
    const tag = it.querySelector('.tag');
    const k = document.createElement('div'); k.className = 'kitem';
    k.innerHTML = `<span class="kn">${q.textContent}</span> ${a.innerHTML} <span class="ktag">${tag ? tag.textContent : ''}</span>`;
    const w = k.querySelector('.why'), kt = k.querySelector(':scope > .ktag'); if (w && kt) { w.append(' '); w.append(kt); }
    keyItems.push(k);
  });
  const kp = document.getElementById('src-key');
  keyItems.forEach(k => kp.appendChild(k));
  window.NQ = n;
  // 3) key pages
  const lastKey = flow(kp, 'key', false);
  document.querySelectorAll('.content').forEach(c => { for (let g = 0; g < 60 && over(c); g++) c.querySelectorAll('.dl').forEach(l => l.style.height = (l.getBoundingClientRect().height - 0.4) + 'px'); });
  window.OVERFLOW = Array.from(document.querySelectorAll('.content')).filter(c => over(c)).length;
  window.LEFT = Array.from(document.querySelectorAll('.page')).map((p, i) => {
    const c = p.querySelector('.content'); return c ? Math.round((c.clientHeight - used(c)) / MM) : -1; });
  window.PAGES = document.querySelectorAll('.page').length;
  window.NEXAM = nExam;
  window.DONE = true;
 }));
})();
