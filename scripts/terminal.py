"""Animated neofetch-style terminal card -> assets/terminal.svg"""
import html, os, sys

ART = [
    "   ______   ",
    "  / ____/   ",
    " / / __     ",
    "/ /_/ /     ",
    r"\____/      ",
    "            ",
    "  {  }  =>  ",
    " λ  Σ  ∇  ∫ ",
]
INFO = [
    ("gonza", "@github", None),
    ("-------------", "", None),
    ("Role", "Founding Engineer @ Dalatea (2025–now)", None),
    ("Prev", "AI Intern @ Accenture · Data Science Intern @ AVL", None),
    ("MSc", "Big Data · Comillas ICAI · GPA 9/10 · 2× Honors", None),
    ("BSc", "Mathematics + Computer Science · Univ. Valladolid", None),
    ("TFM", "Graph RAG for supply-chain analysis", None),
    ("TFG", "Maths: statistical learning for traffic signs", None),
    ("TFG", "CS: YOLOv7 traffic-sign detection · mAP 0.944", None),
    ("Stack", "Python · Rust · Go · TypeScript · Spark · Kafka", None),
    ("Focus", "LLM agents · RAG · data systems · game AIs", None),
    ("Langs", "ES · EN · FR · IT", None),
]
PALETTE = ["#f7768e", "#ff9e64", "#e0af68", "#9ece6a", "#73daca", "#7aa2f7", "#bb9af7", "#c0caf5"]

W, LH, TOP = 860, 22, 92
H = TOP + LH * len(INFO) + 70
FONT = "Consolas,'Fira Code','DejaVu Sans Mono',Menlo,monospace"
e = html.escape

parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
text{{font-family:{FONT};font-size:14px;white-space:pre}}
.l{{opacity:0;animation:show .01s linear forwards}}
@keyframes show{{to{{opacity:1}}}}
.type{{animation:type 1.1s steps(13) .3s both}}
@keyframes type{{from{{width:0}}to{{width:{13*8.2}px}}}}
.cur{{animation:blink 1s step-end infinite}}
@keyframes blink{{50%{{opacity:0}}}}
</style>
<defs><clipPath id="tc"><rect class="type" x="44" y="46" height="24" width="0"/></clipPath></defs>
<rect width="{W}" height="{H}" rx="12" fill="#0d1117" stroke="#30363d"/>
<rect width="{W}" height="34" rx="12" fill="#161b22"/><rect y="22" width="{W}" height="12" fill="#161b22"/>
<circle cx="22" cy="17" r="6" fill="#ff5f56"/><circle cx="42" cy="17" r="6" fill="#ffbd2e"/><circle cx="62" cy="17" r="6" fill="#27c93f"/>
<text x="{W//2}" y="22" text-anchor="middle" fill="#8b949e" font-size="13">gonza@dalatea: ~</text>
<text x="24" y="64" fill="#9ece6a">$</text>
<text x="44" y="64" fill="#c0caf5" clip-path="url(#tc)">neofetch --me</text>
''']
t0 = 1.6
for i, line in enumerate(ART):
    parts.append(f'<text class="l" style="animation-delay:{t0+i*0.06:.2f}s" x="28" y="{TOP+i*LH+8}" fill="#7aa2f7">{e(line)}</text>')
x = 210
for i, (k, v, _) in enumerate(INFO):
    d = t0 + 0.25 + i * 0.16
    y = TOP + i * LH
    if i == 0:
        body = f'<tspan fill="#7aa2f7" font-weight="bold">{e(k)}</tspan><tspan fill="#c0caf5">{e(v)}</tspan>'
    elif i == 1:
        body = f'<tspan fill="#3b4261">{e(k)}</tspan>'
    else:
        body = f'<tspan fill="#bb9af7" font-weight="bold">{e(k)}</tspan><tspan fill="#565f89">: </tspan><tspan fill="#a9b1d6">{e(v)}</tspan>'
    parts.append(f'<text class="l" style="animation-delay:{d:.2f}s" x="{x}" y="{y}">{body}</text>')
d = t0 + 0.25 + len(INFO) * 0.16
py = TOP + len(INFO) * LH
for j, c in enumerate(PALETTE):
    parts.append(f'<rect class="l" style="animation-delay:{d+j*0.05:.2f}s" x="{x+j*30}" y="{py-6}" width="28" height="14" fill="{c}"/>')
d += 0.6
parts.append(f'<g class="l" style="animation-delay:{d:.2f}s"><text x="24" y="{H-20}" fill="#9ece6a">$</text><rect class="cur" x="44" y="{H-33}" width="9" height="17" fill="#c0caf5"/></g>')
parts.append("</svg>")
out = sys.argv[1] if len(sys.argv) > 1 else "assets"
open(os.path.join(out, "terminal.svg"), "w", encoding="utf-8").write("\n".join(parts))
