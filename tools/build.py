#!/usr/bin/env python3
"""Builds COOKBOOK.md and docs/cookbook.html from docs/cookbook.json. Standard library only.
PDF: print docs/cookbook.html from Chrome (see --pdf). Run: python3 tools/build.py [--pdf]"""
import hashlib, html, json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[1]
O = pathlib.Path(sys.argv[sys.argv.index("--out")+1]) if "--out" in sys.argv else R  # --out DIR: build there, for the check
(O/"docs").mkdir(parents=True, exist_ok=True)
D = json.loads((R/"docs/cookbook.json").read_text(encoding="utf-8")); V = (R/"VERSION").read_text().strip(); P = D["pages"]
code = lambda c: D["prompt"] if c == "@prompt" else c
md = ["# Quoin cookbook", "", f"Eight pages, version {V}. Built from `docs/cookbook.json`.", ""]
for i, p in enumerate(P, 1):
    md += [f"## {i}. {p['title']}", "", f"*{p['part']}*", ""]
    for n, s in enumerate(p["steps"], 1):
        md.append(f"{n}. {s['t']}")
        if "c" in s: md += ["", "   ```", f"   {code(s['c'])}", "   ```", ""]
    md += ["", f"**You see:** {p['see']}", ""]
out = "\n".join(md)
while "\n\n\n" in out: out = out.replace("\n\n\n", "\n\n")
(O/"COOKBOOK.md").write_text(out, encoding="utf-8")
e = html.escape
CSS = """@page{size:11in 8.5in;margin:0}*{box-sizing:border-box;margin:0}body{font-family:"Atkinson Hyperlegible Next","Avenir Next","Segoe UI",Arial,sans-serif;color:#14201c;background:#fff}
section{width:11in;height:8.5in;padding:.6in .75in .5in;display:flex;flex-direction:column;page-break-after:always;border-top:9px solid #b5651d}section:last-child{page-break-after:auto}
.k{font-size:13pt;font-weight:700;color:#8a4a12}h1{font-size:31pt;line-height:1.1;margin:5px 0 22px}ol{list-style:none;padding:0;display:grid;gap:15px}
li{display:grid;grid-template-columns:44px 1fr;font-size:16pt;line-height:1.35}.n{font-weight:800;color:#8a4a12;font-size:20pt;line-height:1.1}
code{display:block;width:fit-content;margin-top:7px;font:600 14pt/1.35 "IBM Plex Mono",Menlo,Consolas,monospace;background:#eef2ef;border:1px solid #c9d1cc;border-radius:6px;padding:7px 13px}
.see{margin-top:auto;border-left:6px solid #2f7d5b;background:#edf5f0;padding:13px 18px;font-size:15pt;line-height:1.35}footer{display:flex;justify-content:space-between;margin-top:16px;font-size:10.5pt;color:#55615c}"""
body = "".join(f"""<section><p class="k">{e(p['part'])}</p><h1>{e(p['title'])}</h1><ol>{"".join(f'<li><span class="n">{n}</span><div>{e(s["t"])}{"<code>"+e(code(s["c"]))+"</code>" if "c" in s else ""}</div></li>' for n, s in enumerate(p["steps"], 1))}</ol><p class="see"><b>You see:</b> {e(p['see'])}</p><footer><span>Quoin cookbook {V} · github.com/frankbesch/quoin-starter</span><span>Page {i} of {len(P)}</span></footer></section>""" for i, p in enumerate(P, 1))
H = O/"docs/cookbook.html"; H.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Quoin cookbook {V}</title><style>{CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
if "--pdf" in sys.argv:
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={R/'docs/cookbook.pdf'}", H.as_uri()], check=True, capture_output=True)
    (R/"docs/cookbook.pdf.sha256").write_text("\n".join(hashlib.sha256((R/"docs"/f).read_bytes()).hexdigest() for f in ("cookbook.html", "cookbook.pdf"))+"\n")
print("built", V, len(P), "pages")
