#!/usr/bin/env python3
"""Draws the README diagrams, light and dark, as docs/img/*.svg. Standard library only.
Run: python3 tools/visuals.py   --out DIR writes there, for the check"""
import html, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]
O = (pathlib.Path(sys.argv[sys.argv.index("--out")+1]) if "--out" in sys.argv else R)/"docs/img"; O.mkdir(parents=True, exist_ok=True)
W = 760
T = {"light": dict(bg="#ffffff", edge="#c9d1cc", ink="#14201c", soft="#55615c", teal="#1f4e57", tealbg="#e9f1f2", green="#2f7d5b", greenbg="#edf5f0", warm="#8a4a12", warmbg="#faf4ee", on="#ffffff"),
     "dark": dict(bg="#14201c", edge="#3b4a44", ink="#eef2ef", soft="#b3beb8", teal="#8cc6d1", tealbg="#1b2f34", green="#85cfa9", greenbg="#1a3026", warm="#eab17c", warmbg="#33261a", on="#14201c")}
class P:
    def __init__(s, h, c): s.h, s.c, s.o = h, c, []
    def text(s, x, y, t, size=20, col="ink", w=400, a="start", mono=False):
        f = "ui-monospace, Menlo, Consolas, monospace" if mono else "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
        s.o.append(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size}" font-weight="{w}" fill="{s.c[col]}" text-anchor="{a}">{html.escape(t)}</text>')
    def box(s, x, y, w, h, fill="bg", line="edge", sw=2, r=12, dash=""):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{s.c[fill]}" stroke="{s.c[line]}" stroke-width="{sw}"{" stroke-dasharray=" + chr(34) + dash + chr(34) if dash else ""}/>')
    def arrow(s, pts, col="soft", both=False):
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        s.o.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{s.c[col]}" stroke-width="3" stroke-linejoin="round"/>')
        for (ax, ay), (bx, by) in [((x0, y0), (x1, y1))] + ([(pts[1], pts[0])] if both else []):
            dx, dy = (bx > ax) - (bx < ax), (by > ay) - (by < ay)
            s.o.append(f'<path d="M{bx+6*dx},{by+6*dy} l{-13*dx-8*dy},{-13*dy-8*dx} l{16*dy},{16*dx} z" fill="{s.c[col]}"/>')
    def num(s, x, y, n, col):
        s.o.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{s.c[col]}"/>'); s.text(x, y+7, str(n), 20, "on", 700, "middle")
    def title(s, t): s.text(30, 50, t, 27, "ink", 700)
    def svg(s, alt): return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {s.h}" width="{W}" height="{s.h}" role="img"><title>{html.escape(alt)}</title>'
        f'<rect x="1" y="1" width="{W-2}" height="{s.h-2}" rx="16" fill="{s.c["bg"]}" stroke="{s.c["edge"]}" stroke-width="2"/>' + "\n".join(s.o) + "</svg>\n")

