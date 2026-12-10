"""Build assets/stack.svg: grouped tech icons in one uniform grid.
Icons come from skillicons.dev (dark theme) or, when missing there, from simple-icons
drawn on the same rounded tile. Usage: python scripts/stack.py assets/stack.svg"""
import re, sys, urllib.request

GROUPS = [
    ("Languages", ["py", "ts", "js", "go", "rust", "java", "scala", "bash"]),
    ("AI · ML", ["pytorch", "tensorflow", "sklearn", "opencv", "si:huggingface:FFD21E", "si:streamlit:FF4B4B"]),
    ("Big Data", ["si:apachespark:E25A1C", "si:apachehadoop:66CCFF", "si:apachehive:FDEE21", "si:apachehbase:BE160C",
                  "kafka", "si:apachenifi:728E9B"]),
    ("Databases", ["postgres", "supabase", "mongodb", "si:neo4j:4581C3", "redis", "elasticsearch"]),
    ("Cloud · DevOps", ["docker", "terraform", "jenkins", "aws", "linux", "git"]),
    ("Dataviz", ["grafana", "custom:tableau", "custom:powerbi"]),
]
TILE, GAP, LABEL_W, ROW_GAP = 48, 10, 150, 14
BG = "#242938"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "stack-builder"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")

def skillicon(name):
    s = get(f"https://skillicons.dev/icons?i={name}&theme=dark")
    inner = re.search(r'<g transform="translate\(0, 0\)">\s*(<svg.*</svg>)\s*</g>', s, re.S).group(1)
    return inner

def simpleicon(slug, color):
    s = get(f"https://cdn.simpleicons.org/{slug}/{color}")
    d = re.search(r'<path d="([^"]+)"', s).group(1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
            f'<rect width="256" height="256" rx="60" fill="{BG}"/>'
            f'<g transform="translate(48 48) scale(6.6667)"><path fill="#{color}" d="{d}"/></g></svg>')

def custom(name):
    if name == "tableau":  # plus-sign constellation in Tableau's palette
        def plus(cx, cy, r, w, c):
            return (f'<rect x="{cx-w/2}" y="{cy-r}" width="{w}" height="{2*r}" fill="{c}"/>'
                    f'<rect x="{cx-r}" y="{cy-w/2}" width="{2*r}" height="{w}" fill="{c}"/>')
        body = (plus(128, 128, 44, 13, "#E8762D") + plus(128, 56, 22, 9, "#C72037") + plus(128, 200, 22, 9, "#5B6591")
                + plus(56, 128, 22, 9, "#59879B") + plus(200, 128, 22, 9, "#1F457E") + plus(76, 76, 15, 7, "#EB9129")
                + plus(180, 76, 15, 7, "#7099A6") + plus(76, 180, 15, 7, "#1F457E") + plus(180, 180, 15, 7, "#5C6692"))
    else:  # power bi: three rising bars
        body = ('<rect x="62" y="132" width="40" height="76" rx="10" fill="#F2C811"/>'
                '<rect x="108" y="92" width="40" height="116" rx="10" fill="#E8B10C"/>'
                '<rect x="154" y="48" width="40" height="160" rx="10" fill="#D59E06"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
            f'<rect width="256" height="256" rx="60" fill="{BG}"/>{body}</svg>')

def icon(spec):
    if spec.startswith("si:"):
        _, slug, color = spec.split(":"); return simpleicon(slug, color)
    if spec.startswith("custom:"):
        return custom(spec.split(":")[1])
    return skillicon(spec)

cols = max(len(g[1]) for g in GROUPS)
W = LABEL_W + cols * (TILE + GAP) - GAP + 4
H = len(GROUPS) * (TILE + ROW_GAP) - ROW_GAP + 4
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<style>.l{font:600 15px "Segoe UI",Ubuntu,Helvetica,sans-serif;fill:#7aa2f7}'
       '.t{animation:in .5s ease-out both}@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}</style>']
for r, (label, items) in enumerate(GROUPS):
    y = 2 + r * (TILE + ROW_GAP)
    out.append(f'<text class="l" x="2" y="{y + TILE/2 + 5}">{label}</text>')
    for c, spec in enumerate(items):
        x = LABEL_W + c * (TILE + GAP)
        svg = icon(spec)
        pre = f"i{r}{c}_"
        svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{pre}{m.group(1)}"', svg)
        svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pre}{m.group(1)})', svg)
        svg = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m.group(1)}"', svg)
        svg = svg.replace("<svg ", f'<svg x="{x}" y="{y}" ', 1)
        svg = re.sub(r'width="256" height="256"', f'width="{TILE}" height="{TILE}"', svg, count=1)
        out.append(f'<g class="t" style="animation-delay:{(r*0.08 + c*0.04):.2f}s">{svg}</g>')
out.append("</svg>")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out))
print("ok", W, H)
