from pathlib import Path
from html import escape
import subprocess

ROOT = Path(__file__).resolve().parent.parent


def text(x, y, value, size=16, fill="#f8fafc", weight=500, anchor="start", spacing=0):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(value)}</text>'


def pill(x, y, width, label, color="#00baff", background="#111a2e"):
    return f'<g><rect x="{x}" y="{y}" width="{width}" height="32" rx="16" fill="{background}" stroke="{color}" stroke-opacity=".35"/><circle cx="{x + 17}" cy="{y + 16}" r="3.5" fill="{color}"/>{text(x + 29, y + 21, label, 10, color, 750, spacing=1.3)}</g>'


def eye(x, y, scale=1, color="#00baff"):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5">
      <path d="M-43 0C-22-27 22-27 43 0 22 27-22 27-43 0Z"/><circle r="14"/><circle r="5" fill="{color}" stroke="none"/>
    </g>'''


def article(x, y, scale=1, color="#a88bff"):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2">
      <rect x="-25" y="-33" width="50" height="66" rx="5"/><path d="M-14-19h28M-14-7h28M-14 5h20M-14 17h25"/>
    </g>'''


def outcome(x, y, scale=1, color="#ffbf06"):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
      <path d="M-29 27v-54M-29 27h58"/><path d="m-19 12 14-15 12 7 20-25"/><path d="M15-21h12v12"/>
    </g>'''


def grid(width, height):
    paths = []
    for x in range(0, width + 1, 60):
        paths.append(f'<path d="M{x} 0v{height}"/>')
    for y in range(0, height + 1, 60):
        paths.append(f'<path d="M0 {y}h{width}"/>')
    return f'<g stroke="#94a3b8" stroke-opacity=".055">{"".join(paths)}</g>'


def panel(x, y, width, height, title, subtitle, accent, icon):
    return f'''<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="20" fill="#111a2e" stroke="{accent}" stroke-opacity=".28"/>
    <rect x="{x + 22}" y="{y + 24}" width="54" height="54" rx="16" fill="{accent}" fill-opacity=".1" stroke="{accent}" stroke-opacity=".2"/>
    {icon(x + 49, y + 51, .55, accent)}
    {text(x + 24, y + 111, title, 18, "#f1f5f9", 650)}{text(x + 24, y + 139, subtitle, 12, "#8c9bb5", 450)}</g>'''


DEFS = '''
<filter id="shadow" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="20" stdDeviation="20" flood-color="#020617" flood-opacity=".45"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="campaign" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#00baff"/><stop offset="1" stop-color="#7240e9"/></linearGradient>
<linearGradient id="content" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#a88bff"/><stop offset="1" stop-color="#ffbf06"/></linearGradient>
<linearGradient id="familyWarm" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#ff3e6c"/><stop offset="1" stop-color="#f9a428"/></linearGradient>
<radialGradient id="blueHalo"><stop stop-color="#00baff" stop-opacity=".17"/><stop offset="1" stop-color="#00baff" stop-opacity="0"/></radialGradient>
<radialGradient id="violetHalo"><stop stop-color="#7240e9" stop-opacity=".18"/><stop offset="1" stop-color="#7240e9" stop-opacity="0"/></radialGradient>
'''


def campaign_icon(x, y, scale, color):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5"><rect x="-30" y="-24" width="60" height="48" rx="6"/><path d="m-18 10 12-13 10 8 15-19"/><circle cx="19" cy="-14" r="3" fill="{color}" stroke="none"/></g>'''


def decision_icon(x, y, scale, color):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round"><path d="M-29 25v-50M-29 25h58"/><path d="M-17 15v-13M0 15v-27M17 15v-39" stroke-width="7"/></g>'''


def tag_icon(x, y, scale, color):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m-9-25-18 25h15l-6 25L3-3h-15l12-22Z"/></g>'''


