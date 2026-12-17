#!/usr/bin/env python3
"""Builds docs/guide.html, docs/cheat-sheet.html and GUIDE.md from the data below. Standard library only.
Run: python3 tools/guide.py [--pdf]   (--pdf prints both with Chrome and stamps them)   --out DIR builds there, for the check"""
import hashlib, html, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[1]
O = pathlib.Path(sys.argv[sys.argv.index("--out")+1]) if "--out" in sys.argv else R
(O/"docs").mkdir(parents=True, exist_ok=True)
V = (R/"VERSION").read_text().strip(); e = html.escape
def rich(s): return re.sub(r"`([^`]+)`", r"<code>\1</code>", re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", e(s, quote=False)))

# group, what it is for, [(you type, what you get, file, kind)]
WORDS = [
 ("Remember", "Every session starts where the last one stopped.", [
  ("start", "Where you stopped, what is open, what is next. Five lines.", "HANDOFF.md"),
  ("wrap", "Saves today's decisions, open questions and next steps.", "HANDOFF.md"),
  ("decision: what we chose", "Saves a choice, with the reason and the date.", "DECISIONS.md"),
  ("import my history", "Finds what still matters in your old ChatGPT and Claude chats.", "prompts/import-history.md"),
  ("capture: your note", "Saves a thought now, unchanged, to sort later.", "prompts/inbox.md"),
  ("inbox", "Proposes a place for each thing you dropped. You pick.", "prompts/inbox.md")]),
 ("Plan", "You see the goal and the next step before the work starts.", [
  ("map", "The goal, items done out of total, and the next step.", "ROADMAP.md"),
  ("queue", "One page of everything open: what waits on you, what is next, what is late.", "pages/"),
  ("brief: your task", "Four lines before the work: goal, files, finish line, test.", "BRIEF.md")]),
 ("Build and check", "More than one role works on it, and one of them starts fresh.", [
  ("brain: your task", "Plans it, builds it in parts, then a fresh reviewer checks it.", "prompts/brain.md"),
  ("second: file or question", "A critique from another AI company, after your yes.", "prompts/second.md"),
  ("models", "Sets which model, and how much effort, for each job.", "MODELS.md"),
  ("check", "Runs the test for the work and shows you the result.", "AGENTS.md")]),
 ("Produce and share", "Work goes out short, clear and checked.", [
  ("show: your topic", "One page for a busy reader, sized for paper, a screen or a phone.", "VISUALS.md"),
  ("look: your brand", "Sets your name, color and font for every page.", "VISUALS.md"),
  ("share: your file", "A cleaned copy for you to check. It lists what it found; you say what stays.", "prompts/share.md")]),
 ("Think", "The AI helps you decide. It does not decide for you.", [
  ("think: your question", "Asks for your view first, then shows what you missed.", "prompts/think-first.md"),
  ("cards: your topic", "Open decisions on one page. Pick, or accept them all.", "pages/"),
  ("answers: paste or file", "Records your picks from that page in your decisions.", "DECISIONS.md")]),
 ("Improve", "Each week it fits your work a little better.", [
  ("lesson: the correction", "Saves a correction. When a lesson repeats, it proposes a rule.", "LESSONS.md"),
  ("recipe: a name", "Saves a task that went well as steps, then runs it by name.", "recipes/"),
  ("improve", "Once a week: proposes a rule, a cut, a recipe, a handover.", "prompts/improve.md"),
  ("test", "Shows if your files are being read. Add “: habits” to test five habits.", "TEST.md"),
  ("what are my Quoin rules", "Quotes your rulebook, and only that.", "RULEBOOK.md"),
  ("status", "One page: is the system healthy, what is in it, what is old.", "prompts/status.md"),
  ("clean", "Finds rules that repeat, disagree or no longer help.", "prompts/clean.md")]),
]
N = sum(len(g[2]) for g in WORDS)
def box(label, items, cls=""): return f'<div class="box {cls}"><h3>{e(label)}</h3><ul>' + "".join(f"<li>{rich(i)}</li>" for i in items) + "</ul></div>"
def steps(rows): return '<ol class="st">' + "".join(f'<li><span class="n">{n}</span><div>{rich(t)}{"<code class=big>"+e(c)+"</code>" if c else ""}</div></li>' for n, (t, c) in enumerate(rows, 1)) + "</ol>"
def see(t): return f'<p class="see"><b>You see:</b> {rich(t)}</p>'
def table(groups): return "".join(f'<table><caption><b>{e(g)}</b> {e(w)}</caption><tr><th>You type</th><th>What you get</th><th>Where it lives</th></tr>' + "".join(f'<tr><td><code>{e(a)}</code></td><td>{e(b)}</td><td class="f">{e(c)}</td></tr>' for a, b, c in rows) + "</table>" for g, w, rows in groups)

LOOP = '<div class="loop">' + '<i>→</i>'.join(f'<div><code>{w}</code><span>{t}</span></div>' for w, t in [("start", "see where you are"), ("brief:", "say what done means"), ("check", "prove the work"), ("share:", "clean it before it goes"), ("wrap", "save it for tomorrow")]) + '</div>'
PAGES = [
 ("Summary", "Quoin turns a chat that forgets into a system that learns your work",
  LOOP + '<div class="two">' + box("What you get", [
   "**Less repeating.** Your rules, decisions and next steps are in files that the app reads first.",
   "**Work you can send.** One-page views for busy readers, and cleaned copies for people outside.",
   "**Your judgment, sharper.** It asks what you think before it answers.",
   "**A system that improves.** Corrections become lessons, lessons become rules, good work becomes recipes."]) +
  box("What to know first", [
   "**It is a set of text files.** You own them, you can read every line, and they work in more than one AI app.",
   "**It asks; it does not enforce.** A rule is a request, and a model can miss it. You still read the work.",
   "**What the app reads goes to the AI company.** Quoin helps you choose what it reads. It does not keep data on your computer by itself."]) + "</div>" +
  f'<p class="see"><b>Start here:</b> type <code>start</code> in the morning and <code>wrap</code> at the end of the day. Add a few words each week. There are {N} in all.</p>'),
 ("Inventory, 1 of 3", "Remember and plan", table(WORDS[:2])),
 ("Inventory, 2 of 3", "Build, share, think", table(WORDS[2:5])),
 ("Inventory, 3 of 3", "Improve", table(WORDS[5:]) + '<div class="two tight">' + box("It works without a word, too", [
   "It asks for your yes before it sends, publishes, deletes or spends.", "It may ask what you think first, once in a session. Say “just answer” to skip it.",
   "Its rule for passwords, keys and bank numbers: stop, tell you, and save nothing."]) + box("It does not do this", [
   "It does not enforce a rule with software. You still read the work.", "It does not send, post, switch models or run on a schedule by itself.", "It does not read your email or calendar. Your AI app may, if you connect them."]) + "</div>"),
 ("Recipe", "Show a busy reader one page", '<div class="two pic"><div>' + steps([
   ("Name the topic and the reader.", "show: where the Acme project stands, for my two managers. Decision: approve the $9,000 test price by Friday"),
   ("Say where it will be read: page, screen, phone or ultra. A page is for print.", None),
   ("Open it from `output/`. A red line at the bottom means it is not ready: ask for fewer words.", None),
   ("Check each number against its source. Then ask for changes in plain words.", None),
   ("Set your look once. Every page uses it.", "look: Acme, #1f4e57, Avenir Next")]) +
   '<p class="note"><b>The visual grammar,</b> or how the page is built: the title is the message. One picture proves it. Three facts at most, each with a source. Green is done, yellow is due, red is late. End on the decision you need.</p></div><figure><img src="example-executive-page.png" alt="A one-page status view with four dated steps, three facts, a price table and the decision"><figcaption>Made in a test, from a request like step 1. The company is invented.</figcaption></figure></div>'),
 ("Recipe", "Answer ten open questions at once", steps([
   ("Ask for the open decisions on one page.", "cards: the open questions on Acme"),
   ("Open the page from `output/`. Pick on each card. Or press **Accept all recommendations**, then change the ones you do not like.", None),
   ("Press **Copy answers** and paste them into your AI app. Or press **Save answers** and name the file.", "answers: answers-acme.json, in my downloads")]) +
   '<p class="note"><b>One limit:</b> an answer on a card is never your yes to send, publish, delete or spend. It asks for those one at a time.</p>' +
   see("Each pick, with your note, in your decisions file. A card you left empty stays open.")),
 ("Recipe", "See all your open work on one page", steps([
   ("Ask for the queue, then open the page from `output/`.", "queue"),
   ("Read the top card first. It is your next action, by date. Late work has a red label.", None),
   ("Press a project name to see only that project.", None),
   ("Press **Copy to start** on a card, and paste it into your AI app.", None)]) +
   '<p class="note"><b>It is a copy</b> of your files at one moment. After you work, type <code>queue</code> again for a new page.</p>' +
   see("What waits on your yes, what is yours, what the AI can start, and who you are waiting on.")),
 ("Recipe", "Draw how something works", '<div class="loop">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [("Flow", "how it works"), ("Timeline", "what happens when"), ("Roles", "who does what")]) + '</div><div class="loop">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [("Compare", "what to choose"), ("Bars", "which is bigger"), ("Before and after", "what changed")]) + "</div>" + steps([
   ("Say the question, and it picks one of the six shapes. Or name the shape yourself.", "show: how an invoice gets paid, as roles, for a phone"),
   ("Read it once as the reader. Cut a step before you shrink anything.", None)]) +
   '<p class="note"><b>Need more kinds?</b> Two free tools by other people, both open source: <b>archify</b> (github.com/tt-a1i/archify) for systems and flows, and <b>diagram-design</b> (github.com/cathrynlavery/diagram-design) for charts and frameworks. Read their install steps first.</p>'),
 ("Recipe", "Give a big task to a team of roles", '<div class="loop">' + '<i>→</i>'.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [("Planner", "writes the parts and the checks"), ("Builders", "do one part each"), ("Reviewer", "starts fresh and looks for mistakes"), ("You", "decide")]) + "</div>" + steps([
   ("Once: set who does what. It asks about your apps, plans and limits, then proposes.", "models"),
   ("Give it a task with more than one part. Read the plan, then say go.", "brain: turn these notes into a proposal and a one-page summary"),
   ("In the Claude app you can also type:", "/brain your task")]) +
   '<p class="note"><b>It costs more.</b> More roles use more of your plan. For a small task, use <code>brief:</code> and <code>check</code>. You choose the model in your app; the file holds the advice.</p>'),
 ("Recipe", "Ask a second AI company before it matters", steps([
   ("Name the file, or ask the question.", "second: the Acme proposal in output"),
   ("Read what will go to the other company. Say yes, or take more out.", None),
   ("It runs the other app for you, if that app has its command-line tool installed and signed in. If not, you paste the request into the other app and bring back the answer.", None),
   ("You see each point with agree, disagree or not sure. You decide.", None)]) +
   '<p class="note"><b>A second company sees the text.</b> It asks you each time. Names and numbers that the other model does not need come out first.</p>'),
 ("Recipe", "Drop it now, sort it later", steps([
   ("A thought in the middle of other work? Save it and go on.", "capture: ask Lee for the sample files"),
   ("A file? Put it in the folder `inbox/`.", None),
   ("Once a day, sort. It proposes one place for each, and you pick.", "inbox")]) +
   see("A next action, a decision, a lesson, or nothing to keep. Sorted files go to `inbox/done/`. It deletes nothing.")),
 ("Recipe", "Share work without sharing too much", steps([
   ("Once: add names to watch for in `quoin/DATA.md`. The AI company sees that list in every session, so leave out a name it must not see.", None),
   ("Name the file and who will receive it.", "share: the Acme status page, for a friend at another company"),
   ("It lists each name, price, address and number. Say keep, remove or replace for each one.", None),
   ("Read the copy in `output/`. The original does not change. You send it yourself.", None)]) +
   '<p class="note"><b>Four kinds of data:</b> Open goes anywhere. Ours needs your yes to leave. Client goes only to that client, after your yes. Secret stays out: keep it where the app cannot open it.</p>' +
   see("A copy without the items you removed, and a list of what the check cannot see, such as text inside pictures. Read it before you send it.")),
 ("Recipe", "Keep a project on one map", steps([
   ("Start a project.", "map: Acme"), ("It asks for the goal and drafts the stages. Correct them, and give one check that proves the project is done.", None),
   ("Type `map` alone to see every project: what is done and what is next.", None),
   ("Before you hand over a step, write the brief. If the four lines are right, say go.", "brief: draft the plan for Acme")]) +
   see("Items done out of total, never a guessed percent. An item counts only when there is proof.")),
 ("Recipe", "Think first, then ask", '<div class="loop four">' + '<i>→</i>'.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [("Do", "You answer first, in one line."), ("Look back", "It shows what you had right and what you missed."), ("Find the rule", "You say the rule in your own words."), ("Try it again", "You name a place to use it this week.")]) + "</div>" + steps([
   ("Use it for a price, a choice, or a message that matters.", "think: should I price the second project higher than the first?"),
   ("Short on time? Say:", "just answer"),
   ("Good rule? Keep it.", "lesson: price on scope, not on the last price")]) +
   '<p class="note">The four steps follow the learning cycle of David Kolb. The aim is simple: use AI every day and keep your own judgment.</p>'),
 ("Recipe", "Make it a little better each week", steps([
   ("When it makes a mistake, correct it once, in writing.", "lesson: put a date on every status line"),
   ("When a task goes well, save it. Next time, type the same words to run it.", "recipe: weekly client status"),
   ("Once a week, ask for one improvement of each kind. Approve only what you want.", "improve"),
   ("If your AI app can run a task on a schedule, start with a recipe that only reads and drafts. Never schedule one that sends, deletes or spends.", None)]) +
   see("A correction, then a lesson, then a rule. A good task, then a recipe. Your copy starts to fit your work.")),
 ("Recipe", "Keep the system healthy", steps([
   ("Once a week, look at it on one page.", "status"),
   ("Once a month, or when the rulebook passes 40 lines, cut what no longer helps. It proposes; you pick.", "clean"),
   ("After a new model or a new rule, test five habits. Does it still ask first? Does it still refuse to save a password?", "test: habits")]) +
   '<p class="note"><b>Optional, from week 3:</b> memvet is a small free program that checks your files for dead links and broken entries. It runs on a Mac and on Linux. Get it from github.com/frankbesch/memvet.</p>'),
 ("Your first month", "Add one habit a week", '<table class="wk"><tr><th>Week</th><th>Type</th><th>You know it works when</th></tr>' + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
   ("1", "<code>start</code> <code>wrap</code> <code>lesson:</code>", "A new session knows where you stopped, and you did not explain it again."),
   ("2", "<code>map</code> <code>brief:</code> <code>check</code> <code>queue</code>", "One real project has a goal, a next step and proof for each item done."),
   ("3", "<code>show:</code> <code>share:</code> <code>second:</code>", "Someone read your one page and answered without a meeting."),
   ("4", "<code>brain:</code> <code>recipe:</code> <code>improve</code>", "One recipe runs by name, and one rule came from your own lesson.")]) + "</table>" +
   '<p class="note"><b>Keep it healthy:</b> type <code>test</code> once a week in a new session. Keep the rulebook under 40 lines. Back up the folder the way you back up other private work.</p>'),
]
CSS = """@page{size:11in 8.5in;margin:0}*{box-sizing:border-box;margin:0}body{font-family:"Atkinson Hyperlegible Next","Avenir Next","Segoe UI",Arial,sans-serif;color:#14201c;background:#fff;font-size:13pt;line-height:1.35}
section{width:11in;height:8.5in;padding:.5in .7in .4in;display:flex;flex-direction:column;gap:13px;page-break-after:always;border-top:9px solid #b5651d;overflow:hidden}section:last-child{page-break-after:auto}
.k{font-size:12.5pt;font-weight:700;color:#8a4a12}h1{font-size:27pt;line-height:1.1;margin:-8px 0 4px}h3{font-size:14pt;margin-bottom:6px}
code{font:600 .9em/1.35 "IBM Plex Mono",Menlo,Consolas,monospace;background:#eef2ef;border:1px solid #c9d1cc;border-radius:5px;padding:1px 6px}code.big{display:block;width:fit-content;margin-top:6px;padding:6px 12px;font-size:12.5pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px}.box{border:1px solid #c9d1cc;border-radius:8px;padding:13px 16px}.box ul{padding:0;list-style:none;display:grid;gap:8px}.tight .box{font-size:11.5pt;line-height:1.25;padding:8px 13px}.tight .box ul{gap:3px}.tight h3{margin-bottom:3px}
.loop{display:flex;align-items:stretch;gap:8px}.loop>div{flex:1;background:#edf5f0;border-radius:8px;padding:11px 12px;display:grid;gap:5px;align-content:start}.loop span{font-size:12pt}.loop code{width:fit-content;background:#fff}.loop i{align-self:center;font-style:normal;color:#8a4a12;font-weight:800}
table{width:100%;border-collapse:collapse;font-size:12.5pt}caption{text-align:left;padding-bottom:4px;font-size:13pt}caption b{color:#8a4a12;margin-right:6px}th{text-align:left;font-size:11pt;color:#55615c;border-bottom:2px solid #c9d1cc;padding:3px 8px 3px 0}td{border-bottom:1px solid #dfe5e1;padding:5px 8px 5px 0;vertical-align:top}td:first-child{width:2.6in}td.f{width:2in;font-size:11pt;color:#55615c}
.wk td{padding:13px 10px 13px 0;font-size:14pt}.wk td:first-child{width:.8in;font-size:18pt;color:#8a4a12}.wk td:nth-child(2){width:3.9in}
.st{list-style:none;padding:0;display:grid;gap:14px}.st li{display:grid;grid-template-columns:38px 1fr;font-size:14.5pt}.n{font-weight:800;color:#8a4a12;font-size:18pt;line-height:1.1}
.rc{gap:20px}.rc .st{gap:21px}.rc .st li{font-size:17pt;grid-template-columns:46px 1fr}.rc .n{font-size:22pt}.rc code.big{font-size:14.5pt;margin-top:8px}.rc .note,.rc .see{font-size:14.5pt;padding:15px 18px}.rc .loop{font-size:14pt}.rc .loop span{font-size:13pt}.rc .pic .st li{font-size:13.5pt;grid-template-columns:34px 1fr}.rc .pic .st{gap:13px}.rc .pic code.big{font-size:11.5pt}.rc .pic .note{font-size:12.5pt}
.pic{grid-template-columns:1.02fr 1fr}.pic .st li{font-size:13pt}.pic .st{gap:10px;margin-bottom:12px}.pic code.big{font-size:11pt}figure img{width:100%;border:1px solid #c9d1cc;border-radius:6px}figcaption{font-size:11pt;color:#55615c}
.note{border-left:6px solid #b5651d;background:#faf4ee;padding:11px 16px}.see{border-left:6px solid #2f7d5b;background:#edf5f0;padding:11px 16px}footer{margin-top:auto;display:flex;justify-content:space-between;font-size:10.5pt;color:#55615c}
.cs{display:grid;grid-template-columns:1fr 1fr;gap:6px 24px;align-items:start}.cs div{break-inside:avoid}.cs h3{color:#8a4a12;border-bottom:2px solid #c9d1cc;margin-bottom:5px}.cs p{display:grid;grid-template-columns:1.95in 1fr;gap:8px;font-size:10.4pt;line-height:1.15;padding:1px 0}.cs p code{width:fit-content;height:fit-content;font-size:8.8pt}.sheet{gap:7px;padding-top:.35in;padding-bottom:.3in}.sheet .see,.sheet .note{font-size:11.5pt;padding:7px 13px}.sheet h3{margin-bottom:3px}"""
def doc(t, body): return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{t} {V}</title><style>{CSS}</style></head><body>{body}</body></html>'
def sec(k, t, b, f): return f'<section class="{"rc" if k in ("Recipe", "Your first month") else "sheet" if k == "Cheat sheet" else ""}"><p class="k">{e(k)}</p><h1>{e(t)}</h1>{b}<footer><span>{f[0]}</span><span>{f[1]}</span></footer></section>'
src = "github.com/frankbesch/quoin-starter"
(O/"docs/guide.html").write_text(doc("Quoin guide", "".join(sec(k, t, b, (f"Quoin guide {V} · {src}", f"Page {i} of {len(PAGES)}")) for i, (k, t, b) in enumerate(PAGES, 1))), encoding="utf-8")
col = lambda gs: "<div>" + "".join(f'<h3 style="margin-top:{0 if i == 0 else 11}px">{e(g)}</h3>' + "".join(f"<p><code>{e(a)}</code><span>{e(b)}</span></p>" for a, b, _ in rows) for i, (g, _, rows) in enumerate(gs)) + "</div>"
cs = '<div class="cs">' + col([WORDS[0], WORDS[1], WORDS[2]]) + col([WORDS[3], WORDS[4], WORDS[5]]) + '</div><p class="see"><b>Every day:</b> <code>start</code> in the morning, <code>wrap</code> at the end. <b>Every week:</b> <code>improve</code>, then <code>test</code> in a new session. <b>To skip a question:</b> <code>just answer</code>.</p><p class="note"><b>Before anything goes out:</b> read it yourself. It asks for your yes to send, publish, delete or spend, but a rule is a request and a model can miss it. What the app reads goes to the AI company.</p>'
(O/"docs/cheat-sheet.html").write_text(doc("Quoin cheat sheet", sec("Cheat sheet", f"{N} things to type, and one to skip", cs, (f"Quoin cheat sheet {V} · {src}", "A word counts when it is your whole message, or has a colon after it"))), encoding="utf-8")
md = ["# Quoin guide", "", f"Version {V}. The full guide is [docs/guide.pdf](docs/guide.pdf). The one-page version is [docs/cheat-sheet.pdf](docs/cheat-sheet.pdf).", "", "## Everything you can type", ""]
for g, w, rows in WORDS: md += [f"### {g}", "", w, "", "| You type | What you get | Where it lives |", "|---|---|---|"] + [f"| `{a}` | {b} | `{c if c == 'AGENTS.md' else 'quoin/' + c}` |" for a, b, c in rows] + [""]
(O/"GUIDE.md").write_text("\n".join(md), encoding="utf-8")
if "--pdf" in sys.argv:
    for n in ("guide", "cheat-sheet"):
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={R/'docs'/(n+'.pdf')}", (R/"docs"/(n+".html")).as_uri()], check=True, capture_output=True)
        (R/"docs"/(n+".pdf.sha256")).write_text("\n".join(hashlib.sha256((R/"docs"/(n+x)).read_bytes()).hexdigest() for x in (".html", ".pdf"))+"\n")
print("built", V, len(PAGES), "pages,", N, "words")
