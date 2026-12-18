from pathlib import Path
from html import escape
import math
import random
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent


def txt(x, y, value, size=16, fill="#f8fafc", weight=500, anchor="start", spacing=0, opacity=1):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}" opacity="{opacity}">{escape(value)}</text>'


def pill(x, y, w, value, color="#67e8f9", bg="#102b3b"):
    return f'<g><rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{bg}" stroke="{color}" stroke-opacity=".28"/><circle cx="{x + 16}" cy="{y + 15}" r="3" fill="{color}"/>{txt(x + 27, y + 20, value, 10, color, 700, spacing=1.2)}</g>'


def shield(x, y, scale=1, color="#67e8f9", fill="#102b3b"):
    return f'''<g transform="translate({x} {y}) scale({scale})">
      <path d="M0-42 34-29v28c0 25-14 40-34 49-20-9-34-24-34-49v-28Z" fill="{fill}" stroke="{color}" stroke-width="2"/>
      <path d="m-15 1 10 11 22-25" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>'''


def document_icon(x, y, color):
    return f'''<g transform="translate({x} {y})" fill="none" stroke="{color}" stroke-width="2">
      <path d="M-18-24h24l12 12v36h-36Z"/><path d="M6-24v12h12M-9-2h18M-9 8h18"/>
    </g>'''


def chart_icon(x, y, color):
    return f'''<g transform="translate({x} {y})" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
      <path d="M-22 20v-40M-22 20h46"/><path d="m-14 9 12-12 10 7 16-20"/><path d="M15-16h9v9"/>
    </g>'''


