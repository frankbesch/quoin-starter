#!/usr/bin/env python3
"""Checks for Quoin Starter. Exit 1 on any failure. Standard library only. Run: python3 tools/check.py"""
import hashlib, json, pathlib, re, subprocess, sys, tempfile
R = pathlib.Path(__file__).resolve().parents[1]; K = R/"kit"; bad = 0
def gate(n, ok, d=""):
    global bad; bad += not ok; print("PASS" if ok else "FAIL", n, d)
kit = sorted(p.relative_to(K).as_posix() for p in K.rglob("*") if p.is_file() and p.name != ".DS_Store")
WANT = sorted([".gitignore", ".claude/commands/brain.md", "AGENTS.md", "CLAUDE.md", "inbox/README.md", "history/.gitignore", "history/README.md"] + ["quoin/"+f for f in ("BRIEF.md", "DECISIONS.md", "HANDOFF.md", "LESSONS.md", "NEEDS-MY-YES.md", "RULEBOOK.md", "TEST.md", "ROADMAP.md", "VISUALS.md", "DATA.md", "recipes/README.md", "pages/README.md", "pages/page.html", "pages/show.html", "HANDOFF-OLD.md", "RETIRED.md", "MODELS.md", "EVALS.md", *("prompts/"+x+".md" for x in ("brain", "second", "models", "inbox", "status", "clean")), "prompts/import-history.md", "prompts/interview.md", "prompts/share.md", "prompts/think-first.md", "prompts/improve.md")])
gate("kit holds exactly the expected files", kit == WANT, sorted(set(kit) ^ set(WANT)))
t = {f: (K/f).read_text(encoding="utf-8") for f in kit}; inst = (R/"INSTALL.md").read_text(encoding="utf-8"); readme = (R/"README.md").read_text(encoding="utf-8")
miss = [f for f in kit if f.split("quoin/")[-1] not in inst]
gate("INSTALL.md names every kit file", not miss, miss)
refs = {m for f in kit for m in re.findall(r"`((?:quoin|history)/[\w./-]+\.md)`", t[f])} - {"quoin/START.md"}  # only some installs have it
gate("every file the kit points to exists", all((K/r).is_file() for r in refs), [r for r in refs if not (K/r).is_file()])
gate("the empty-template marker is in the rulebook and AGENTS.md", "[your name]" in t["quoin/RULEBOOK.md"] and "[your name]" in t["AGENTS.md"])
gate("pages/README.md gives the real escape for <", "\\u003c" in t["quoin/pages/README.md"] and "as `<`" not in t["quoin/pages/README.md"])
gate("AGENTS.md is under 60 lines and 8 KB", len(t["AGENTS.md"].splitlines()) < 60 and len(t["AGENTS.md"].encode()) < 8192, (len(t["AGENTS.md"].splitlines()), len(t["AGENTS.md"].encode())))
D = json.loads((R/"docs/cookbook.json").read_text(encoding="utf-8"))
gate("the install line is the same in README and cookbook", D["prompt"] in readme and D["prompt"] in (R/"COOKBOOK.md").read_text(encoding="utf-8"))
words = set(re.findall(r"^\| ([A-Za-z ]+?)(?::| \|)", t["AGENTS.md"], re.M)) - {"I say"}; used = {re.split(r":", s["c"])[0] for p in D["pages"] for s in p["steps"] if s.get("c", "").split(":")[0] in {"start", "brief", "check", "wrap", "lesson", "decision", "test", "import my history"}}
gate("every command in the cookbook is in AGENTS.md", used <= words and len(used) == 8, sorted(used - words))
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable, str(R/"tools/build.py"), "--out", d], check=True, capture_output=True); d = pathlib.Path(d)
    gate("COOKBOOK.md and cookbook.html are current", all((R/f).read_text(encoding="utf-8") == (d/f).read_text(encoding="utf-8") for f in ("COOKBOOK.md", "docs/cookbook.html")))
    subprocess.run([sys.executable, str(R/"tools/guide.py"), "--out", d], check=True, capture_output=True)
    gate("GUIDE.md, guide.html and cheat-sheet.html are current", all((R/f).read_text(encoding="utf-8") == (d/f).read_text(encoding="utf-8") for f in ("GUIDE.md", "docs/guide.html", "docs/cheat-sheet.html")))
V = (R/"VERSION").read_text(encoding="utf-8").strip()
gate("the version is the same in VERSION, AGENTS.md and both download lines", f"Quoin Starter {V} " in t["AGENTS.md"] and inst.count(f"v{V}") == 2)
H, P = R/"docs/cookbook.html", R/"docs/cookbook.pdf"
gate("cookbook.pdf carries a stamp of the current cookbook.html", (R/"docs/cookbook.pdf.sha256").read_text().split() == [hashlib.sha256(x.read_bytes()).hexdigest() for x in (H, P)], "run tools/build.py --pdf")
gw = {re.split(":", w)[0] for w in re.findall(r"^\| `([^`]+)` \|", (R/"GUIDE.md").read_text(encoding="utf-8"), re.M)}
gate("the guide lists exactly the words in AGENTS.md", gw == words, sorted(gw ^ words))
gate("CLAUDE.md loads files that exist", all((K/x[1:]).is_file() for x in t["CLAUDE.md"].split()))
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable, str(R/"tools/visuals.py"), "--out", d], check=True, capture_output=True)
    gate("the README diagrams are current", all(f.read_bytes() == (R/"docs/img"/f.name).read_bytes() for f in (pathlib.Path(d)/"docs/img").glob("*.svg")), "run tools/visuals.py")
pics = re.findall(r'(?:src|srcset|href)="([^"]+)"', readme) + [x for x in re.findall(r"\]\(([^)#]+)\)", readme) if "://" not in x]
gate("every README picture and file link exists", all((R/x).is_file() for x in pics), str([x for x in pics if not (R/x).is_file()]))
gate("every README picture has alt text", len(re.findall(r'<img alt="[^"]{20,}"', readme)) == readme.count("<img"))
gate("the cheat sheet picture matches the PDF", (R/"docs/img/cheat-sheet.png.sha256").read_text().strip() == hashlib.sha256((R/"docs/cheat-sheet.pdf").read_bytes()).hexdigest(), "draw docs/img/cheat-sheet.png again")
for n in ("guide", "cheat-sheet"): gate(n+".pdf carries a stamp of the current html", (R/f"docs/{n}.pdf.sha256").read_text().split() == [hashlib.sha256((R/f"docs/{n}{x}").read_bytes()).hexdigest() for x in (".html", ".pdf")], "run tools/guide.py --pdf")
import shutil
if shutil.which("pdftotext"):
    for n in ("guide", "cheat-sheet", "cookbook"):
        pages = subprocess.run(["pdftotext", "-layout", str(R/f"docs/{n}.pdf"), "-"], capture_output=True, text=True).stdout.split("\f")[:-1]
        gate(n+".pdf shows its footer on every page", pages and all("quoin-starter" in p.strip().splitlines()[-1] for p in pages))
sys.exit(bool(bad))
