"""Page builder for Shruti's portfolio. Pure HTML/CSS (no scripts), so it works inside st.html.
Animated graphics are SVGs embedded as data-URI images (CSS animation runs inside <img>)."""
import base64, random, pathlib
import windsor_ig

GITHUB = "https://github.com/shrutibharat01"
LINKEDIN = "https://www.linkedin.com/in/shrutibharat0105"
EMAIL = "bharatshruti02@gmail.com"
INSTAGRAM = "https://www.instagram.com/techwithshruti01/"
IG_HANDLE = "@techwithshruti01"
# Live numbers pulled from Instagram via Windsor.ai on 18 Dec 2026. Update them (or re-pull) when you like.
IG_FOLLOWERS = "11,857"
IG_POSTS = "68"
IG_TOPICS = ["Data Engineering", "Databricks", "PySpark and Spark", "Real projects", "AI and data", "Career and certification", "Roadmaps and resources"]
IG_ALT = ["The only Data Engineering roadmap you need", "If I had to become a Data Engineer again in 2026",
          "The free resources I wish someone shared", "Come with me to the Databricks Data + AI World Tour",
          "Databricks Data + AI World Tour hall", "Data Engineer journey: a day in my life",
          "Data Engineer upskilling journey", "Your company is running 2 migrations at once",
          "People think data engineers just write SQL"]

HERE = pathlib.Path(__file__).parent
def photo(name: str) -> str:
    return "data:image/jpeg;base64," + base64.b64encode((HERE / "assets" / name).read_bytes()).decode()


PHOTO = photo("hero.jpg")


def uri(svg: str) -> str:
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# ---------------------------------------------------------------- svg visuals
SVG_CSS = """<style>
text{font-family:Inter,system-ui,Segoe UI,Roboto,sans-serif;fill:#FFFFFF;font-size:13px;font-weight:600}
.m{fill:#B8B8BE;font-size:11px;font-weight:500;letter-spacing:1.2px}
.g{fill:#F5B800}.o{fill:#FF3621}
.box{fill:#17171a;stroke:#34343a;stroke-width:1.2}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""


def svg(body: str, h: int = 320, w: int = 520) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{SVG_CSS}'
            f'<rect width="{w}" height="{h}" rx="18" fill="#101012"/>{body}</svg>')


def vis_migration() -> str:
    b = """<style>