def save(name, width, height, body, defs=""):
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
    <title id="title">{escape(name.replace("-", " "))}</title><desc id="desc">Concept artwork for the MediaJel channel partner landing page.</desc>
    <defs>{defs}</defs>{body}</svg>'''
    (ROOT / f"{name}.svg").write_text(source)


COMMON = '''
<filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#020617" flood-opacity=".42"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="cyan" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#67e8f9"/><stop offset="1" stop-color="#38bdf8"/></linearGradient>
<linearGradient id="violet" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#c4b5fd"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#38bdf8" stop-opacity=".2"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></radialGradient>
'''


def grid(width, height, step=60, color="#94a3b8", opacity=.07):
    lines = []
    for x in range(0, width + 1, step):
        lines.append(f'<path d="M{x} 0v{height}"/>')
    for y in range(0, height + 1, step):
        lines.append(f'<path d="M0 {y}h{width}"/>')
    return f'<g stroke="{color}" stroke-opacity="{opacity}" stroke-width="1">{"".join(lines)}</g>'


def node(x, y, w, title, subtitle, accent="#67e8f9", icon=""):
    return f'''<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{w}" height="84" rx="16" fill="#111e32" stroke="#94a3b8" stroke-opacity=".18"/>
    <rect x="{x}" y="{y}" width="4" height="84" rx="2" fill="{accent}"/>
    <circle cx="{x + 34}" cy="{y + 42}" r="15" fill="{accent}" fill-opacity=".1" stroke="{accent}" stroke-opacity=".3"/>
    {txt(x + 34, y + 47, icon, 12, accent, 750, "middle")}
    {txt(x + 62, y + 36, title, 14, "#f1f5f9", 650)}{txt(x + 62, y + 58, subtitle, 11, "#8291aa", 450)}</g>'''


def set_one_hero():
    body = ['<rect width="1200" height="900" fill="#080f1d"/>', grid(1200, 900), '<ellipse cx="650" cy="420" rx="500" ry="400" fill="url(#halo)"/>']
    body += [pill(56, 48, 169, "01 / SIGNAL ENGINE"), txt(1144, 69, "MEDIAJEL ENGINEERING", 11, "#64748b", 650, "end", 1.4)]
    body += ['''<path d="M294 260C390 260 378 399 481 399M294 450h187M294 640c96 0 84-158 187-158" fill="none" stroke="#334155" stroke-width="2"/>
    <path d="M294 450h187" fill="none" stroke="#67e8f9" stroke-width="2.5"/>
    <path d="M719 342c104 0 76-123 189-123M719 450h189M719 558c104 0 76 123 189 123" fill="none" stroke="#334155" stroke-width="2"/>
    <path d="M719 450h189" fill="none" stroke="#a78bfa" stroke-width="2.5"/>
    <g fill="#67e8f9" filter="url(#glow)"><circle cx="385" cy="450" r="4"/><circle cx="813" cy="450" r="4" fill="#a78bfa"/></g>''']
    body += [node(54, 218, 240, "Your brand", "A client experience you own", "#67e8f9", "Y"), node(54, 408, 240, "Your clients", "Relationships stay with you", "#86efac", "C"), node(54, 598, 240, "Your growth", "A new managed offering", "#a78bfa", "G")]
    body += ['''<g filter="url(#shadow)"><rect x="480" y="198" width="240" height="504" rx="36" fill="#0e1b30" stroke="#67e8f9" stroke-opacity=".32"/>
    <rect x="496" y="214" width="208" height="472" rx="26" fill="#0a1425" stroke="#94a3b8" stroke-opacity=".1"/></g>
    <ellipse cx="600" cy="425" rx="156" ry="156" fill="none" stroke="#38bdf8" stroke-opacity=".14" stroke-width="1" stroke-dasharray="4 9"/>
    <ellipse cx="600" cy="425" rx="117" ry="117" fill="none" stroke="#a78bfa" stroke-opacity=".28" stroke-width="1.5" stroke-dasharray="80 18"/>
    <path d="M600 267v-30M600 613v-30M442 425h-30M788 425h-30" stroke="#38bdf8" stroke-opacity=".3"/>
    <circle cx="600" cy="425" r="77" fill="#112940" stroke="url(#cyan)" stroke-width="2"/>
    <circle cx="600" cy="425" r="61" fill="#0e2035" stroke="#67e8f9" stroke-opacity=".15"/>
    <path d="m578 433 18-34 9 22 25-11-18 34-10-22Z" fill="url(#cyan)"/>
    <circle cx="683" cy="339" r="7" fill="#a78bfa" filter="url(#glow)"/><circle cx="496" cy="516" r="5" fill="#67e8f9" filter="url(#glow)"/>''']
    body += [txt(600, 559, "MEDIAJEL", 16, "#f8fafc", 750, "middle", 2.2), txt(600, 582, "MANAGED MEDIA", 10, "#67e8f9", 700, "middle", 1.5), txt(600, 640, "Plan  ·  Activate  ·  Optimize", 11, "#71809e", 500, "middle")]
    body += [node(908, 177, 240, "DSP + supply", "Media and spend managed", "#a78bfa", "D"), node(908, 408, 240, "Compliance", "Operational guardrails", "#86efac", "✓"), node(908, 639, 240, "Attribution", "Every campaign measured", "#67e8f9", "A")]
    body += ['<path d="M330 818h160M710 818h160" stroke="#334155"/>', txt(600, 823, "ONE OPERATING LAYER", 11, "#a3b1c8", 700, "middle", 2)]
    save("01-signal-engine-hero", 1200, 900, "".join(body), COMMON)


def set_one_compliance():
    body = ['<rect width="800" height="600" fill="#080f1d"/>', grid(800, 600, 50), '<ellipse cx="410" cy="280" rx="310" ry="260" fill="url(#halo)"/>', pill(40, 34, 180, "COMPLIANCE / 01")]
    body += ['''<path d="M72 426C178 426 173 301 274 301h262c88 0 87-119 188-119" fill="none" stroke="#26364c" stroke-width="18" stroke-linecap="round"/>
    <path d="M72 426C178 426 173 301 274 301h262c88 0 87-119 188-119" fill="none" stroke="#67e8f9" stroke-width="2" stroke-dasharray="5 9"/>
    <g fill="#0f1a2e" stroke="#475569"><rect x="142" y="142" width="140" height="74" rx="14"/><rect x="470" y="390" width="140" height="74" rx="14"/></g>''']
    body += [txt(212, 174, "MARKET", 11, "#94a3b8", 700, "middle", 1.2), txt(212, 194, "requirements", 11, "#64748b", 450, "middle"), txt(540, 422, "PLATFORM", 11, "#94a3b8", 700, "middle", 1.2), txt(540, 442, "requirements", 11, "#64748b", 450, "middle")]
    for x, y, label in [(238, 336, "REVIEW"), (400, 301, "ALIGN"), (578, 267, "ACTIVATE")]:
        body += [f'<circle cx="{x}" cy="{y}" r="42" fill="#0e1b30" stroke="#67e8f9" stroke-opacity=".45"/>', shield(x, y - 4, .55), txt(x, y + 63, label, 10, "#a3b1c8", 700, "middle", 1.3)]
    body += ['<circle cx="72" cy="426" r="7" fill="#a78bfa"/><circle cx="724" cy="182" r="7" fill="#86efac" filter="url(#glow)"/>', txt(52, 475, "CAMPAIGN", 10, "#a78bfa", 700, spacing=1.3), txt(52, 495, "opportunity", 13, "#e2e8f0", 550), txt(744, 131, "READY", 10, "#86efac", 700, "end", 1.3), txt(744, 151, "to launch", 13, "#e2e8f0", 550, "end"), txt(400, 553, "A clear operating path through complex requirements.", 14, "#71809e", 450, "middle")]
    save("01-signal-engine-compliance", 800, 600, "".join(body), COMMON)


def set_one_attribution():
    body = ['<rect width="800" height="600" fill="#080f1d"/>', grid(800, 600, 50), '<ellipse cx="420" cy="300" rx="330" ry="240" fill="url(#halo)"/>', pill(40, 34, 177, "ATTRIBUTION / 01")]
    body += ['''<g filter="url(#shadow)"><rect x="55" y="160" width="196" height="250" rx="20" fill="#111e32" stroke="#38bdf8" stroke-opacity=".28"/><rect x="549" y="160" width="196" height="250" rx="20" fill="#111e32" stroke="#a78bfa" stroke-opacity=".32"/></g>
    <rect x="77" y="185" width="152" height="114" rx="10" fill="#142b43"/>
    <circle cx="111" cy="220" r="15" fill="#67e8f9" fill-opacity=".8"/><path d="m77 283 42-38 28 22 38-48 44 64Z" fill="#38bdf8" fill-opacity=".26"/>
    <path d="M251 285h298" stroke="#334155" stroke-width="2"/><path d="M251 285h298" stroke="#67e8f9" stroke-width="2" stroke-dasharray="2 14" stroke-linecap="round"/>''']
    body += [txt(78, 334, "AD EXPOSURE", 11, "#67e8f9", 700, spacing=1.2), txt(78, 361, "A view becomes", 14, "#e2e8f0", 550), txt(78, 382, "a measurable signal.", 14, "#e2e8f0", 550), chart_icon(598, 228, "#c4b5fd"), txt(574, 286, "CUSTOMER ACTION", 11, "#c4b5fd", 700, spacing=1.2), txt(574, 334, "Visits and outcomes", 14, "#e2e8f0", 550), txt(574, 356, "made visible.", 14, "#e2e8f0", 550)]
    for x, label in [(323, "VIEW"), (400, "CONNECT"), (477, "REPORT")]:
        body += [f'<circle cx="{x}" cy="285" r="20" fill="#0c1b2e" stroke="#67e8f9" stroke-opacity=".5"/><circle cx="{x}" cy="285" r="4" fill="#67e8f9"/>', txt(x, 331, label, 9, "#8291aa", 700, "middle", 1)]
    body += [pill(278, 465, 244, "INCLUDED ON EVERY CAMPAIGN", "#86efac", "#10251f"), txt(400, 548, "Exposure  →  attribution  →  customer KPIs", 14, "#71809e", 450, "middle")]
    save("01-signal-engine-attribution", 800, 600, "".join(body), COMMON)


EDITORIAL = '''
<filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#020b0c" flood-opacity=".38"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="route" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#5eead4"/><stop offset="1" stop-color="#d9f99d"/></linearGradient>
<linearGradient id="amber" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fde68a"/><stop offset="1" stop-color="#f59e0b"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#5eead4" stop-opacity=".13"/><stop offset="1" stop-color="#5eead4" stop-opacity="0"/></radialGradient>
'''


def contours(width, height, count=15):
    random.seed(9)
    paths = []
    for i in range(count):
        y = 70 + i * 52
        offset = math.sin(i * .9) * 55
        paths.append(f'<path d="M-60 {y}C130 {y - 110 + offset} 195 {y + 120} 380 {y + 8}S680 {y - 115} 860 {y - 15} 1260 {y + 35}"/>')
    return f'<g fill="none" stroke="#9bc4b5" stroke-opacity=".105" stroke-width="1.4">{"".join(paths)}</g>'


def map_obstacle(x, y, w, h, title, code):
    return f'''<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#162c2c" stroke="#8ba69c" stroke-opacity=".3"/>
    <path d="M{x + 18} {y + 20}h34M{x + 18} {y + 29}h21" stroke="#fbbf24" stroke-opacity=".65"/>
    {txt(x + 18, y + h - 25, title, 12, "#d3ded8", 650)}{txt(x + w - 16, y + 25, code, 9, "#fbbf24", 700, "end", 1)}</g>'''


def set_two_hero():
    body = ['<rect width="1200" height="900" fill="#0b1819"/>', contours(1200, 900, 18), '<ellipse cx="630" cy="450" rx="520" ry="400" fill="url(#halo)"/>', pill(56, 48, 152, "02 / CLEAR PATH", "#d9f99d", "#1b2b22"), txt(1144, 69, "REGULATED ADVERTISING, NAVIGATED", 11, "#79958a", 650, "end", 1.4)]
    body += [map_obstacle(118, 225, 210, 135, "Market requirements", "01"), map_obstacle(418, 130, 210, 135, "Creative review", "02"), map_obstacle(745, 225, 210, 135, "Supply policies", "03"), map_obstacle(250, 565, 210, 135, "Audience controls", "04"), map_obstacle(682, 565, 210, 135, "Campaign setup", "05")]
    body += ['''<path d="M78 733C190 733 151 492 338 486c140-5 57-130 225-131 149-1 99 172 252 164 127-7 112-202 303-202" fill="none" stroke="#071112" stroke-width="24" stroke-linecap="round"/>
    <path d="M78 733C190 733 151 492 338 486c140-5 57-130 225-131 149-1 99 172 252 164 127-7 112-202 303-202" fill="none" stroke="url(#route)" stroke-width="7" stroke-linecap="round"/>
    <path d="M78 733C190 733 151 492 338 486c140-5 57-130 225-131 149-1 99 172 252 164 127-7 112-202 303-202" fill="none" stroke="#f7fee7" stroke-opacity=".55" stroke-width="2" stroke-dasharray="1 18" stroke-linecap="round"/>''']
    for x, y in [(338, 486), (563, 355), (815, 519)]:
        body += [f'<circle cx="{x}" cy="{y}" r="23" fill="#102524" stroke="#d9f99d" stroke-width="2"/>', f'<path d="m{x - 8} {y} 6 7 12-15" fill="none" stroke="#d9f99d" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>']
    body += ['<circle cx="78" cy="733" r="12" fill="#5eead4" filter="url(#glow)"/><circle cx="1118" cy="317" r="12" fill="#d9f99d" filter="url(#glow)"/>', txt(72, 780, "THE OPPORTUNITY", 12, "#5eead4", 750, spacing=1.7), txt(1118, 268, "A LIVE CAMPAIGN", 12, "#d9f99d", 750, "end", 1.7), txt(600, 818, "COMPLEXITY AROUND YOU. CLARITY IN FRONT OF YOU.", 12, "#8aa399", 650, "middle", 2)]
    save("02-clear-path-hero", 1200, 900, "".join(body), EDITORIAL)


def set_two_compliance():
    body = ['<rect width="800" height="600" fill="#0b1819"/>', contours(800, 600, 13), pill(40, 34, 158, "COMPLIANCE / 02", "#d9f99d", "#1b2b22")]
    layers = [(92, 160, "ADVERTISER", "Requirements surfaced"), (132, 207, "MARKET", "Controls accounted for"), (172, 254, "CREATIVE", "Review before activation"), (212, 301, "SUPPLY", "Policies aligned")]
    for i, (x, y, title, sub) in enumerate(layers):
        body += [f'<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="360" height="112" rx="16" fill="#142a29" fill-opacity=".96" stroke="#8fb4a4" stroke-opacity=".28"/><rect x="{x}" y="{y}" width="7" height="112" rx="3.5" fill="{["#5eead4", "#99f6e4", "#bef264", "#d9f99d"][i]}"/></g>', document_icon(x + 43, y + 55, "#b8d8ca"), txt(x + 78, y + 47, title, 12, "#ecf5ef", 750, spacing=1.2), txt(x + 78, y + 73, sub, 12, "#89a99c", 450)]
    body += ['''<path d="M574 205h59c39 0 42 33 42 70v72c0 37-3 70-42 70h-59" fill="none" stroke="#5eead4" stroke-opacity=".35" stroke-width="2" stroke-dasharray="4 7"/>
    <circle cx="650" cy="312" r="73" fill="#102524" stroke="#d9f99d" stroke-opacity=".4"/>''', shield(650, 306, .95, "#d9f99d", "#19302a"), txt(650, 413, "ALIGNED", 11, "#d9f99d", 750, "middle", 1.6), txt(400, 530, "Every requirement becomes part of the delivery plan.", 14, "#89a99c", 450, "middle")]
    save("02-clear-path-compliance", 800, 600, "".join(body), EDITORIAL)


def set_two_attribution():
    body = ['<rect width="800" height="600" fill="#0b1819"/>', contours(800, 600, 13), pill(40, 34, 161, "ATTRIBUTION / 02", "#d9f99d", "#1b2b22")]
    body += ['''<g filter="url(#shadow)"><rect x="66" y="170" width="208" height="254" rx="18" fill="#142a29" stroke="#5eead4" stroke-opacity=".35"/><rect x="526" y="170" width="208" height="254" rx="18" fill="#142a29" stroke="#d9f99d" stroke-opacity=".35"/></g>
    <rect x="88" y="193" width="164" height="125" rx="10" fill="#1b3733"/>
    <path d="M111 285c24-52 45-8 64-48s37 4 56-20" fill="none" stroke="#5eead4" stroke-width="4" stroke-linecap="round"/>
    <circle cx="111" cy="285" r="5" fill="#5eead4"/><circle cx="231" cy="217" r="5" fill="#d9f99d"/>
    <path d="M274 297h252" stroke="#33564c" stroke-width="2"/>
    <path d="M274 297C361 297 326 218 400 218s39 79 126 79" fill="none" stroke="url(#route)" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>''']
    body += [txt(90, 355, "SEEN", 12, "#5eead4", 750, spacing=1.8), txt(90, 385, "Ad exposure", 16, "#e8f1eb", 550), txt(552, 355, "CONNECTED", 12, "#d9f99d", 750, spacing=1.8), txt(552, 385, "Customer action", 16, "#e8f1eb", 550), shield(400, 218, .45, "#d9f99d", "#17302a"), '<circle cx="400" cy="297" r="10" fill="#d9f99d"/><circle cx="400" cy="297" r="24" fill="none" stroke="#d9f99d" stroke-opacity=".3"/>']
    for x, y, label in [(579, 230, "VISITS"), (638, 272, "SIGN-UPS"), (594, 313, "REVENUE")]:
        body += [f'<rect x="{x - 8}" y="{y - 14}" width="115" height="28" rx="14" fill="#1c342d"/>{txt(x + 4, y + 5, label, 9, "#c6d9ce", 700, spacing=.8)}']
    body += [txt(400, 500, "The story continues after the impression.", 18, "#e5efe9", 550, "middle"), txt(400, 531, "Transparent view-through attribution on every campaign.", 13, "#89a99c", 450, "middle")]
    save("02-clear-path-attribution", 800, 600, "".join(body), EDITORIAL)


DIMENSIONAL = '''
<filter id="shadow" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="24" stdDeviation="22" flood-color="#31245c" flood-opacity=".2"/></filter>
<filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="32"/></filter>
<linearGradient id="violet3" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ddd6fe"/><stop offset=".45" stop-color="#8b5cf6"/><stop offset="1" stop-color="#5b21b6"/></linearGradient>
<linearGradient id="blue3" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#cffafe"/><stop offset=".45" stop-color="#22d3ee"/><stop offset="1" stop-color="#0284c7"/></linearGradient>
<linearGradient id="coral3" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffedd5"/><stop offset=".5" stop-color="#fb923c"/><stop offset="1" stop-color="#e11d48"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffffff" stop-opacity=".92"/><stop offset="1" stop-color="#f5f3ff" stop-opacity=".7"/></linearGradient>
<linearGradient id="rise" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#8b5cf6"/><stop offset="1" stop-color="#06b6d4"/></linearGradient>
'''


def orb(cx, cy, r, gradient):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gradient})"/><ellipse cx="{cx - r * .25}" cy="{cy - r * .35}" rx="{r * .28}" ry="{r * .16}" fill="#fff" fill-opacity=".42" transform="rotate(-30 {cx} {cy})"/>'


def person(x, y, color, scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale})" filter="url(#shadow)"><circle cx="0" cy="-24" r="20" fill="{color}"/><path d="M-35 35c0-32 13-46 35-46s35 14 35 46Z" fill="{color}"/></g>'''


