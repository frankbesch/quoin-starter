#!/usr/bin/env node
// Presses every control on both kinds of page, in headless Chrome. Node built-ins only. Run: node tools/test_pages.mjs [--shots DIR] [--page FILE]
// --page FILE checks a finished cards page: it loads, every option can be picked, accept all works, the saved file matches.
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { pathToFileURL, fileURLToPath } from 'node:url';
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), arg = n => { const i = process.argv.indexOf(n); return i < 0 ? null : process.argv[i + 1]; };
const T = fs.mkdtempSync(path.join(os.tmpdir(), 'quoin-pages-')), shots = arg('--shots'), SRC = fs.readFileSync(path.join(R, 'kit/quoin/pages/page.html'), 'utf8');
const make = (name, data) => { const f = path.join(T, name); fs.writeFileSync(f, SRC.replace(/(<script type="application\/json" id="data">)[\s\S]*?(<\/script>)/, (_, a, b) => a + JSON.stringify(data).replace(/</g, '\\u003c') + b)); return pathToFileURL(f).href; };
const CH = process.env.CHROME || (process.platform === 'darwin' ? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' : 'google-chrome');
const ch = spawn(CH, ['--headless=new', '--remote-debugging-port=0', '--no-first-run', '--user-data-dir=' + path.join(T, 'profile'), 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const wsurl = await new Promise((ok, no) => { let b = ''; ch.stderr.on('data', d => { b += d; const m = b.match(/ws:\/\/\S+/); if (m) ok(m[0]); }); ch.on('exit', () => no(new Error('Chrome did not start'))); });
const ws = new WebSocket(wsurl); await new Promise(r => ws.addEventListener('open', r)); let id = 0; const wait = new Map(), errs = [], net = [];
ws.addEventListener('message', m => { const d = JSON.parse(m.data); if (d.id) { const [ok, no] = wait.get(d.id); wait.delete(d.id); d.error ? no(new Error(d.error.message)) : ok(d.result); } else if (d.method === 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.text); else if (d.method === 'Network.requestWillBeSent') net.push(d.params.request.url); });
const send = (method, params = {}, sessionId) => new Promise((ok, no) => { wait.set(++id, [ok, no]); ws.send(JSON.stringify({ id, method, params, sessionId })); });
const { targetId } = await send('Target.createTarget', { url: 'about:blank' }), { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true }), S = (m, p) => send(m, p, sessionId);
const down = path.join(T, 'down'); fs.mkdirSync(down); await send('Browser.setDownloadBehavior', { behavior: 'allow', downloadPath: down });
await S('Runtime.enable'); await S('Page.enable'); await S('Network.enable'); const sleep = ms => new Promise(r => setTimeout(r, ms));
const js = async x => { const r = await S('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true, userGesture: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
const go = async u => { await S('Page.navigate', { url: u }); await sleep(350); await js(`window.__c = []; navigator.clipboard.writeText = async t => { if (window.__block) throw 0; __c.push(t); }; 1`); };
const size = (w, h, dark) => Promise.all([S('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 600 }), S('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: dark ? 'dark' : 'light' }] })]);
const shot = async n => { if (shots) { const r = await S('Page.captureScreenshot', { format: 'png' }); fs.mkdirSync(shots, { recursive: true }); fs.writeFileSync(path.join(shots, n + '.png'), Buffer.from(r.data, 'base64')); } };
let bad = 0; const gate = (n, ok, d = '') => { bad += !ok; console.log(ok ? 'PASS' : 'FAIL', n, ok ? '' : d); }, click = s => js(`document.querySelector(${JSON.stringify(s)}).click()`), text = s => js(`document.querySelector(${JSON.stringify(s)})?.textContent`);
const saved = async () => { for (let i = 0; i < 30; i++) { const f = fs.readdirSync(down).find(x => x.endsWith('.json')); if (f) { const o = JSON.parse(fs.readFileSync(path.join(down, f))); fs.rmSync(path.join(down, f)); return [f, o]; } await sleep(100); } return [null, null]; };
try {
  await size(1200, 850, false); const own = arg('--page');
  if (own) {
    await go(pathToFileURL(path.resolve(own)).href); const D = await js(`JSON.parse(document.getElementById('data').textContent)`);
    gate('the page builds', await js(`document.querySelectorAll('section.card').length`) === D.cards.length);
    await js(`localStorage.clear()`); await go(pathToFileURL(path.resolve(own)).href); let ok = true;
    for (const c of D.cards) for (const o of c.options) { await js(`[...document.getElementsByName('q-${c.code}')].find(i => i.value === '${o.key}').click()`); ok &&= await js(`[...document.getElementsByName('q-${c.code}')].find(i => i.value === '${o.key}').checked`); }
    gate('every option can be picked', ok); await click('#clear'); await click('#clear'); await click('#accept'); await click('#save'); const [, o] = await saved();
    const want = D.cards.filter(c => c.options.some(x => x.pick)); gate('accept all, then save, gives each recommendation', o && o.answers.length === want.length && o.answers.every(a => a.pick.join() === a.recommended.join()), JSON.stringify(o));
    await click('#copy'); gate('copy holds every code', (await js(`__c.at(-1)`)) && D.cards.every(c => 1) && await js(`JSON.parse(document.getElementById('data').textContent).cards.every(c => __c.at(-1).includes(c.code + ' '))`));
    await js(`localStorage.clear()`);
  } else {
    const opt = (k, p) => ({ key: k, label: 'Choice ' + k, detail: 'Detail ' + k, pick: p }), evil = '<img src=x onerror="window.__evil=1"></script><b>x';
    const cards = make('cards.html', { kind: 'cards', page: 'test page/1', title: evil, lead: 'Lead', built: '2027-01-15 09:00', look: { name: 'Acme', main: '#7a1f5c' }, cards: [
      { code: 'A1', title: 'One', why: 'Why', source: 'HANDOFF.md', options: [opt('a', true), opt('b')], links: [{ label: 'bad link', href: 'javascript:window.__evil=1' }, { label: 'good link', href: 'https://example.com/' }] },
      { code: 'A2', title: 'Two', why: 'Why', multi: true, options: [opt('a', true), opt('b', true), opt('c')] }, { code: 'A3', title: 'No recommendation', why: 'Why', options: [opt('a'), opt('b')] }] });
    await go(cards); const pick = (c, k) => js(`[...document.getElementsByName('q-${c}')].find(i => i.value === '${k}').click()`), picks = c => js(`[...document.getElementsByName('q-${c}')].filter(i => i.checked).map(i => i.value).join('+')`);
    gate('a title is text, never code', await js(`!window.__evil && document.querySelector('h1').textContent`) === evil); gate('a javascript link is not a link; a web link is', await js(`[...document.querySelectorAll('#app a')].map(a => a.href).join()`) === 'https://example.com/');
    gate('the owner color is used', await js(`getComputedStyle(document.documentElement).getPropertyValue('--main').trim()`) === '#7a1f5c'); await shot('cards-light');
    await pick('A1', 'b'); await js(`{ const n = document.querySelector('#card-A1 textarea'); n.value = 'my note'; n.dispatchEvent(new Event('input')); }`); await click('#accept');
    gate('accept all keeps my pick, fills the rest, leaves a card without a recommendation', [await picks('A1'), await picks('A2'), await picks('A3')].join('|') === 'b|a+b|'); gate('the count is right', await text('#count') === '2 of 3 answered');
    await pick('A2', 'b'); gate('a second press removes one of several picks', await picks('A2') === 'a'); await pick('A2', 'b');
    await click('#save'); const [f, o] = await saved(); gate('the saved file has a safe name', f === 'answers-test-page-1.json', f);
    gate('the saved file holds picks, notes and the open card', o && o.kind === 'quoin-answers' && o.answers.map(a => a.code + a.pick.join('+')).join() === 'A1b,A2a+b' && o.answers[0].note === 'my note' && o.open.map(a => a.code).join() === 'A3', JSON.stringify(o));
    await click('#copy'); const c = await js(`__c.at(-1)`); gate('the copied text holds the same', /^answers: test page\/1/.test(c) && c.includes('A1 b') && c.includes('Note: my note') && c.includes('A2 a+b') && c.includes('A3 no answer'), c);
    await js(`window.__block = 1; document.execCommand = () => false; 1`); await click('#copy'); await sleep(50); gate('if copy is blocked, the text is shown and selected', await js(`document.getElementById('manual')?.value.startsWith('answers:') && getSelection() != null`));
    await go(cards); gate('picks and notes are still there after a reload', await picks('A1') === 'b' && await js(`document.querySelector('#card-A1 textarea').value`) === 'my note');
    await click('#clear'); gate('clear asks first', await picks('A1') === 'b' && await text('#clear') === 'Clear everything?'); await click('#clear'); gate('the second press clears', await picks('A1') === '' && await text('#count') === '0 of 3 answered');
    await size(375, 800, true); await go(cards); gate('cards fit a phone', await js(`document.documentElement.scrollWidth <= innerWidth`)); gate('a color that is too dark for dark mode is not used', await js(`getComputedStyle(document.documentElement).getPropertyValue('--main').trim()`) === '#8fd0d8'); await shot('cards-phone-dark');
    await size(1200, 850, false); const it = (code, state, due, project = 'P1', more = {}) => ({ code, title: 'Item ' + code, project, state, due, source: 'HANDOFF.md', ...more });
    const q = make('queue.html', { kind: 'queue', page: 'queue', title: 'What needs me', lead: 'From HANDOFF.md', built: '2027-01-15 09:00', look: {}, items: [it('Q1', 'me', ''), it('Q2', 'yes', '2027-01-16'), it('Q3', 'me', '2027-01-14', 'P2'), it('Q4', 'agent', '2027-01-13'), it('Q5', 'waiting', '2027-01-15', 'P2', { waits: 'Dana' }), it('Q6', 'done', '2027-01-01'), it('Q7', 'odd', '')], projects: [{ name: 'P1', done: 2, total: 5, next: 'Draft' }, { name: 'P2', done: 9, total: 3 }] });
    await go(q + '?today=2027-01-15'); gate('the next action is the earliest one that is mine', await js(`document.querySelector('.next').dataset.code`) === 'Q3');
    gate('late and due today are marked, done is not late', await js(`[...document.querySelectorAll('[data-code]')].filter(x => x.querySelector('.tag')).map(x => x.dataset.code + x.querySelector('.tag').textContent).sort().join()`) === 'Q3Late,Q4Late,Q5Due today'); gate('the count is right on the queue', await text('#count') === '6 open · 2 late');
    gate('each item appears once, an unknown state too', await js(`[...document.querySelectorAll('[data-code]')].map(x => x.dataset.code).sort().join()`) === 'Q1,Q2,Q3,Q4,Q5,Q6,Q7' && (await js(`document.body.innerText`)).includes('Not sorted')); gate('a bad count is not shown as progress', (await js(`document.body.innerText`)).includes('2 of 5 done') && !(await js(`document.body.innerText`)).includes('9 of 3'));
    gate('a page from today has no age warning', !(await js(`!!document.getElementById('old')`))); await shot('queue-light');
    for (const [n, want] of [['P2', 'Q3,Q5'], ['P1', 'Q1,Q2,Q4,Q6,Q7'], ['All projects', 'Q1,Q2,Q3,Q4,Q5,Q6,Q7']]) { await js(`[...document.querySelectorAll('.row button')].find(b => b.textContent === '${n}').click()`); gate('the filter shows ' + n, await js(`[...document.querySelectorAll('[data-code]')].map(x => x.dataset.code).sort().join()`) === want); }
    const n = await js(`(async () => { for (const b of document.querySelectorAll('[data-code] button')) { b.click(); await 0; } return document.querySelectorAll('[data-code] button').length; })()`); gate('every copy button copies its own item', n === 6 && (await js(`__c.map(x => x.match(/Q\\d/)[0]).sort().join()`)) === 'Q1,Q2,Q3,Q4,Q5,Q7' && (await js(`__c.find(x => x.includes('Q2'))`)).startsWith('Show me what needs my yes'));
    await js(`window.__p = 0; window.print = () => { __p++; }; 1`); await click('#print'); gate('print works', await js(`__p`) === 1);
    await go(q + '?today=2027-01-18'); gate('an old page says so', await js(`!!document.getElementById('old')`)); await size(375, 800, true); await go(q + '?today=2027-01-15'); gate('the queue fits a phone', await js(`document.documentElement.scrollWidth <= innerWidth`)); await shot('queue-phone-dark');
    await go(make('dup.html', { kind: 'cards', cards: [{ code: 'A', options: [] }, { code: 'A', options: [] }] })); gate('two cards with one code give a clear message', (await js(`document.body.innerText`)).includes('needs its own code'));
    await go(make('kind.html', { kind: 'other' })); gate('an unknown kind gives a clear message', (await js(`document.body.innerText`)).includes('could not be built'));
    const raw = path.join(T, 'raw.html'); fs.writeFileSync(raw, SRC); await go(pathToFileURL(raw).href); gate('the kit example opens', await js(`document.querySelectorAll('section.card').length`) === 2);
  }
  gate('no script errors', !errs.length, errs.join()); gate('nothing is loaded from the internet', !net.some(u => /^https?:/.test(u)), net.join());
} finally { ch.kill(); await new Promise(r => ch.on('exit', r)); fs.rmSync(T, { recursive: true, force: true, maxRetries: 5 }); }
process.exit(bad ? 1 : 0);