.pkg{fill:#8e8e96;offset-path:path('M24 82 H496');animation:tr 5.5s linear infinite}
.pkg.b{animation-delay:-2.7s}
.pkf{fill:#F5B800;offset-path:path('M24 172 H496');animation:tr 1.7s linear infinite}
.pkf.b{animation-delay:-.57s}.pkf.c{animation-delay:-1.13s}
@keyframes tr{0%{offset-distance:0%;opacity:0}8%{opacity:1}92%{opacity:1}100%{offset-distance:100%;opacity:0}}
.p1{animation:pl 4.8s ease-in-out infinite}.p2{animation:pl 4.8s ease-in-out 1.2s infinite}
.p3{animation:pl 4.8s ease-in-out 2.4s infinite}.p4{animation:pl 4.8s ease-in-out 3.6s infinite}
@keyframes pl{0%,100%{fill:#17171a}50%{fill:#3a2d10}}
.bar{transform-box:fill-box;transform-origin:left center;animation:gr 6s ease-in-out infinite}
@keyframes gr{0%{transform:scaleX(0)}35%,88%{transform:scaleX(.25)}100%{transform:scaleX(0)}}
.lab{animation:fd 6s ease-in-out infinite}
@keyframes fd{0%,30%{opacity:0}40%,88%{opacity:1}100%{opacity:0}}
</style>
<text class="m" x="24" y="30">BEFORE · AWS EMR + PARQUET</text>
<rect class="box" x="24" y="42" width="104" height="36" rx="9"/><text x="76" y="65" text-anchor="middle">Sources</text>
<rect class="box" x="208" y="42" width="104" height="36" rx="9"/><text x="260" y="65" text-anchor="middle">S3 Parquet</text>
<rect class="box" x="392" y="42" width="104" height="36" rx="9"/><text x="444" y="65" text-anchor="middle">Spark on EMR</text>
<path d="M128 60H208M312 60H392" stroke="#4a4a52" stroke-width="1.4" stroke-dasharray="4 5"/>
<circle class="pkg" r="5"/><circle class="pkg b" r="5"/>
<text class="m" x="24" y="120" style="fill:#FF3621">AFTER · DATABRICKS DELTA LAKE</text>
<rect class="box p1" x="24" y="132" width="104" height="36" rx="9" style="stroke:#6e6e76"/><text x="76" y="155" text-anchor="middle">Sources</text>
<rect class="box p2" x="148" y="132" width="104" height="36" rx="9" style="stroke:#E8A598"/><text x="200" y="155" text-anchor="middle">Bronze</text>
<rect class="box p3" x="272" y="132" width="104" height="36" rx="9" style="stroke:#d6d6da"/><text x="324" y="155" text-anchor="middle">Silver</text>
<rect class="box p4" x="396" y="132" width="100" height="36" rx="9" style="stroke:#F5B800"/><text x="446" y="155" text-anchor="middle">Gold</text>
<path d="M128 150H148M252 150H272M376 150H396" stroke="#F5B800" stroke-width="1.6"/>
<circle class="pkf" r="5"/><circle class="pkf b" r="5"/><circle class="pkf c" r="5"/>
<text class="m" x="24" y="214">PROCESSING TIME, KEY WORKLOAD</text>
<rect x="24" y="226" width="472" height="16" rx="8" fill="#34343a"/><text x="32" y="238" style="font-size:10px;fill:#e6e6ea">before</text>
<rect class="bar g" x="24" y="256" width="472" height="16" rx="8"/>
<text x="32" y="268" style="font-size:10px;fill:#111">after</text>
<text class="lab" x="160" y="269" style="fill:#F5B800;font-size:13px">≈ 75% less</text>
"""
    return svg(b, 296)


def vis_steel() -> str:
    rnd = random.Random(7)
    pts = []
    for i in range(54):
        x = rnd.gauss(250, 62)
        y = rnd.gauss(142, 34)
        x = min(max(x, 40), 480); y = min(max(y, 60), 232)
        pts.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="3.4" style="animation-delay:-{rnd.random()*4:.1f}s"/>')
    outl = [(70, 82), (452, 96), (432, 222), (92, 218)]
    out = "".join(
        f'<g><circle cx="{x}" cy="{y}" r="4.5" class="o"/><circle class="ring" cx="{x}" cy="{y}" r="6" style="animation-delay:-{i*.6}s"/></g>'
        for i, (x, y) in enumerate(outl))
    b = f"""<style>
.tw{{fill:#e6e6ea;opacity:.55;animation:tw 4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:.8}}}}
.ring{{fill:none;stroke:#FF3621;stroke-width:1.6;transform-box:fill-box;transform-origin:center;animation:rg 2.4s ease-out infinite}}
@keyframes rg{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(4);opacity:0}}}}
.scan{{animation:sc 5s linear infinite}}
@keyframes sc{{0%{{transform:translateX(0)}}100%{{transform:translateX(460px)}}}}
.arrow{{stroke:#F5B800;stroke-width:1.5;stroke-dasharray:4 6;animation:dsh 1.2s linear infinite}}
@keyframes dsh{{to{{stroke-dashoffset:-20}}}}
</style>
<text class="m" x="24" y="30">ISOLATION FOREST · ANOMALY SCORING</text>
<rect x="24" y="44" width="472" height="204" rx="12" fill="#131316" stroke="#2a2a2f"/>
{"".join(pts)}{out}
<g class="scan"><rect x="24" y="44" width="2" height="204" class="g" opacity=".9"/><rect x="24" y="44" width="30" height="204" fill="url(#sg)" opacity=".5"/></g>
<defs><linearGradient id="sg" x1="1" x2="0"><stop offset="0" stop-color="#F5B800" stop-opacity=".35"/><stop offset="1" stop-color="#F5B800" stop-opacity="0"/></linearGradient></defs>
<rect class="box" x="24" y="262" width="140" height="32" rx="9" style="stroke:#E8A598"/><text x="94" y="283" text-anchor="middle">Bronze telemetry</text>
<rect class="box" x="190" y="262" width="140" height="32" rx="9" style="stroke:#d6d6da"/><text x="260" y="283" text-anchor="middle">Silver signals</text>
<rect class="box" x="356" y="262" width="140" height="32" rx="9" style="stroke:#F5B800"/><text x="426" y="283" text-anchor="middle">Gold alerts</text>
<path class="arrow" d="M164 278H190M330 278H356"/>
"""
    return svg(b, 316)


def vis_enterprise() -> str:
    b = """<style>
.pk{fill:#F5B800;animation:tr 3.2s linear infinite}
@keyframes tr{0%{offset-distance:0%;opacity:0}10%{opacity:1}90%{opacity:1}100%{offset-distance:100%;opacity:0}}
.s1{offset-path:path('M112 70 C170 70 170 160 204 160')}
.s2{offset-path:path('M112 160 H204');animation-delay:-1s}
.s3{offset-path:path('M112 250 C170 250 170 160 204 160');animation-delay:-2s}
.m1{offset-path:path('M286 160 H330');fill:#FF3621;animation-duration:1.8s}
.hub{transform-box:fill-box;transform-origin:center;animation:hb 2.4s ease-in-out infinite}
@keyframes hb{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
.halo{fill:none;stroke:#F5B800;stroke-width:1.5;transform-box:fill-box;transform-origin:center;animation:ha 2.4s ease-out infinite}
@keyframes ha{0%{transform:scale(1);opacity:.8}100%{transform:scale(1.7);opacity:0}}
.bv{transform-box:fill-box;transform-origin:bottom;animation:bg 3.6s ease-in-out infinite}
.bv.b2{animation-delay:.3s}.bv.b3{animation-delay:.6s}
@keyframes bg{0%{transform:scaleY(.1)}45%,85%{transform:scaleY(1)}100%{transform:scaleY(.1)}}
</style>
<text class="m" x="24" y="30">ONE LAKEHOUSE FOR THREE SYSTEMS</text>
<rect class="box" x="24" y="52" width="88" height="36" rx="9"/><text x="68" y="75" text-anchor="middle">CRM</text>
<rect class="box" x="24" y="142" width="88" height="36" rx="9"/><text x="68" y="165" text-anchor="middle">SAP</text>
<rect class="box" x="24" y="232" width="88" height="36" rx="9"/><text x="68" y="255" text-anchor="middle">Fleet</text>
<path d="M112 70C170 70 170 160 204 160M112 160H204M112 250C170 250 170 160 204 160" fill="none" stroke="#4a4a52" stroke-width="1.4"/>
<circle class="pk s1" r="5"/><circle class="pk s2" r="5"/><circle class="pk s3" r="5"/>
<circle class="halo" cx="245" cy="160" r="42"/>
<circle class="hub" cx="245" cy="160" r="42" fill="#2a2005" stroke="#F5B800" stroke-width="1.8"/>
<text x="245" y="157" text-anchor="middle" style="font-size:12px">Lakehouse</text><text x="245" y="173" text-anchor="middle" class="m" style="letter-spacing:.4px">Lakeflow</text>
<path d="M287 160H330" stroke="#4a4a52" stroke-width="1.4"/><circle class="pk m1" r="5"/>
<rect class="box" x="330" y="124" width="74" height="72" rx="10" style="stroke:#FF3621"/>
<text x="367" y="154" text-anchor="middle" style="font-size:12px">Random</text><text x="367" y="170" text-anchor="middle" style="font-size:12px">Forest</text><text x="367" y="186" text-anchor="middle" class="m" style="letter-spacing:.3px">MLflow</text>
<path d="M404 160H424" stroke="#4a4a52" stroke-width="1.4"/>
<rect class="box" x="424" y="124" width="72" height="72" rx="10"/>
<rect class="bv g" x="436" y="152" width="12" height="32"/><rect class="bv b2 g" x="454" y="138" width="12" height="46"/><rect class="bv b3 g" x="472" y="146" width="12" height="38"/>
<text class="m" x="24" y="300" >PREDICTS CAR SALES · STREAMLIT + DATABRICKS SQL DASHBOARD</text>
"""
    return svg(b, 316)


def vis_rfm() -> str:
    rnd = random.Random(11)
    centers = [(130, 100, "#F5B800"), (385, 96, "#FFFFFF"), (140, 215, "#E8A598"), (380, 212, "#FF3621")]
    dots, cents = [], []
    for ci, (cx, cy, col) in enumerate(centers):
        for k in range(15):
            x = rnd.gauss(cx, 24); y = rnd.gauss(cy, 20)
            dots.append(f'<circle class="fl" cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{col}" style="animation-delay:-{rnd.random()*5:.1f}s"/>')
        cents.append(f'<circle class="cr" cx="{cx}" cy="{cy}" r="9" stroke="{col}" style="animation-delay:-{ci*.7}s"/>'
                     f'<circle cx="{cx}" cy="{cy}" r="3" fill="{col}"/>')
    b = f"""<style>
.fl{{opacity:.85;animation:fl 5s ease-in-out infinite}}
@keyframes fl{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(3px,-4px)}}}}
.cr{{fill:none;stroke-width:1.6;transform-box:fill-box;transform-origin:center;animation:cr 2.8s ease-out infinite}}
@keyframes cr{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(3.2);opacity:0}}}}
</style>
<text class="m" x="24" y="30">RFM · K-MEANS CLUSTERS</text>
<path d="M44 52V262H496" stroke="#34343a" stroke-width="1.4" fill="none"/>
<text class="m" x="50" y="60" >FREQUENCY</text><text class="m" x="496" y="282" text-anchor="end">RECENCY</text>
{"".join(dots)}{"".join(cents)}
<text class="m" x="44" y="296">500K CUSTOMERS, AUGMENTED TO 10M ROWS ON SPARK</text>
"""
    return svg(b, 308)


def vis_pipelines() -> str:
    dots = []
    for r in range(5):
        for c in range(10):
            d = (r * 10 + c) * 0.07
            dots.append(f'<rect class="dg" x="{24 + c*29}" y="{40 + r*24}" width="20" height="14" rx="4" style="animation-delay:{d:.2f}s"/>')
    b = f"""<style>
.dg{{fill:#2a2a2f;animation:dg 4.2s ease-in-out infinite}}
@keyframes dg{{0%,100%{{fill:#2a2a2f}}12%,40%{{fill:#F5B800}}60%{{fill:#2a2a2f}}}}
</style>
<text class="m" x="24" y="26">50+ PRODUCTION PIPELINES</text>{"".join(dots)}"""
    return svg(b, 170)


def vis_checks() -> str:
    rows = ["Row counts match", "Business keys unique", "Totals reconcile"]
    items = []
    for i, t in enumerate(rows):
        y = 50 + i * 34
        items.append(f'<rect class="box" x="24" y="{y-17}" width="472" height="28" rx="8"/><text x="44" y="{y+2}">{t}</text>'
                     f'<path class="ck" d="M452 {y-4} l8 8 l16 -16" style="animation-delay:{i*.9}s"/>')
    b = f"""<style>
.ck{{fill:none;stroke:#F5B800;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:40;stroke-dashoffset:40;animation:ck 4.2s ease-in-out infinite}}
@keyframes ck{{0%{{stroke-dashoffset:40}}20%,80%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:40}}}}
</style>
<text class="m" x="24" y="26">VALIDATION CHECKS</text>{"".join(items)}"""
    return svg(b, 170)


def vis_career() -> str:
    pts = [(110, "Data Analyst", "2021"), (390, "C-DAC PG Diploma", "2024"), (670, "Trainee", "2024"), (950, "Data Engineer", "2025")]
    nodes = "".join(
        f'<circle class="nd{" l" if i == 3 else ""}" cx="{x}" cy="86" r="9"/>'
        f'<text x="{x}" y="56" text-anchor="middle" style="font-size:15px;{"fill:#F5B800" if i == 3 else ""}">{t}</text>'
        f'<text class="m" x="{x}" y="124" text-anchor="middle" style="font-size:12px">{y}</text>'
        for i, (x, t, y) in enumerate(pts))
    b = f"""<style>
.pt{{stroke:#F5B800;stroke-width:2.6;fill:none;stroke-dasharray:900;stroke-dashoffset:900;animation:pt 6s ease-in-out infinite}}
@keyframes pt{{0%{{stroke-dashoffset:900}}55%,90%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:900}}}}
.nd{{fill:#101012;stroke:#F5B800;stroke-width:2.6}}
.nd.l{{fill:#F5B800;animation:pu 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pu{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.35)}}}}
</style>
<path d="M110 86H950" stroke="#34343a" stroke-width="2.6"/><path class="pt" d="M110 86H950"/>{nodes}"""
    return svg(b, 146, 1060)


def vis_data(name: str) -> str:
    return {"mig": vis_migration, "steel": vis_steel, "ent": vis_enterprise, "rfm": vis_rfm,
            "pipes": vis_pipelines, "checks": vis_checks, "career": vis_career}[name]()


def img(name: str, alt: str) -> str:
    return f'<img class="art" alt="{alt}" src="{uri(vis_data(name))}">'


# ---------------------------------------------------------------- css
CSS = """
<style>
@font-face{font-family:'Archivo Black';src:url('app/static/ArchivoBlack.ttf') format('truetype');font-display:swap}
@font-face{font-family:'Inter';font-weight:400;src:url('app/static/Inter-Regular.otf') format('opentype');font-display:swap}
@font-face{font-family:'Inter';font-weight:600;src:url('app/static/Inter-SemiBold.otf') format('opentype');font-display:swap}
@font-face{font-family:'Inter';font-weight:700;src:url('app/static/Inter-Bold.otf') format('opentype');font-display:swap}
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;500;600;700&display=swap');
:root{--bg:#0D0D0F;--panel:#141416;--panel2:#1a1a1d;--line:#2a2a2f;--y:#F5B800;--peach:#E8A598;--ink:#FFFFFF;--mut:#B8B8BE;--db:#FF3621;
 --disp:'Archivo Black','Anton',Impact,'Arial Black',sans-serif;--body:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important}
header[data-testid="stHeader"]{background:transparent;height:0}
.stApp{background:var(--bg)}
.block-container{max-width:1120px;padding:0 24px 40px!important}
html{scroll-behavior:smooth}
.sg,.sg *{box-sizing:border-box}
.sg{color:var(--ink);font-family:var(--body);-webkit-font-smoothing:antialiased}
.sg a{color:inherit;text-decoration:none}
.sg h1,.sg h2,.sg h3,.sg p{margin:0}

/* nav */
.sg .nav{display:flex;align-items:center;justify-content:space-between;padding:22px 0}
.sg .logo{display:flex;align-items:center;gap:10px;font-family:var(--disp);font-size:15px;letter-spacing:.04em;white-space:nowrap}
.sg .logo i{width:12px;height:12px;border-radius:3px;background:var(--y);transform:rotate(45deg);display:inline-block}
.sg .links{display:flex;gap:6px;font-size:14px;color:var(--mut)}
.sg .links a{padding:8px 12px;border-radius:999px;transition:.2s}
.sg .links a:hover{background:var(--panel2);color:var(--ink)}
.sg .links a.cta{background:var(--y);color:#111;font-weight:700}

/* hero */
.sg .hero{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center;padding:30px 0 64px}
.sg .glow{position:absolute;pointer-events:none;border-radius:50%;animation:drift 14s ease-in-out infinite alternate}
.sg .g1{width:560px;height:460px;left:-140px;top:-60px;background:radial-gradient(closest-side,rgba(245,184,0,.20),transparent)}
.sg .g2{width:480px;height:420px;right:-100px;bottom:-40px;background:radial-gradient(closest-side,rgba(255,54,33,.16),transparent);animation-delay:-6s}
@keyframes drift{from{transform:translate(0,0)}to{transform:translate(34px,22px)}}
.sg .eyebrow{font-size:12.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--peach);font-weight:600;position:relative}
.sg .h1{font-family:var(--disp);font-size:clamp(40px,5.8vw,78px);line-height:1.02;margin:16px 0 22px;position:relative;letter-spacing:-.01em;text-transform:uppercase}
.sg .h1 em{font-style:normal;color:var(--y)}
.sg .h1 mark{background:var(--y);color:#0D0D0F;padding:0 .14em;border-radius:6px;display:inline-block;transform:rotate(-1.5deg)}
.sg .lead{max-width:54ch;font-size:18px;line-height:1.6;color:#d6d6da;position:relative}
.sg .lead b{color:var(--ink)}
.sg .rot{margin-top:18px;font-size:15px;color:var(--mut);display:flex;gap:8px;align-items:center;position:relative}
.sg .rotw{display:inline-block;height:24px;overflow:hidden;vertical-align:bottom}
.sg .rotw span{display:block;height:24px;line-height:24px;color:var(--y);font-weight:700;animation:rw 12s steps(1) infinite}
.sg .rotw span:nth-child(1){animation-name:rw1}
@keyframes rw1{0%,22%{margin-top:0}25%,47%{margin-top:-24px}50%,72%{margin-top:-48px}75%,97%{margin-top:-72px}100%{margin-top:0}}
.sg .btns{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap;position:relative}
.sg .btn{display:inline-block;padding:14px 24px;border-radius:999px;font-weight:700;font-size:15px;border:1.5px solid var(--line);transition:.2s}
.sg .btn.p{background:var(--y);color:#111;border-color:var(--y)}
.sg .btn.p:hover{transform:translateY(-2px);box-shadow:0 10px 30px rgba(245,184,0,.3)}
.sg .btn:hover{border-color:var(--y)}

.sg .photo{position:relative;justify-self:center;width:min(100%,400px)}
.sg .ring{position:absolute;inset:-4px;border-radius:34px;background:linear-gradient(140deg,var(--y),var(--peach) 50%,var(--db));animation:glowp 3.6s ease-in-out infinite}
@keyframes glowp{0%,100%{box-shadow:0 0 30px rgba(245,184,0,.25)}50%{box-shadow:0 0 70px rgba(245,184,0,.55)}}
.sg .pic{position:relative;border-radius:30px;overflow:hidden;aspect-ratio:4/4.6;background:#111;border:5px solid var(--bg)}
.sg .pic img{width:100%;height:100%;object-fit:cover;object-position:50% 18%;display:block}
.sg .fl{position:absolute;padding:9px 14px;border-radius:12px;background:rgba(10,9,8,.88);border:1px solid var(--line);font-size:12.5px;font-weight:700;backdrop-filter:blur(6px);white-space:nowrap;animation:flt 5s ease-in-out infinite}
.sg .fl b{color:var(--y)}
.sg .fl.a{left:-38px;bottom:30%}.sg .fl.b{right:-30px;bottom:17%;animation-delay:-1.7s;border-color:#6a2a20}
.sg .fl.b b{color:var(--db)}.sg .fl.c{left:-20px;bottom:4%;animation-delay:-3.2s}
@keyframes flt{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}

/* ticker */
.sg .tick{overflow:hidden;border-block:1px solid var(--line);padding:16px 0;margin:6px 0 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.sg .tk{display:flex;gap:34px;width:max-content;animation:mq 34s linear infinite;font-family:var(--disp);font-size:20px;color:#3a3a40;text-transform:uppercase;white-space:nowrap}
.sg .tk span:nth-child(3n+1){color:var(--y)}
@keyframes mq{to{transform:translateX(-50%)}}

/* stats */
.sg .stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:34px 0 8px}
.sg .stat{background:linear-gradient(160deg,var(--panel2),var(--panel));border:1px solid var(--line);border-radius:20px;padding:22px 20px}
.sg .stat b{display:block;font-family:var(--disp);font-size:38px;color:var(--y);line-height:1}
.sg .stat span{display:block;margin-top:8px;font-size:13.5px;color:var(--mut);line-height:1.4}

/* section heads */
.sg .sec{padding-top:84px}
.sg .k{font-size:12.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--peach);font-weight:600}
.sg h2{font-family:var(--disp);font-size:clamp(30px,4.4vw,52px);line-height:1.05;text-transform:uppercase;margin:12px 0 14px!important;letter-spacing:-.01em}
.sg h2 mark{background:var(--y);color:#0D0D0F;padding:0 .14em;border-radius:6px;display:inline-block;transform:rotate(-1.2deg)}
.sg .sub{color:var(--mut);max-width:62ch;line-height:1.6;font-size:16px}

/* project rows */
.sg .proj{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;margin-top:28px;padding:30px;border:1px solid var(--line);border-radius:28px;background:linear-gradient(160deg,var(--panel2),var(--panel))}
.sg .proj.flip .txt{order:2}
.sg .proj.hero-card{border-color:#6a2a20;background:linear-gradient(160deg,#1d1210,var(--panel))}
.sg .tags{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.sg .tag{font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;padding:5px 10px;border-radius:999px;border:1px solid var(--line);color:var(--peach)}
.sg .tag.o{color:#111;background:var(--db);border-color:var(--db)}
.sg .tag.y{color:#111;background:var(--y);border-color:var(--y)}
.sg .proj h3{font-family:var(--disp);font-size:clamp(24px,3vw,34px);line-height:1.08;text-transform:uppercase;margin-bottom:12px}
.sg .proj h3 em{font-style:normal;color:var(--y)}
.sg .proj .d{color:#d6d6da;line-height:1.6;font-size:15.5px}
.sg .did{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:9px}
.sg .did li{position:relative;padding-left:22px;font-size:14.5px;line-height:1.5;color:#ececef}
.sg .did li:before{content:"";position:absolute;left:0;top:.55em;width:10px;height:10px;border-radius:3px;background:var(--y);transform:rotate(45deg) scale(.7)}
.sg .kp{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.sg .kp div{background:#101012;border:1px solid var(--line);border-radius:14px;padding:10px 14px}
.sg .kp b{display:block;font-family:var(--disp);font-size:20px;color:var(--y)}
.sg .kp span{font-size:12px;color:var(--mut)}
.sg .tech{display:flex;gap:7px;flex-wrap:wrap;margin-top:16px;align-items:flex-start}
.sg .tech span{font-size:12px;font-weight:600;padding:5px 10px;border-radius:8px;background:#101012;border:1px solid var(--line);color:#d6d6da;line-height:1.3}
.sg .gh{display:inline-block;margin-top:16px;font-weight:700;font-size:14px;color:var(--y);border-bottom:1.5px solid var(--y);padding-bottom:2px}
.sg .art{width:100%;display:block;border-radius:18px;border:1px solid var(--line)}
.sg .note{font-size:12px;color:var(--mut);margin-top:10px}

/* timeline */
.sg .tl{display:grid;gap:18px;margin-top:28px}
.sg .role{display:grid;grid-template-columns:1fr 1fr;gap:26px;align-items:center;padding:26px;border:1px solid var(--line);border-radius:24px;background:var(--panel)}
.sg .role.now{border-color:#6b5200;background:linear-gradient(160deg,#1c1706,var(--panel))}
.sg .when{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--peach);font-weight:700}
.sg .role h3{font-family:var(--disp);font-size:26px;text-transform:uppercase;margin:8px 0 4px}
.sg .org{color:var(--mut);font-size:14px;margin-bottom:12px}
.sg .before{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:6px}
.sg .before span{font-size:13px;padding:8px 14px;border-radius:999px;border:1px dashed #4a4235;color:#d6d6da}
.sg .path{margin-top:22px}

/* stack */
.sg .stk{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}
.sg .sb{border:1px solid var(--line);border-radius:20px;padding:20px;background:var(--panel)}
.sg .sb h4{margin:0 0 12px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--y);font-weight:700}
.sg .sb div{display:flex;gap:7px;flex-wrap:wrap}
.sg .sb span{font-size:13px;padding:5px 10px;border-radius:8px;background:#101012;border:1px solid var(--line)}
.sg .certs{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px}
.sg .cert{border:1px solid var(--line);border-radius:20px;padding:18px;background:var(--panel)}
.sg .cert.main{border-color:var(--db);background:linear-gradient(160deg,#2c120c,var(--panel))}
.sg .cert .t{font-weight:700;font-size:14px;line-height:1.35}.sg .cert .s{margin-top:8px;font-size:12.5px;color:var(--mut)}
.sg .cert.main .s{color:#ff8d7d}

/* contact */
.sg .contact{margin:90px 0 10px;text-align:center;padding:56px 24px;border-radius:32px;background:radial-gradient(70% 120% at 50% 0%,rgba(245,184,0,.22),transparent),var(--panel);border:1px solid #6b5200}
.sg .contact h2{margin-top:10px!important}
.sg .contact .sub{margin:0 auto 26px}
.sg .contact .btns{justify-content:center}
.sg .foot{text-align:center;color:var(--mut);font-size:13px;margin-top:20px}

@media (max-width:860px){
 .sg .hero,.sg .proj,.sg .role{grid-template-columns:1fr}
 .sg .proj.flip .txt{order:0}
 .sg .stats{grid-template-columns:1fr 1fr}.sg .stk{grid-template-columns:1fr}.sg .certs{grid-template-columns:1fr 1fr}
 .sg .links a:not(.cta){display:none}
 .sg .fl.a{left:-4px}.sg .fl.b{right:-4px}.sg .fl.c{left:-4px}
 .sg .proj,.sg .role{padding:20px}
}

/* ---- scroll story: photo rises, everything else recedes (Chrome/Edge/Safari; static fallback elsewhere) ---- */
.sg .pic img{transform-origin:50% 30%}
@supports (animation-timeline: view()){
  .sg .hero .htxt{animation:heroback linear both;animation-timeline:view();animation-range:exit 0% exit 90%}
  @keyframes heroback{to{opacity:0;transform:scale(.86) translateY(-60px);filter:blur(8px)}}
  .sg .hero .photo{animation:photoup linear both;animation-timeline:view();animation-range:exit 0% exit 100%}
  @keyframes photoup{to{transform:translateY(-160px) scale(1.12)}}
  .sg .hero .g1,.sg .hero .g2{animation:glowback linear both;animation-timeline:view();animation-range:exit 0% exit 100%}
  @keyframes glowback{to{opacity:0;transform:scale(1.4)}}
  .sg .rv{animation:rvin linear both;animation-timeline:view();animation-range:entry 0% entry 55%}
  @keyframes rvin{from{opacity:0;transform:translateY(110px) scale(.93)}to{opacity:1;transform:none}}
  .sg .rv.go{animation-name:rvgo;animation-range:cover 0% cover 100%}
  @keyframes rvgo{0%{opacity:0;transform:translateY(120px) scale(.92)}28%{opacity:1;transform:none}68%{opacity:1;transform:none}100%{opacity:.25;transform:translateY(-40px) scale(.94)}}
  .sg .par1{animation:par1 linear both;animation-timeline:view()}
  .sg .par2{animation:par2 linear both;animation-timeline:view()}
  .sg .par3{animation:par3 linear both;animation-timeline:view()}
  @keyframes par1{from{transform:translateY(130px) rotate(-3deg)}to{transform:translateY(-60px) rotate(-1deg)}}
  @keyframes par2{from{transform:translateY(240px) rotate(2deg)}to{transform:translateY(-110px) rotate(1deg)}}
  @keyframes par3{from{transform:translateY(160px) rotate(-1deg)}to{transform:translateY(-70px) rotate(3deg)}}
  .sg .about .ap{animation:apin linear both;animation-timeline:view();animation-range:entry 0% cover 50%}
  @keyframes apin{from{transform:translateX(-80px) rotate(-6deg) scale(.9);opacity:0}to{transform:none;opacity:1}}
  .sg .stat{animation:rvin linear both;animation-timeline:view();animation-range:entry 0% entry 80%}
}
.sg .about{display:grid;grid-template-columns:.8fr 1.2fr;gap:44px;align-items:center}
.sg .ap{border-radius:28px;overflow:hidden;border:4px solid var(--y);aspect-ratio:1/1.1;background:#111}
.sg .ap img{width:100%;height:100%;object-fit:cover;display:block}
.sg .about p{color:#d6d6da;line-height:1.7;font-size:16.5px;margin-top:12px}
.sg .about p b{color:#fff}
.sg .gal{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px;padding-bottom:90px}
.sg .ph{margin:0;border-radius:24px;overflow:hidden;border:1px solid var(--line);background:#111;position:relative}
.sg .ph img{width:100%;display:block;aspect-ratio:3/4;object-fit:cover}
.sg .ph figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 16px 14px;font-size:13px;font-weight:700;background:linear-gradient(transparent,rgba(13,13,15,.92))}
.sg .ph figcaption b{color:var(--y)}
@media (max-width:860px){.sg .about{grid-template-columns:1fr}.sg .gal{grid-template-columns:1fr;padding-bottom:30px}}

.sg .cr{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}
.sg .prof{display:flex;gap:16px;align-items:center;margin:22px 0 4px}
.sg .dp{width:78px;height:78px;border-radius:50%;padding:3px;background:linear-gradient(135deg,var(--y),var(--peach),var(--db));flex:none}
.sg .dp img{width:100%;height:100%;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid var(--bg);display:block}
.sg .prof b{font-size:18px;display:block}.sg .prof span{font-size:13.5px;color:var(--mut)}
.sg .cnt{display:flex;gap:12px;margin:20px 0;flex-wrap:wrap}
.sg .cnt div{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px 18px;min-width:120px}
.sg .cnt b{display:flex;align-items:center;font-family:var(--disp);font-size:30px;color:var(--y);line-height:1}
.sg .cnt span{font-size:12.5px;color:var(--mut)}
.sg .live{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--db);margin-right:8px;animation:lv 1.6s ease-in-out infinite}
@keyframes lv{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(1.5)}}
.sg .pil{display:grid;gap:10px;margin:6px 0 20px}
.sg .pil div{padding:12px 16px;border-left:3px solid var(--y);background:var(--panel);border-radius:0 12px 12px 0;font-size:14.5px;line-height:1.5;color:#e6e6ea}
.sg .pil b{color:#fff}
.sg .bars{margin:6px 0 4px;display:grid;gap:9px}
.sg .bar{display:grid;grid-template-columns:150px 1fr 54px;gap:10px;align-items:center;font-size:12.5px;color:#d6d6da}
.sg .bar i{display:block;height:12px;border-radius:6px;background:var(--y);transform-origin:left center}
.sg .bar em{font-style:normal;font-weight:700;color:var(--y);text-align:right}
.sg .igg{overflow:hidden;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:16px;border:1px solid var(--line);border-radius:30px;background:var(--panel);position:relative}
.sg .igg:before{content:"";position:absolute;top:7px;left:50%;width:70px;height:5px;margin-left:-35px;border-radius:3px;background:#2a2a2f}
.sg .igg .c{display:grid;gap:8px;align-content:start}
.sg .igg img{width:100%;display:block;border-radius:10px;aspect-ratio:280/382;object-fit:cover;transition:transform .3s}
.sg .igg img:hover{transform:scale(1.04)}
.sg .igg .c2{margin-top:30px}
.sg .igg .hd{grid-column:1/-1;display:flex;justify-content:space-between;font-size:12px;color:var(--mut);padding:6px 4px 2px;font-weight:600}
.sg .igg .hd b{color:#fff}
.sg .topics{display:flex;gap:8px;flex-wrap:wrap}.sg .topics span{font-size:13px;font-weight:600;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:#e6e6ea}.sg .topics span:nth-child(3n+1){border-color:var(--y);color:var(--y)}
@supports (animation-timeline: view()){
  .sg .igg .c1{animation:cu linear both;animation-timeline:view()}
  .sg .igg .c2{animation:cd linear both;animation-timeline:view()}
  .sg .igg .c3{animation:cu2 linear both;animation-timeline:view()}
  @keyframes cu{from{transform:translateY(90px)}to{transform:translateY(-50px)}}
  @keyframes cd{from{transform:translateY(-10px)}to{transform:translateY(70px)}}
  @keyframes cu2{from{transform:translateY(130px)}to{transform:translateY(-70px)}}
  .sg .bar i{animation:bg2 linear both;animation-timeline:view();animation-range:entry 20% cover 45%}
  @keyframes bg2{from{transform:scaleX(0)}to{transform:scaleX(1)}}
}
@media (max-width:860px){.sg .cr{grid-template-columns:1fr}.sg .bar{grid-template-columns:110px 1fr 48px}}
@media (prefers-reduced-motion:reduce){.sg *{animation:none!important}}
</style>
"""


# ---------------------------------------------------------------- html
def page() -> str:
    tick = ["Databricks", "Delta Lake", "PySpark", "Medallion", "Airflow", "AWS EMR", "SQL", "MLflow", "Lakeflow", "Unity Catalog"]
    tk = "".join(f"<span>{t}</span>" for t in tick) * 2
    prof = windsor_ig.profile() or {}
    followers = prof.get("followers", IG_FOLLOWERS)
    posts = prof.get("posts", IG_POSTS)
    live_tiles = windsor_ig.grid()
    gdir = HERE / "assets" / "grid"
    files = sorted(gdir.glob("*.jpg")) if gdir.exists() else []
    if live_tiles:
        tiles = live_tiles
        alts = [f"Instagram post {i+1}" for i in range(len(tiles))]
    elif len(files) >= 9:
        tiles = [photo("grid/" + f.name) for f in files[:12]]
        alts = [f"Instagram post {i+1}" for i in range(len(tiles))]
    else:
        tiles = []
        for i in range(9):
            try:
                tiles.append(photo(f"ig{i+1}.jpg"))
            except OSError:
                break
        if len(tiles) < 9:
            tiles = [PHOTO, photo("about.jpg"), photo("ev_globe.jpg"), photo("ev_aws.jpg"), photo("ev_sign.jpg"), PHOTO]
        alts = IG_ALT + ["Instagram post"] * 12
    n = len(tiles) - len(tiles) % 3
    cols = ["".join(f'<img alt="{alts[i]}" referrerpolicy="no-referrer" src="{tiles[i]}">' for i in range(c, n, 3)) for c in range(3)]
    topics = "".join(f"<span>{t}</span>" for t in IG_TOPICS)
    return f"""
<div class="sg">
  <div class="nav"><div class="logo"><i></i>SHRUTI BHARAT</div>
    <div class="links"><a href="#work">Work</a><a href="#community">Community</a><a href="#field">Events</a><a href="#path">Path</a><a href="#stack">Stack</a><a class="cta" href="#contact">Say hello</a></div></div>

  <section class="hero">
    <div class="glow g1"></div><div class="glow g2"></div>
    <div class="htxt">
      <div class="eyebrow">Data &amp; AI Engineer · Tata Technologies</div>
      <h1 class="h1">Pipelines that are <em>incremental</em>, validated and <mark>cheap</mark> to run.</h1>
      <p class="lead">Databricks-certified Data Engineer with two years at Tata Technologies. I led a legacy <b>AWS EMR to Delta Lake migration</b>, tuned Spark workloads, and build the reconciliation checks that catch bad data early.</p>
      <div class="rot">I work on <span class="rotw"><span>Delta MERGE upserts</span><span>Spark performance</span><span>Medallion pipelines</span><span>Data validation</span></span></div>
      <div class="btns"><a class="btn p" href="#work">See the work</a><a class="btn" href="{LINKEDIN}" target="_blank">LinkedIn</a><a class="btn" href="{GITHUB}" target="_blank">GitHub</a></div>
    </div>
    <div class="photo"><div class="ring"></div>
      <div class="pic"><img alt="Shruti Bharat at the Databricks Data + AI World Tour, Mumbai" src="{PHOTO}"></div>
      <div class="fl a"><b>Databricks</b> Certified Associate</div>
      <div class="fl b">Champion of the Month <b>2025</b></div>
      <div class="fl c"><b>50+</b> production pipelines</div>
    </div>
  </section>

  <div class="tick"><div class="tk">{tk}</div></div>

  <div class="stats">
    <div class="stat"><b>~75%</b><span>less processing time on a key workload</span></div>
    <div class="stat"><b>$3K+</b><span>AWS cluster cost anomaly resolved</span></div>
    <div class="stat"><b>50+</b><span>production ETL/ELT pipelines built and tuned</span></div>
    <div class="stat"><b>2 yrs</b><span>data engineering at Tata Technologies</span></div>
  </div>


  <section class="sec" id="about">
    <div class="about">
      <div class="ap"><img alt="Shruti Bharat at the Databricks Data + AI World Tour" src="{photo('about.jpg')}"></div>
      <div>
        <div class="k">About</div>
        <h2>Engineer who <mark>checks</mark> the numbers</h2>
        <p>I am a <b>Data Engineer at Tata Technologies</b> in Pune. My day is Databricks, PySpark, Delta Lake and AWS: moving legacy pipelines to a lakehouse, tuning slow Spark jobs and writing the checks that prove the data is right.</p>
        <p>I like work where cost, speed and correctness can all be measured, and I build my own projects to practise the parts my job does not cover.</p>
      </div>
    </div>
  </section>

  <section class="sec" id="work">
    <div class="k">Selected work</div>
    <h2>What I built, <mark>animated</mark></h2>
    <p class="sub">Every project below has a small animation of what actually happens inside it. The migration is described only to the level I am free to share, with no client data, names or schemas.</p>

    <article class="proj hero-card rv go">
      <div class="txt">
        <div class="tags"><span class="tag o">Production</span><span class="tag">Tata Technologies</span><span class="tag y">Champion of the Month 2025</span></div>
        <h3>EMR pipelines to Databricks <em>Delta Lake</em></h3>
        <p class="d">Enterprise analytics ran on AWS EMR and Parquet. I led the move to incremental Delta Lake pipelines, from conversion to validation to production readiness.</p>
        <ul class="did">
          <li>Merge-based upserts, schema evolution and SCD Type 1 and 2 logic.</li>
          <li>Bronze, Silver and Gold layers with source-to-target mapping and reconciliation.</li>
          <li>Partitioning, shuffle reduction and Spark UI analysis on a key workload.</li>
        </ul>
        <div class="kp"><div><b>~75%</b><span>less processing time</span></div><div><b>$3K+</b><span>cost anomaly fixed</span></div></div>
        <div class="tech"><span>Databricks</span><span>Delta Lake</span><span>PySpark</span><span>AWS EMR · S3</span><span>Airflow</span></div>
      </div>
      <div>{img("mig", "Animated before and after of the EMR to Delta Lake migration, with processing time dropping about 75 percent")}</div>
    </article>

    <article class="proj flip rv go">
      <div class="txt">
        <div class="tags"><span class="tag y">Hackathon</span><span class="tag">BUILD@IDS 2026</span></div>
        <h3>SteelGuard AI: stop <em>pilferage</em></h3>
        <p class="d">Medallion pipeline plus anomaly detection for steel pilferage in transit, from IoT telemetry to a recommended action.</p>
        <ul class="did">
          <li>Bronze keeps raw telemetry; Silver separates road vibration and jitter from real stops.</li>
          <li>Gold runs an Isolation Forest, since pilferage is rare and unlabeled, plus an SOP rules engine.</li>
          <li>A Streamlit Security Command Center on Databricks Apps shows the alerts.</li>
        </ul>
        <div class="kp"><div><b>~650K</b><span>synthetic records</span></div></div>
        <div class="tech"><span>Databricks Apps</span><span>Delta Lake</span><span>Unity Catalog</span><span>scikit-learn</span><span>Streamlit</span></div>
        <a class="gh" href="{GITHUB}/SteelGuardAI" target="_blank">View on GitHub →</a>
        <p class="note">All data in this project is synthetic.</p>
      </div>
      <div>{img("steel", "Animated anomaly detection: a scan line sweeps data points and flags outliers in red")}</div>
    </article>

    <article class="proj rv go">
      <div class="txt">
        <div class="tags"><span class="tag y">Hackathon</span><span class="tag">IMOBILOTHON 5.0</span></div>
        <h3>Smart <em>Enterprise</em> Modernisation</h3>
        <p class="d">CRM, SAP and Fleet data unified in one lakehouse, orchestrated with Lakeflow, and used to predict car sales.</p>
        <ul class="did">
          <li>Bronze to Silver to Gold: cleaning, deduplication, then KPI-ready tables.</li>
          <li>Random Forest tuned with GridSearchCV and tracked in MLflow.</li>
          <li>Streamlit predictor and a Databricks SQL dashboard refresh with each run.</li>
        </ul>
        <div class="tech"><span>Lakeflow</span><span>Delta Lake</span><span>MLflow</span><span>AWS S3</span><span>Streamlit</span></div>
        <a class="gh" href="{GITHUB}/Smart-Enterprise-Modernization-Hackathon" target="_blank">View on GitHub →</a>
      </div>
      <div>{img("ent", "Animated flow: CRM, SAP and Fleet data converge into a lakehouse, then a model, then a dashboard")}</div>
    </article>

    <article class="proj flip rv go">
      <div class="txt">
        <div class="tags"><span class="tag y">Personal project</span><span class="tag">At scale</span></div>
        <h3>Customer <em>segmentation</em> with RFM</h3>
        <p class="d">Customers grouped by recency, frequency and spend with K-Means, run distributed on Spark so it scales.</p>
        <ul class="did">
          <li>Cleaning, exploratory analysis and RFM scoring.</li>
          <li>K-Means with the elbow method, interpreted for marketing and operations.</li>
          <li>Interactive Streamlit and Plotly dashboards.</li>
        </ul>
        <div class="kp"><div><b>500K → 10M</b><span>rows after augmentation</span></div></div>
        <div class="tech"><span>PySpark</span><span>Databricks</span><span>S3 · EMR</span><span>Plotly</span><span>Streamlit</span></div>
        <a class="gh" href="{GITHUB}/Customer_segmentation_using_RFM_analysis" target="_blank">View on GitHub →</a>
      </div>
      <div>{img("rfm", "Animated K-Means clusters with pulsing centroids")}</div>
    </article>
  </section>



  <section class="sec" id="community">
    <div class="cr">
      <div>
        <div class="k">Build in public</div>
        <h2>Learn with me, <mark>in public</mark></h2>
        <p class="sub">I am a working Data Engineer sharing what I build, what I learn and what breaks, so more people can understand data and AI.</p>
        <div class="prof"><div class="dp"><img alt="Shruti Bharat" src="{photo('about.jpg')}"></div>
          <div><b>{IG_HANDLE}</b><span>Data &amp; AI Engineer · Databricks Certified</span></div></div>
        <div class="cnt"><div><b><span class="live"></span>{followers}</b><span>followers</span></div><div><b>{posts}</b><span>posts</span></div></div>
        <div class="k" style="margin:22px 0 10px">What I talk about</div>
        <div class="topics">{topics}</div>
        <div class="btns" style="margin-top:24px"><a class="btn p" href="{INSTAGRAM}" target="_blank">Follow on Instagram</a></div>
      </div>
      <div class="igg">
        <div class="hd"><b>{IG_HANDLE}</b><span>{followers} followers</span></div>
        <div class="c c1">{cols[0]}</div><div class="c c2">{cols[1]}</div><div class="c c3">{cols[2]}</div>
      </div>
    </div>
  </section>

  <section class="sec" id="field">
    <div class="k">In the field</div>
    <h2>Learning <mark>in person</mark></h2>
    <p class="sub">Industry events I have attended to keep up with the platforms I work on.</p>
    <div class="gal">
      <figure class="ph par1"><img alt="At the Databricks Data + AI World Tour, Mumbai" src="{photo('ev_globe.jpg')}"><figcaption><b>Databricks</b> Data + AI World Tour, Mumbai</figcaption></figure>
      <figure class="ph par2"><img alt="At the AWS Summit" src="{photo('ev_aws.jpg')}"><figcaption><b>AWS</b> Summit</figcaption></figure>
      <figure class="ph par3"><img alt="Databricks Data + AI World Tour signage" src="{photo('ev_sign.jpg')}"><figcaption><b>Databricks</b> Data + AI World Tour</figcaption></figure>
    </div>
  </section>

  <section class="sec" id="path">
    <div class="k">The journey</div>
    <h2>From analyst to <mark>lakehouse</mark> engineer</h2>
    <div class="path">{img("career", "Animated career line from analyst to data engineer")}</div>
    <div class="tl">
      <div class="role now rv">
        <div><div class="when">Nov 2025 – now</div><h3>Data Engineer</h3><div class="org">Tata Technologies · Pune</div>
          <ul class="did"><li>Led the EMR to Databricks Delta Lake migration; named Champion of the Month.</li>
          <li>Build and tune 50+ production pipelines with PySpark, SQL, Databricks, Airflow and AWS.</li>
          <li>Incremental processing, Delta MERGE, schema evolution and SCD 1 and 2.</li></ul></div>
        <div>{img("pipes", "Grid of fifty pipeline tiles lighting up in sequence")}</div>
      </div>
      <div class="role rv">
        <div><div class="when">Nov 2024 – Nov 2025</div><h3>Graduate Engineering Trainee</h3><div class="org">Tata Technologies · Pune</div>
          <ul class="did"><li>Supported enterprise ETL in Python, PySpark, SQL and Airflow on AWS S3.</li>
          <li>Wrote validation, reconciliation and SQL quality checks; helped trace production failures.</li></ul></div>
        <div>{img("checks", "Validation checks ticking off one by one")}</div>
      </div>
      <div class="before"><span class="k" style="margin-right:6px">Before data engineering</span><span>Data Analyst · Careerblaze</span><span>Frontend Developer · Germany</span><span>Research Assistant · Germany</span></div>
    </div>
  </section>

  <section class="sec" id="stack">
    <div class="k">Toolbox</div>
    <h2>Stack and <mark>credentials</mark></h2>
    <div class="stk">
      <div class="sb rv"><h4>Languages</h4><div><span>Python</span><span>SQL</span><span>PySpark</span></div></div>
      <div class="sb rv"><h4>Lakehouse</h4><div><span>Databricks</span><span>Delta Lake</span><span>Unity Catalog</span><span>Lakeflow</span><span>Medallion</span><span>SCD 1 and 2</span></div></div>
      <div class="sb rv"><h4>Spark</h4><div><span>Spark SQL</span><span>Partitioning</span><span>Shuffle tuning</span><span>Spark UI</span></div></div>
      <div class="sb rv"><h4>AWS</h4><div><span>S3</span><span>EMR</span><span>EC2</span><span>IAM</span></div></div>
      <div class="sb rv"><h4>Orchestration</h4><div><span>Airflow</span><span>Databricks Jobs</span></div></div>
      <div class="sb rv"><h4>ML and apps</h4><div><span>scikit-learn</span><span>MLflow</span><span>Streamlit</span><span>Plotly</span></div></div>
    </div>
    <div class="certs">
      <div class="cert rv main"><div class="t">Databricks Certified Data Engineer Associate</div><div class="s">Oct 2026 to Oct 2028</div></div>
      <div class="cert"><div class="t">Data Ingestion with Lakeflow Connect</div><div class="s">Databricks knowledge badge</div></div>
      <div class="cert"><div class="t">Deploy Workloads with Lakeflow Jobs</div><div class="s">Databricks knowledge badge</div></div>
      <div class="cert"><div class="t">PG Diploma, Data Engineering</div><div class="s">C-DAC · 2024</div></div>
    </div>
  </section>

  <section class="contact rv" id="contact">
    <div class="k">Let's talk</div>
    <h2>Got a data <mark>problem</mark>?</h2>
    <p class="sub">Tell me what is slow, costly or unreliable in your data platform and I will reply with how I would approach it. Open to data engineering roles.</p>
    <div class="btns"><a class="btn p" href="mailto:{EMAIL}">Email me</a><a class="btn" href="{LINKEDIN}" target="_blank">LinkedIn</a><a class="btn" href="{GITHUB}" target="_blank">GitHub</a><a class="btn" href="{INSTAGRAM}" target="_blank">Instagram</a></div>
  </section>
  <p class="foot">{EMAIL} · Pune, India</p>
</div>
"""


def full_html() -> str:
    return CSS + page()