def set_three_hero():
    body = ['<rect width="1200" height="900" fill="#f5f3ff"/>', '<circle cx="1080" cy="120" r="260" fill="#cffafe" opacity=".55" filter="url(#soft)"/><circle cx="140" cy="790" r="240" fill="#fed7aa" opacity=".42" filter="url(#soft)"/>', pill(56, 48, 192, "03 / SHARED MOMENTUM", "#6d28d9", "#ede9fe"), txt(1144, 69, "YOUR AGENCY + MEDIAJEL", 11, "#7c6f9c", 700, "end", 1.4)]
    body += ['''<path d="M122 561C292 561 298 357 473 357h240c177 0 189-155 356-155" fill="none" stroke="#ded8f1" stroke-width="92" stroke-linecap="round"/>
    <path d="M122 561C292 561 298 357 473 357h240c177 0 189-155 356-155" fill="none" stroke="url(#rise)" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 13"/>''', orb(179, 515, 71, "coral3"), orb(1006, 187, 71, "blue3")]
    body += [txt(179, 626, "YOUR AGENCY", 12, "#7c2d12", 750, "middle", 1.4), txt(1006, 299, "MEDIAJEL", 12, "#155e75", 750, "middle", 1.4)]
    body += ['''<g filter="url(#shadow)"><rect x="288" y="246" width="624" height="434" rx="32" fill="url(#glass)" stroke="#fff" stroke-width="2"/>
    <rect x="316" y="274" width="568" height="48" rx="14" fill="#fff" fill-opacity=".75"/></g>
    <circle cx="342" cy="298" r="6" fill="#fb923c"/><circle cx="362" cy="298" r="6" fill="#a78bfa"/><circle cx="382" cy="298" r="6" fill="#22d3ee"/>''', pill(716, 283, 145, "YOUR BRAND", "#6d28d9", "#f3efff")]
    body += [txt(334, 373, "One offering. Two teams.", 27, "#312e81", 700), txt(334, 403, "A client-facing experience backed by managed media.", 13, "#7c7596", 450)]
    cards = [(334, 443, "CLIENT EXPERIENCE", "Self-service + reporting", "violet3"), (603, 443, "MEDIA OPERATIONS", "DSP + managed delivery", "blue3")]
    for x, y, title, sub, gradient in cards:
        body += [f'<rect x="{x}" y="{y}" width="245" height="133" rx="20" fill="#fff" fill-opacity=".75" stroke="#d8d2e9"/>', f'<rect x="{x + 18}" y="{y + 19}" width="38" height="38" rx="12" fill="url(#{gradient})"/>', chart_icon(x + 37, y + 39, "#ffffff"), txt(x + 18, y + 83, title, 9, "#6f6789", 750, spacing=.8), txt(x + 18, y + 108, sub, 12, "#3730a3", 600)]
    body += ['''<path d="M352 647h482" stroke="#ddd6fe"/><path d="M379 638v-18M455 638v-29M531 638v-22M607 638v-38M683 638v-45M759 638v-58" stroke="url(#rise)" stroke-width="18" stroke-linecap="round"/>
    <path d="m758 579 20-16 19 16" fill="none" stroke="#0891b2" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>''', orb(927, 627, 51, "violet3"), shield(927, 627, .65, "#ffffff", "#7c3aed"), txt(600, 789, "THE PARTNERSHIP BEHIND YOUR NEXT PHASE OF GROWTH", 12, "#7c6f9c", 700, "middle", 1.8)]
    save("03-shared-momentum-hero", 1200, 900, "".join(body), DIMENSIONAL)