def folder(p):
    p.title("Change the app. Keep the memory.")
    for i, (a, b) in enumerate([("Claude app", "today"), ("ChatGPT app", "tomorrow"), ("The next app", "some day")]):
        x = 30 + i*240; p.box(x, 80, 220, 74, "tealbg", "teal"); p.text(x+110, 112, a, 21, "teal", 700, "middle"); p.text(x+110, 138, b, 17, "soft", 400, "middle")
        p.arrow([(x+110, 168), (x+110, 206)], both=True)
    p.box(30, 218, 700, 196, "greenbg", "green", 3); p.text(52, 252, "One folder of text files, on your computer", 21, "green", 700)
    for i, (f, t) in enumerate([("RULEBOOK.md", "how you work"), ("HANDOFF.md", "where you stopped"), ("DECISIONS.md", "what you chose"), ("LESSONS.md", "what went wrong once")]):
        x, y = 52 + (i % 2)*332, 270 + (i//2)*66; p.box(x, y, 322, 56, "bg", "edge"); p.text(x+14, y+24, f, 17, "ink", 700, mono=True); p.text(x+14, y+46, t, 17, "soft")
def harness(p):
    p.title("A prompt is one task. The harness stays.")
    p.box(30, 76, 700, 300, "greenbg", "green", 3); p.text(52, 110, "Harness: in place for every prompt", 21, "green", 700)
    for x, y, a, b in [(52, 128, "Rules", "how to work"), (52, 244, "Memory", "what was decided"), (518, 128, "Checks", "what done means"), (518, 244, "Your yes", "what it asks first")]:
        p.box(x, y, 190, 108, "bg", "edge"); p.text(x+95, y+50, a, 22, "ink", 700, "middle"); p.text(x+95, y+78, b, 16, "soft", 400, "middle")
    p.box(272, 176, 216, 128, "warmbg", "warm", 3); p.text(380, 218, "Prompt", 24, "warm", 700, "middle"); p.text(380, 248, "“Draft the Acme", 18, "ink", 400, "middle"); p.text(380, 272, "proposal.”", 18, "ink", 400, "middle")
def day(p):
    p.title("Each day starts where the last one stopped")
    for i, (w, a, b) in enumerate([("start", "where you", "stopped"), ("brief:", "what done", "means"), ("check", "proof that", "it works"), ("wrap", "save it for", "next time")]):
        x = 30 + i*180; p.box(x, 80, 160, 124, "tealbg", "teal"); p.text(x+80, 118, w, 23, "teal", 700, "middle", True); p.text(x+80, 152, a, 18, "ink", 400, "middle"); p.text(x+80, 176, b, 18, "ink", 400, "middle")
        if i < 3: p.arrow([(x+161, 142), (x+172, 142)])
    p.box(190, 264, 380, 64, "greenbg", "green", 3); p.text(380, 303, "Your files remember", 22, "green", 700, "middle")
    p.arrow([(650, 208), (650, 296), (580, 296)], "green"); p.arrow([(188, 296), (110, 296), (110, 216)], "green")
def brain(p):
    p.title("The one who checks is not the one who built")
    for i, (a, b, c, col) in enumerate([("Planner", "splits the task", "into parts", "teal"), ("Builders", "make the parts,", "one each", "teal"), ("Reviewer", "starts fresh,", "looks for faults", "warm")]):
        x = 30 + i*240; p.box(x, 96, 220, 124, col+"bg", col, 3); p.num(x+28, 126, i+1, col); p.text(x+54, 134, a, 22, col, 700); p.text(x+110, 172, b, 18, "ink", 400, "middle"); p.text(x+110, 197, c, 18, "ink", 400, "middle")
        if i < 2: p.arrow([(x+221, 158), (x+232, 158)])
    p.arrow([(620, 224), (620, 262), (380, 262), (380, 232)], "warm"); p.text(500, 288, "faults go back to be fixed", 17, "warm", 400, "middle")
    p.box(30, 312, 700, 64, "greenbg", "green", 3); p.text(380, 351, "You approve the plan first, and read the result last", 21, "green", 700, "middle")
def yes(p):
    p.title("It asks before what you cannot take back")
    p.box(30, 78, 270, 250, "greenbg", "green", 3); p.text(165, 116, "Your AI app works", 21, "green", 700, "middle")
    for i, t in enumerate(["read your files", "draft", "build", "check"]): p.text(165, 160 + i*40, t, 20, "ink", 400, "middle")
    p.box(336, 78, 88, 250, "warmbg", "warm", 3); p.text(380, 196, "Your", 23, "warm", 700, "middle"); p.text(380, 226, "yes", 23, "warm", 700, "middle")
    p.arrow([(302, 203), (326, 203)]); p.arrow([(426, 203), (450, 203)])
    p.box(460, 78, 270, 250, "bg", "warm", 3); p.text(595, 116, "Then, one at a time", 21, "warm", 700, "middle")
    for i, t in enumerate(["send", "publish", "delete", "spend"]): p.text(595, 160 + i*40, t, 20, "ink", 400, "middle")
    p.text(380, 362, "A rule is a request. A model can miss it, so you still read the work.", 18, "soft", 400, "middle")

ALL = {"folder": (folder, 438, "Three AI apps read and write one folder of text files on your computer: rulebook, handoff, decisions and lessons."),
 "harness": (harness, 400, "A prompt, such as “Draft the Acme proposal”, sits inside the harness: rules, memory, checks and your yes."),
 "day": (day, 352, "Type start, brief, check and wrap. Wrap saves to your files, and the next start reads them."),
 "brain": (brain, 400, "A planner splits the task, builders make the parts, and a reviewer who starts fresh looks for faults. You approve the plan and read the result."),
 "yes": (yes, 386, "The app reads, drafts, builds and checks. It asks for your yes before it sends, publishes, deletes or spends. A rule is a request, and a model can miss it.")}
for n, (f, h, alt) in ALL.items():
    for mode, c in T.items(): p = P(h, c); f(p); (O/f"{n}-{mode}.svg").write_text(p.svg(alt), encoding="utf-8")
if __name__ == "__main__": print("drew", len(ALL), "diagrams, light and dark")
