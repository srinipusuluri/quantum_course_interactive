/* QuantumPath: static Quantum Computing, QML & Quantum Finance course portal. Data lives in data/lectures.json;
   videos, slides and documents stay in Google Drive; lab code lives in code/.
   Python runs in the page with Pyodide, inside a Web Worker. */
const REPO = 'https://github.com/srinipusuluri/quantum_course_interactive';
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';
const COURSE_FILES = [
  ['Course files in Google Drive (videos, slides, scripts, workbooks)', 'https://drive.google.com/drive/folders/1d1qFCxTkZ4RG6SblEOvRD3BTecBVEZ2m', 'Google Drive'],
  ['Lab and demo code for all 20 chapters', 'https://github.com/srinipusuluri/quantum_course_interactive/tree/main/code', 'GitHub'],
  ['Quantum tutor (reading site)', 'https://srinipusuluri.github.io/quantum_tutor/', 'GitHub Pages'],
];
const $ = (s, el = document) => el.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const driveView = (id) => `https://drive.google.com/file/d/${id}/view`;
const driveFolder = (id) => `https://drive.google.com/drive/folders/${id}`;
const drivePreview = (id) => `https://drive.google.com/file/d/${id}/preview`;
const link = (href, title, sub) => `<a class="asset" href="${esc(href)}" target="_blank" rel="noopener"><span><strong>${esc(title)}</strong><span>${esc(sub)}</span></span><span class="dl">↗</span></a>`;
const list = (items) => `<ul>${items.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>`;
let LECTURES = [];
let current = null;

function render(q = '') {
  const words = q.toLowerCase().split(/\s+/).filter(Boolean);
  const hits = LECTURES.filter((l) => words.every((w) => `${l.title} ${l.sectionTitle} ${l.description}`.toLowerCase().includes(w)));
  const sections = [...new Set(hits.map((l) => l.section))];
  $('#curriculumBody').innerHTML = sections.map((n) => {
    const items = hits.filter((l) => l.section === n);
    return `<div class="sec-block"><div class="sec-head"><span class="sec-num">Section ${n}</span><h3>${esc(items[0].sectionTitle)}</h3><span class="meta">${items.length} chapters</span></div>
      <div class="cards">${items.map((l) => `<button class="card" data-lec="${l.lec}">
        <div class="card-top"><span class="card-num">CH${String(l.lec).padStart(2, '0')}</span><span class="card-badges"><span class="badge video">video</span><span class="badge ppt">slides</span><span class="badge lab">lab</span></span></div>
        <h4>${esc(l.title)}</h4><p>${esc(l.description)}</p>
        <div class="card-foot"><span>${esc(l.duration)}</span><span class="go">open →</span></div></button>`).join('')}</div></div>`;
  }).join('');
  $('#resultCount').textContent = `${hits.length} of ${LECTURES.length} chapters`;
}

function notesHtml(n) {
  return `<div class="notes">
    <div><h5>What you'll learn</h5>${list(n.goals)}</div>
    ${n.ideas.map((x) => `<div><h5>${esc(x.heading)}</h5><p>${esc(x.text)}</p>${x.points.length ? `<p><strong>${esc(x.panel)}</strong></p>${list(x.points)}` : ''}</div>`).join('')}
    <div><h5>${esc(n.cardsTitle)}</h5><ul>${n.cards.map(([t, d]) => `<li><strong>${esc(t)}:</strong> ${esc(d)}</li>`).join('')}</ul></div>
    <div><h5>${esc(n.flowTitle)}</h5><ol class="flow">${n.flow.map((x) => `<li>${esc(x)}</li>`).join('')}</ol>${n.flowCaption ? `<p>${esc(n.flowCaption)}</p>` : ''}</div>
    <div><h5>${esc(n.example.heading)}</h5><p><em>${esc(n.example.question)}</em></p><ol>${n.example.steps.map((x) => `<li>${esc(x)}</li>`).join('')}</ol><p>${esc(n.example.result)}</p></div>
    <div><h5>Common pitfalls</h5>${list(n.pitfalls)}</div>
    <div><h5>Best practices</h5>${list(n.best)}</div>
    <div class="take"><h5>Remember this</h5><p>${esc(n.take)}</p></div></div>`;
}