def set_three_compliance():
    body = ['<rect width="800" height="600" fill="#f5f3ff"/>', '<circle cx="650" cy="80" r="180" fill="#cffafe" opacity=".5" filter="url(#soft)"/>', pill(40, 34, 160, "COMPLIANCE / 03", "#6d28d9", "#ede9fe")]
    body += ['''<path d="M164 314c0-151 102-213 236-213s236 62 236 213" fill="none" stroke="url(#violet3)" stroke-width="38" stroke-linecap="round" filter="url(#shadow)"/>
    <path d="M164 314h472" stroke="#8b5cf6" stroke-opacity=".14" stroke-width="2" stroke-dasharray="5 8"/>''', shield(400, 207, 1.05, "#ffffff", "#7c3aed"), txt(400, 278, "SUPPORTED AT EVERY STEP", 10, "#6d28d9", 750, "middle", 1.3)]
    steps = [(110, 390, "01", "PLAN", "coral3"), (285, 350, "02", "REVIEW", "violet3"), (460, 390, "03", "ALIGN", "blue3"), (635, 350, "04", "LAUNCH", "violet3")]
    for x, y, num, label, gradient in steps:
        body += [f'<g filter="url(#shadow)"><rect x="{x - 63}" y="{y - 47}" width="126" height="117" rx="24" fill="#fff" fill-opacity=".88"/></g>', f'<circle cx="{x}" cy="{y - 15}" r="18" fill="url(#{gradient})"/>', txt(x, y - 10, num, 11, "#fff", 750, "middle"), txt(x, y + 27, label, 10, "#514778", 750, "middle", 1.1), txt(x, y + 48, "with guidance", 10, "#948baa", 450, "middle")]
    body += [txt(400, 531, "Complex requirements. A supported way forward.", 16, "#6f668a", 500, "middle")]
    save("03-shared-momentum-compliance", 800, 600, "".join(body), DIMENSIONAL)


