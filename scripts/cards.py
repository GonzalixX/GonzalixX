import sys, textwrap, html, os
out = sys.argv[1]
cards = [
 ("toguz-engine","Gumbel AlphaZero engine for Toguz Korgool: Rust core, self-play training, tablebases, online bot.","Rust","#dea584"),
 ("GonzaGo","Two-player Go: one Go codebase to WebAssembly + desktop, peer-to-peer over WebRTC. Live demo.","Go","#00ADD8"),
 ("img2sgf","Computer vision: Go board screenshots to SGF game records with OpenCV, robust to scaling and JPEG noise.","Python","#3572A5"),
 ("drobo-fs-sshfs","A 2010 NAS revived after its maker's bankruptcy: SSH-encrypted Z: drive for a studio.","PowerShell","#5391FE"),
 ("hackathon-no2-forecasting","Hourly NO2 forecasting for Madrid: XGBoost, SARIMA and LSTMs. ICAI hackathon.","Jupyter","#DA5B0B"),
 ("canonistia-cnn","Real-estate room classifier: 8 backbones compared, 94.9% val accuracy, Streamlit app.","PyTorch","#EE4C2C"),
 ("Arkanoid","Bloock Crusher: brick breaker in Java Swing with 9 world-wonder levels and colorblind modes.","Java","#b07219"),
]
for i,(name,desc,lang,color) in enumerate(cards):
    lines = textwrap.wrap(desc, 52)[:2]
    t = "".join(f'<tspan x="22" dy="{0 if j==0 else 18}">{html.escape(l)}</tspan>' for j,l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="130" viewBox="0 0 400 130">
<style>
.c{{animation:in .8s ease-out {i*0.12:.2f}s both}}
@keyframes in{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.g{{animation:pulse 3s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
</style>
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7aa2f7"/><stop offset="1" stop-color="#bb9af7"/></linearGradient></defs>
<g class="c">
<rect x="1" y="1" width="398" height="128" rx="10" fill="#1a1b27" stroke="#2a2e45"/>
<rect class="g" x="1" y="1" width="398" height="128" rx="10" fill="none" stroke="url(#b)" stroke-width="1.2"/>
<text x="22" y="36" font-family="Segoe UI,Ubuntu,sans-serif" font-size="17" font-weight="600" fill="#7aa2f7">{html.escape(name)}</text>
<text y="64" font-family="Segoe UI,Ubuntu,sans-serif" font-size="13" fill="#a9b1d6">{t}</text>
<circle cx="28" cy="108" r="6" fill="{color}"/>
<text x="40" y="112" font-family="Segoe UI,Ubuntu,sans-serif" font-size="12" fill="#c0caf5">{lang}</text>
</g></svg>'''
    open(os.path.join(out, f"{name}.svg"), "w", encoding="utf-8").write(svg)