function openLesson(lec) {
  const l = LECTURES.find((x) => x.lec === lec);
  if (!l) return;
  current = l;
  const d = l.drive;
  const codeUrl = `${REPO}/tree/main/code/${l.key}`;
  $('#viewerCrumbs').textContent = `Section ${l.section} · ${l.sectionTitle} · Chapter ${l.lec} of ${LECTURES.length}`;
  $('#viewerTitle').textContent = l.title;
  const tabs = [['slides', 'Slides'], ['notes', 'Notes'], ['lab', 'Lab'], ['files', 'Files']];
  $('#viewerMain').innerHTML = `
    <div class="video-shell"><iframe src="${drivePreview(d.video)}" title="${esc(l.title)} video" allow="autoplay; fullscreen" allowfullscreen></iframe></div>
    <div class="tabs" role="tablist">${tabs.map(([k, t], i) => `<button class="tab" role="tab" data-tab="${k}" aria-selected="${i === 0}">${t}</button>`).join('')}</div>
    <div class="tabpanel" data-panel="slides"><iframe class="slides-frame" src="${drivePreview(d.pptx)}" title="Slides" loading="lazy"></iframe></div>
    <div class="tabpanel" data-panel="notes" hidden>${notesHtml(l.notes)}</div>
    <div class="tabpanel" data-panel="lab" hidden>
      <div class="asset-list">${link(`${REPO}/blob/main/code/${l.key}/README.md`, 'Lab guide with exercises and expected output', 'GitHub')}</div>
      <div class="ts-bar"><button class="btn btn-ghost btn-sm" data-load="lab_starter">Starter</button><button class="btn btn-ghost btn-sm" data-load="lab_solution">Solution</button><button class="btn btn-ghost btn-sm" data-load="demo">Chapter demo</button><button class="btn btn-primary btn-sm" id="runBtn">▶ Run Python</button><span class="py-status" id="pyStatus"></span></div>
      <textarea class="ts-code" id="code" spellcheck="false" aria-label="Python code"></textarea>
      <pre class="ts-out" id="out">Output appears here.</pre></div>
    <div class="tabpanel" data-panel="files" hidden><div class="asset-list">
      ${link(driveView(d.pptx), 'Slide deck (.pptx)', 'Google Drive')}
      ${link(driveFolder(d.folder), 'Chapter folder: videos, scripts, workbook PDF, lab zip', 'Google Drive')}
      ${link(`${REPO}/blob/main/code/${l.key}/README.md`, 'Lab guide with exercises and expected output', 'GitHub')}
      ${link(codeUrl, 'Lab and demo code', 'GitHub')}
    </div></div>`;
  $('#viewerSide').innerHTML = `<h4>About this chapter</h4><p>${esc(l.description)}</p><p class="meta">Video ${esc(l.duration)} · Lab: 3 exercises · Python + NumPy</p>
    <div class="asset-list">${link(codeUrl, 'Lab code on GitHub', l.key)}${link(driveView(d.video), 'Video in Google Drive', 'Use if the player is blank')}</div>`;
  $('#viewerPrev').disabled = l.lec === 1;
  $('#viewerNext').disabled = l.lec === LECTURES.length;
  $('.viewer-body').scrollTop = 0;
  if (!$('#viewer').open) $('#viewer').showModal();
  loadCode(l, 'lab_starter');
}

async function loadCode(l, which) {
  const box = $('#code');
  try {
    const r = await fetch(`code/${l.key}/${l.key}_${which}.py`);
    if (!r.ok) throw new Error(r.status);
    box.value = await r.text();
  } catch (e) { box.value = `# Could not load the ${which.replace('lab_', '')} file (${e.message}).`; }
}