def set_three_attribution():
    body = ['<rect width="800" height="600" fill="#f5f3ff"/>', '<circle cx="95" cy="530" r="180" fill="#fed7aa" opacity=".38" filter="url(#soft)"/>', pill(40, 34, 163, "ATTRIBUTION / 03", "#6d28d9", "#ede9fe")]
    body += ['''<g filter="url(#shadow)"><rect x="72" y="156" width="226" height="276" rx="28" fill="url(#glass)" stroke="#fff" stroke-width="2"/><rect x="502" y="156" width="226" height="276" rx="28" fill="url(#glass)" stroke="#fff" stroke-width="2"/></g>''', orb(185, 245, 61, "coral3"), orb(615, 245, 61, "blue3")]
    body += [txt(185, 343, "EXPOSURE", 11, "#9a3412", 750, "middle", 1.4), txt(185, 372, "The ad is seen", 14, "#4c4568", 600, "middle"), chart_icon(615, 249, "#ffffff"), txt(615, 343, "OUTCOME", 11, "#155e75", 750, "middle", 1.4), txt(615, 372, "The story is measured", 14, "#4c4568", 600, "middle")]
    body += ['''<path d="M298 294h204" stroke="#d8d0ea" stroke-width="16" stroke-linecap="round"/><path d="M298 294h204" stroke="url(#rise)" stroke-width="4" stroke-linecap="round"/>
    <circle cx="400" cy="294" r="48" fill="url(#violet3)" filter="url(#shadow)"/><path d="m379 294 14 15 29-33" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>''', txt(400, 372, "VIEW-THROUGH", 10, "#6d28d9", 750, "middle", 1.2), txt(400, 391, "ATTRIBUTION", 10, "#6d28d9", 750, "middle", 1.2)]
    for x, w, label in [(258, 100, "VISITS"), (368, 110, "SIGN-UPS"), (488, 111, "REVENUE")]:
        body += [f'<rect x="{x}" y="472" width="{w}" height="32" rx="16" fill="#fff" stroke="#ded7ed"/>{txt(x + w / 2, 493, label, 9, "#71668e", 700, "middle", 1)}']
    body += [txt(400, 551, "Every campaign includes the measurement story.", 15, "#6f668a", 500, "middle")]
    save("03-shared-momentum-attribution", 800, 600, "".join(body), DIMENSIONAL)


