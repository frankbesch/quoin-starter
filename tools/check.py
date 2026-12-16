#!/usr/bin/env python3
"""Checks for Quoin Starter. Exit 1 on any failure. Standard library only. Run: python3 tools/check.py"""
import json, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[1]; K = R/"kit"; bad = 0
def gate(n, ok, d=""):
    global bad; bad += not ok; print("PASS" if ok else "FAIL", n, d)
kit = sorted(p.relative_to(K).as_posix() for p in K.rglob("*") if p.is_file() and p.name != ".DS_Store")
WANT = sorted(["AGENTS.md", "CLAUDE.md", "history/.gitignore", "history/README.md"] + ["quoin/"+f for f in ("BRIEF.md", "DECISIONS.md", "HANDOFF.md", "LESSONS.md", "NEEDS-MY-YES.md", "RULEBOOK.md", "TEST.md", "prompts/import-history.md", "prompts/interview.md")])
gate("kit holds exactly the expected files", kit == WANT, sorted(set(kit) ^ set(WANT)))
t = {f: (K/f).read_text(encoding="utf-8") for f in kit}; inst = (R/"INSTALL.md").read_text(encoding="utf-8"); readme = (R/"README.md").read_text(encoding="utf-8")
miss = [f for f in kit if f.split("quoin/")[-1] not in inst]
gate("INSTALL.md names every kit file", not miss, miss)
refs = {m for f in kit for m in re.findall(r"`((?:quoin|history)/[\w./-]+\.md)`", t[f])}
gate("every file the kit points to exists", all((K/r).is_file() for r in refs), [r for r in refs if not (K/r).is_file()])
gate("the empty-template marker is in the rulebook and AGENTS.md", "[your name]" in t["quoin/RULEBOOK.md"] and "[your name]" in t["AGENTS.md"])
gate("AGENTS.md is under 50 lines", len(t["AGENTS.md"].splitlines()) < 50, len(t["AGENTS.md"].splitlines()))
D = json.loads((R/"docs/cookbook.json").read_text(encoding="utf-8"))
gate("the install line is the same in README and cookbook", D["prompt"] in readme and D["prompt"] in (R/"COOKBOOK.md").read_text(encoding="utf-8"))
words = set(re.findall(r"^\| ([a-z ]+?)(?::| \|)", t["AGENTS.md"], re.M)); used = {re.split(r":", s["c"])[0] for p in D["pages"] for s in p["steps"] if s.get("c", "").split(":")[0] in {"start", "brief", "check", "wrap", "lesson", "decision", "test", "import my history"}}
gate("every command in the cookbook is in AGENTS.md", used <= words and len(used) == 8, sorted(used - words))
before = (R/"COOKBOOK.md").read_text(encoding="utf-8"); subprocess.run([sys.executable, str(R/"tools/build.py")], check=True, capture_output=True)
gate("COOKBOOK.md is current", before == (R/"COOKBOOK.md").read_text(encoding="utf-8"))
sys.exit(bool(bad))