/* ---------- Python in a Web Worker (Pyodide) ---------- */
const WORKER_SRC = `
importScripts('${PYODIDE}pyodide.js');
let py = null;
self.onmessage = async (e) => {
  try {
    if (!py) { py = await loadPyodide({ indexURL: '${PYODIDE}' }); postMessage({ ready: true }); }
    py.setStdout({ batched: (s) => postMessage({ out: s }) });
    py.setStderr({ batched: (s) => postMessage({ out: s }) });
    await py.loadPackagesFromImports(e.data.code);  // NumPy loads on first use
    const ns = py.globals.get('dict')();
    ns.set('__name__', '__main__');
    await py.runPythonAsync(e.data.code, { globals: ns });
    ns.destroy();
  } catch (err) { postMessage({ out: String(err.message || err).trim() }); }
  postMessage({ done: true });
};`;
let worker = null, workerReady = false;
function getWorker() {
  if (!worker) {
    worker = new Worker(URL.createObjectURL(new Blob([WORKER_SRC], { type: 'text/javascript' })));
    workerReady = false;
  }
  return worker;
}

function runPython(code) {
  return new Promise((resolve) => {
    const w = getWorker();
    const lines = [];
    const limit = workerReady ? 30000 : 90000;  // first run also downloads Python and NumPy
    const finish = (extra) => { clearTimeout(timer); w.onmessage = null; resolve([...lines, ...extra].join('\n')); };
    const timer = setTimeout(() => { w.terminate(); worker = null; finish([`Stopped after ${limit / 1000} seconds.`]); }, limit);
    w.onmessage = (e) => {
      if (e.data.ready) { workerReady = true; const s = $('#pyStatus'); if (s) s.textContent = 'Python is ready'; }
      else if (e.data.out !== undefined) lines.push(e.data.out);
      else if (e.data.done) finish([]);
    };
    w.onerror = (e) => { w.terminate(); worker = null; finish([e.message || 'Python could not start.']); };
    w.postMessage({ code });
  });
}

async function run() {
  const out = $('#out'), btn = $('#runBtn');
  btn.disabled = true;
  out.textContent = workerReady ? 'Running…' : 'Loading Python and NumPy… (the first run takes a few seconds)';
  const result = await runPython($('#code').value);
  out.textContent = result || '(no output)';
  btn.disabled = false;
}

function closeLesson() { $('#viewerMain').innerHTML = ''; }  // also stops the video

async function boot() {
  const theme = (() => { try { return localStorage.getItem('quantumpath.theme'); } catch { return null; } })();
  if (theme) document.documentElement.dataset.theme = theme;
  $('#themeBtn').onclick = () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem('quantumpath.theme', next); } catch {}
  };
  $('#courseFiles').innerHTML = COURSE_FILES.map(([t, href, sub]) => link(href, t, sub)).join('');
  LECTURES = await (await fetch('data/lectures.json')).json();
  $('#readyNote').textContent = 'Watch, read the slides and notes, then do the lab.';
  render();
  $('#searchInput').oninput = (e) => render(e.target.value);
  $('#startBtn').onclick = () => openLesson(1);
  $('#viewerPrev').onclick = () => openLesson(current.lec - 1);
  $('#viewerNext').onclick = () => openLesson(current.lec + 1);
  $('#viewerClose').onclick = () => $('#viewer').close();
  $('#viewer').addEventListener('close', closeLesson);
  document.addEventListener('click', (e) => {
    const card = e.target.closest('.card[data-lec]');
    if (card) return openLesson(Number(card.dataset.lec));
    const tab = e.target.closest('.tab');
    if (tab) {
      document.querySelectorAll('.tab').forEach((t) => t.setAttribute('aria-selected', t === tab));
      document.querySelectorAll('.tabpanel').forEach((p) => { p.hidden = p.dataset.panel !== tab.dataset.tab; });
    }
    const load = e.target.closest('[data-load]');
    if (load) loadCode(current, load.dataset.load);
    if (e.target.closest('#runBtn')) run();
  });
}
boot();