def save(name, width, height, body):
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc"><title id="title">{name.replace("-", " ")}</title><desc id="desc">Attention Signals and Content Impact measurement illustration.</desc><defs>{DEFS}</defs>{body}</svg>'''
    target = ROOT / f"{name}.svg"
    target.write_text(source)
    subprocess.run(["sips", "-s", "format", "png", str(target), "--out", str(target.with_suffix(".png"))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def hero():
    body = ['<rect width="1200" height="900" fill="#090e1a"/>', grid(1200, 900), '<ellipse cx="410" cy="290" rx="400" ry="300" fill="url(#blueHalo)"/><ellipse cx="820" cy="650" rx="400" ry="300" fill="url(#violetHalo)"/>', pill(54, 45, 244, "ATTENTION SIGNALS / SOFTWARE", "#1b1b1b", "url(#familyWarm)")]
    body += [text(55, 161, "FOR ADVERTISERS", 12, "#00baff", 750, spacing=1.8), text(55, 511, "CONTENT IMPACT", 12, "#a8b1ff", 750, spacing=1.8)]
    body += [panel(55, 190, 280, 182, "Your campaign", "Existing DSP + trading team", "#00baff", campaign_icon), panel(460, 190, 280, 182, "Attention insight", "Creative · placement · audience", "#7240e9", eye), panel(865, 190, 280, 182, "Media decision", "Compare and optimize", "#ffbf06", decision_icon)]
    body += [panel(55, 540, 280, 182, "Your content", "Articles · posts · sponsorships", "#a88bff", article), panel(460, 540, 280, 182, "Reader journey", "Connected by MediaJel’s tag", "#7240e9", tag_icon), panel(865, 540, 280, 182, "Customer action", "Visit · sign-up · purchase", "#ffbf06", outcome)]
    body += ['''<path d="M335 281h125M740 281h125" stroke="url(#campaign)" stroke-width="3"/><path d="M335 631h125M740 631h125" stroke="url(#content)" stroke-width="3"/>
    <g fill="#00baff" filter="url(#glow)"><circle cx="398" cy="281" r="4"/><circle cx="803" cy="281" r="4" fill="#7240e9"/></g><g fill="#a88bff" filter="url(#glow)"><circle cx="398" cy="631" r="4"/><circle cx="803" cy="631" r="4" fill="#ffbf06"/></g>
    <path d="m442 273 14 8-14 8M847 273l14 8-14 8M442 623l14 8-14 8M847 623l14 8-14 8" fill="none" stroke="#a3b1c8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>''']
    body += [text(600, 823, "SEE THE SIGNAL. UNDERSTAND THE OUTCOME.", 12, "#71809e", 700, "middle", 2)]
    save("attention-signals-hero", 1200, 900, "".join(body))


def content_impact():
    body = ['<rect width="900" height="650" fill="#090e1a"/>', grid(900, 650), '<ellipse cx="450" cy="310" rx="400" ry="290" fill="url(#violetHalo)"/>', pill(42, 35, 169, "CONTENT IMPACT", "#a88bff", "#17152b")]
    body += ['''<g filter="url(#shadow)"><rect x="58" y="135" width="242" height="342" rx="24" fill="#111a2e" stroke="#a88bff" stroke-opacity=".3"/><rect x="600" y="135" width="242" height="342" rx="24" fill="#111a2e" stroke="#ffbf06" stroke-opacity=".3"/></g>
    <rect x="82" y="161" width="194" height="116" rx="12" fill="#1b1c39"/>''', article(179, 219, .9, "#b7a4ff"), text(88, 320, "ON YOUR SITE", 10, "#a88bff", 750, spacing=1.4), text(88, 352, "Article or sponsored story", 16, "#f1f5f9", 600), text(88, 384, "A person reads your content.", 12, "#8c9bb5", 450)]
    body += [outcome(721, 213, 1.1, "#ffbf06"), text(628, 320, "ON ANOTHER SITE", 10, "#ffbf06", 750, spacing=1.4), text(628, 352, "A meaningful action", 16, "#f1f5f9", 600), text(628, 384, "Visit · sign-up · purchase", 12, "#8c9bb5", 450)]
    body += ['''<path d="M300 306C386 306 375 226 450 226s64 80 150 80" fill="none" stroke="#273149" stroke-width="16" stroke-linecap="round"/><path d="M300 306C386 306 375 226 450 226s64 80 150 80" fill="none" stroke="url(#content)" stroke-width="3" stroke-dasharray="3 10" stroke-linecap="round"/>
    <circle cx="450" cy="226" r="42" fill="#17152b" stroke="#a88bff" stroke-opacity=".6"/>''', tag_icon(450, 226, .8, "#b7a4ff"), text(450, 306, "MEDIAJEL TAG", 10, "#b7a4ff", 750, "middle", 1.3), text(450, 332, "connects the journey", 12, "#8c9bb5", 450, "middle"), text(450, 551, "Show sponsors what their audience went on to do.", 17, "#e2e8f0", 550, "middle"), text(450, 580, "Evidence for content sales, renewals, and upsells.", 13, "#71809e", 450, "middle")]
    save("content-impact-journey", 900, 650, "".join(body))


if __name__ == "__main__":
    hero()
    content_impact()