def production_art():
    artwork = [
        ("02-clear-path-hero", "partner-clear-path", [pill(56, 48, 152, "02 / CLEAR PATH", "#d9f99d", "#1b2b22"), txt(1144, 69, "REGULATED ADVERTISING, NAVIGATED", 11, "#79958a", 650, "end", 1.4)]),
        ("02-clear-path-compliance", "partner-compliance", [pill(40, 34, 158, "COMPLIANCE / 02", "#d9f99d", "#1b2b22")]),
        ("01-signal-engine-attribution", "partner-attribution", []),
    ]
    for source_name, target_name, removals in artwork:
        source = (ROOT / f"{source_name}.svg").read_text()
        for removal in removals:
            source = source.replace(removal, "")
        if target_name == "partner-attribution":
            source = source.replace(pill(40, 34, 177, "ATTRIBUTION / 01"), pill(40, 34, 229, "VIEW-THROUGH ATTRIBUTION"))
            palette = {"#080f1d": "#090e1a", "#67e8f9": "#00baff", "#38bdf8": "#2a4eef", "#a78bfa": "#7240e9", "#c4b5fd": "#b7a4ff", "#86efac": "#ffbf06", "#10251f": "#2c2510"}
        else:
            palette = {"#0b1819": "#090e1a", "#9bc4b5": "#7186c8", "#5eead4": "#00baff", "#99f6e4": "#2a4eef", "#bef264": "#7240e9", "#d9f99d": "#7240e9", "#071112": "#070b18", "#f7fee7": "#e6f7ff", "#102524": "#141b34", "#162c2c": "#151d33", "#142a29": "#141d32", "#8ba69c": "#7280ad", "#d3ded8": "#dbe4f6", "#8aa399": "#7e8eae", "#89a99c": "#8291b2", "#ecf5ef": "#eef4ff", "#b8d8ca": "#a9b8d8", "#19302a": "#231b4a", "#17302a": "#231b4a", "#1b3733": "#17264a", "#1c342d": "#1d2645", "#c6d9ce": "#c6d1e8", "#e5efe9": "#e8efff", "#e8f1eb": "#e8efff", "#fbbf24": "#ffbf06"}
        for old, new in palette.items():
            source = source.replace(old, new)
        source = source.replace("Concept artwork for the MediaJel channel partner landing page.", "MediaJel channel partner platform illustration.")
        target = ROOT.parent / f"{target_name}.svg"
        target.write_text(source)
        subprocess.run(["sips", "-s", "format", "png", str(target), "--out", str(target.with_suffix(".png"))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def review_html():
    sets = [
        ("01", "Signal Engine", "Precise, technical, operational", "A systems-level view of MediaJel as the operating layer behind the agency. Best fit if the page should feel engineered, controlled, and infrastructure-led.", "01-signal-engine", "Cyan + violet on midnight", "Replace the current hero panel with a more visual operating-model story."),
        ("02", "Clear Path", "Editorial, assured, compliance-led", "A navigational metaphor turns fragmented requirements into a guided route. Best fit if regulatory expertise should become the immediate emotional hook.", "02-clear-path", "Mint + lime on deep forest", "Lead with the complexity MediaJel helps partners move through."),
        ("03", "Shared Momentum", "Warm, dimensional, partnership-led", "A lighter, more expressive agency-growth story. Best fit if the page should feel approachable and collaborative while retaining a premium technology aesthetic.", "03-shared-momentum", "Violet + cyan + coral on soft lavender", "Create contrast against the dark page with a bright, polished hero moment."),
    ]
    sections = []
    for number, title, strap, desc, slug, palette, use in sets:
        sections.append(f'''<section id="set-{number}"><div class="set-head"><div><span class="number">DIRECTION {number}</span><h2>{title}</h2><p class="strap">{strap}</p></div><span class="palette">{palette}</span></div><p class="desc">{desc}</p><div class="art"><figure class="hero"><img src="{slug}-hero.png" alt="{title} hero concept"><figcaption>Hero / 4:3</figcaption></figure><div class="support"><figure><img src="{slug}-compliance.png" alt="{title} compliance concept"><figcaption>Compliance / supporting section</figcaption></figure><figure><img src="{slug}-attribution.png" alt="{title} attribution concept"><figcaption>Attribution / supporting section</figcaption></figure></div></div><p class="use"><strong>Suggested role:</strong> {use}</p></section>''')
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Channel Partner Graphics — Concept Review</title><style>
    *{{box-sizing:border-box}}body{{margin:0;background:#080d18;color:#f8fafc;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}main{{width:min(1380px,calc(100% - 48px));margin:auto}}header{{padding:70px 0 42px;border-bottom:1px solid #243047}}.kicker,.number{{color:#67e8f9;font-size:11px;font-weight:750;letter-spacing:1.8px}}h1{{max-width:850px;margin:16px 0;font-size:clamp(40px,6vw,72px);line-height:1;letter-spacing:-3px}}header p{{max-width:740px;color:#a3b1c8;font-size:17px;line-height:1.7}}nav{{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}}nav a{{padding:11px 15px;border:1px solid #334155;border-radius:9px;color:#cbd5e1;text-decoration:none;font-size:13px}}section{{padding:70px 0;border-bottom:1px solid #243047}}.set-head{{display:flex;align-items:end;justify-content:space-between;gap:30px}}h2{{margin:9px 0 4px;font-size:42px;letter-spacing:-1.5px}}.strap{{margin:0;color:#cbd5e1;font-size:17px}}.palette{{color:#94a3b8;font-size:12px}}.desc{{max-width:820px;color:#94a3b8;line-height:1.7}}.art{{display:grid;grid-template-columns:1.45fr 1fr;gap:20px;margin-top:30px}}.support{{display:grid;gap:20px}}figure{{margin:0}}img{{display:block;width:100%;height:100%;object-fit:cover;border:1px solid #ffffff18;border-radius:16px;box-shadow:0 24px 65px #0005}}figcaption{{margin-top:9px;color:#64748b;font-size:11px;text-transform:uppercase;letter-spacing:1.1px}}.hero img{{aspect-ratio:4/3}}.support img{{aspect-ratio:4/3}}.use{{margin-top:26px;color:#94a3b8;font-size:13px}}.use strong{{color:#cbd5e1}}footer{{padding:35px 0 65px;color:#64748b;font-size:12px}}@media(max-width:850px){{.art{{grid-template-columns:1fr}}.set-head{{align-items:start;flex-direction:column}}.support{{grid-template-columns:1fr 1fr}}}}@media(max-width:550px){{main{{width:calc(100% - 28px)}}.support{{grid-template-columns:1fr}}header{{padding-top:45px}}h1{{letter-spacing:-2px}}}}
    </style></head><body><main><header><span class="kicker">MEDIAJEL ENGINEERING / CHANNEL PARTNERS</span><h1>Three ways to make the partnership visible.</h1><p>Nine original, editable graphics exploring three art directions. All copy inside the artwork reflects the current offer: MediaJel manages media through our DSP and supply connections, compliance is part of delivery, and view-through attribution is included on every campaign.</p><nav><a href="#set-01">01 — Signal Engine</a><a href="#set-02">02 — Clear Path</a><a href="#set-03">03 — Shared Momentum</a></nav></header>{''.join(sections)}<footer>Concept review · SVG source and PNG exports included for every composition.</footer></main></body></html>'''
    (ROOT / "review.html").write_text(page)


def contact_sheet():
    width = 1800
    margin = 56
    header = 220
    row_height = 760
    canvas = Image.new("RGB", (width, header + row_height * 3 + 60), "#080d18")
    draw = ImageDraw.Draw(canvas)
    regular = "/System/Library/Fonts/Helvetica.ttc"
    bold = "/System/Library/Fonts/Helvetica.ttc"
    title_font = ImageFont.truetype(bold, 56, index=1)
    h2_font = ImageFont.truetype(bold, 34, index=1)
    label_font = ImageFont.truetype(bold, 14, index=1)
    body_font = ImageFont.truetype(regular, 20)
    small_font = ImageFont.truetype(regular, 15)
    draw.text((margin, 45), "CHANNEL PARTNER / GRAPHIC DIRECTIONS", font=label_font, fill="#67e8f9")
    draw.text((margin, 80), "Three visual systems. Nine original graphics.", font=title_font, fill="#f8fafc")
    draw.text((margin, 157), "Hero, compliance, and attribution concepts for the MediaJel partner landing page.", font=body_font, fill="#94a3b8")
    names = [("01", "Signal Engine", "Precise / technical / operational", "01-signal-engine"), ("02", "Clear Path", "Editorial / assured / compliance-led", "02-clear-path"), ("03", "Shared Momentum", "Warm / dimensional / partnership-led", "03-shared-momentum")]
    for row, (num, title, strap, slug) in enumerate(names):
        y = header + row * row_height
        draw.text((margin, y + 4), f"DIRECTION {num}", font=label_font, fill="#67e8f9")
        draw.text((margin, y + 29), title, font=h2_font, fill="#f8fafc")
        draw.text((margin + 340, y + 42), strap, font=small_font, fill="#94a3b8")
        positions = [(margin, y + 94, 720, 540, "hero"), (margin + 748, y + 94, 392, 294, "compliance"), (margin + 748, y + 420, 392, 294, "attribution")]
        for x, iy, w, h, kind in positions:
            im = Image.open(ROOT / f"{slug}-{kind}.png").convert("RGB")
            im.thumbnail((w, h), Image.Resampling.LANCZOS)
            canvas.paste(im, (x, iy))
            draw.text((x, iy + h + 10), kind.upper(), font=label_font, fill="#64748b")
        notes_x = margin + 1168
        notes_y = y + 105
        notes = {
            "01": ["MediaJel as the operating", "layer behind the agency.", "", "Systems thinking", "Managed media engine", "Technical confidence"],
            "02": ["A guided route through", "regulatory complexity.", "", "Compliance first", "Distinctive editorial style", "Calm, assured expertise"],
            "03": ["Two teams creating", "shared agency growth.", "", "Warm and approachable", "Premium dimensional style", "Bright page contrast"],
        }[num]
        for i, line in enumerate(notes):
            draw.text((notes_x, notes_y + i * 35), line, font=body_font if i < 2 else small_font, fill="#cbd5e1" if i < 2 else "#7f8da5")
    canvas.save(ROOT / "contact-sheet.png", optimize=True)


def main():
    set_one_hero()
    set_one_compliance()
    set_one_attribution()
    set_two_hero()
    set_two_compliance()
    set_two_attribution()
    set_three_hero()
    set_three_compliance()
    set_three_attribution()
    production_art()
    for source in sorted(ROOT.glob("*.svg")):
        subprocess.run(["sips", "-s", "format", "png", str(source), "--out", str(source.with_suffix(".png"))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    review_html()
    contact_sheet()


if __name__ == "__main__":
    main()
