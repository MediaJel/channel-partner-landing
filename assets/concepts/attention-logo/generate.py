from html import escape
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
CYAN = "#00baff"
VIOLET = "#7240e9"
YELLOW = "#ffbf06"
NAVY = "#090e1a"
WHITE = "#f8fafc"
MUTED = "#a3b1c8"
FONT = "Inter, Helvetica Neue, Arial, sans-serif"


DEFS = '''
<linearGradient id="brand" x1="12" y1="18" x2="116" y2="110" gradientUnits="userSpaceOnUse">
  <stop stop-color="#00baff"/><stop offset="1" stop-color="#7240e9"/>
</linearGradient>
<linearGradient id="wordmark" x1="0" y1="0" x2="1" y2="0">
  <stop stop-color="#00baff"/><stop offset="1" stop-color="#a88bff"/>
</linearGradient>
'''


def label(x, y, value, size=16, fill=WHITE, weight=500, spacing=0, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(value)}</text>'


def focus(color="url(#brand)", node=YELLOW):
    return f'''<circle cx="64" cy="64" r="47" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round" stroke-dasharray="220 76" transform="rotate(-42 64 64)"/>
    <circle cx="64" cy="64" r="28" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round" stroke-dasharray="112 64" transform="rotate(138 64 64)"/>
    <circle cx="64" cy="64" r="9" fill="{color}"/><circle cx="102" cy="26" r="7" fill="{node}"/>'''


def monogram(color="url(#brand)", node=YELLOW):
    return f'''<path d="M22 105 52 32Q64 7 76 32l30 73" fill="none" stroke="{color}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M41 77h46" fill="none" stroke="{color}" stroke-width="11" stroke-linecap="round"/>
    <circle cx="64" cy="77" r="7" fill="{node}"/>'''


def path(color="url(#brand)", node=YELLOW):
    return f'''<path d="M99 29C88 15 71 14 55 18 39 22 29 31 31 43c2 13 17 16 33 17 18 2 33 7 33 22 0 18-20 29-42 26-17-2-27-10-33-20" fill="none" stroke="{color}" stroke-width="12" stroke-linecap="round"/>
    <circle cx="99" cy="29" r="8" fill="{CYAN if color == 'url(#brand)' else color}"/><circle cx="64" cy="60" r="7" fill="{VIOLET if color == 'url(#brand)' else color}"/><circle cx="22" cy="88" r="8" fill="{node}"/>'''


def waveform(color="url(#brand)", node=YELLOW):
    bars = [(22, 18), (36, 36), (50, 56), (64, 78), (78, 56), (92, 36), (106, 18)]
    parts = []
    for x, height in bars:
        bar_color = node if x == 64 and color == "url(#brand)" else color
        parts.append(f'<path d="M{x} {64 - height / 2}v{height}" stroke="{bar_color}" stroke-width="9" stroke-linecap="round"/>')
    return "".join(parts)


CONCEPTS = [
    ("01", "focus", "Focus", "A measured point of attention.", "Focus, signals, and a clear center.", focus),
    ("02", "a-signal", "A / Signal", "An initial built to become iconic.", "The A frame holds the signal.", monogram),
    ("03", "clear-path", "Clear Path", "From attention to outcome.", "An S-shaped journey with proof points.", path),
    ("04", "waveform", "Waveform", "A direct expression of Signals.", "Seven bars form an abstract field.", waveform),
]


def document(name, width, height, body, description, background=None):
    backdrop = f'<rect width="{width}" height="{height}" fill="{background}"/>' if background else ""
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(name.replace("-", " "))}</title><desc id="desc">{escape(description)}</desc><defs>{DEFS}</defs>{backdrop}{body}</svg>'''
    target = ROOT / f"{name}.svg"
    target.write_text(source)
    subprocess.run(["sips", "-s", "format", "png", str(target), "--out", str(target.with_suffix(".png"))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def icon_at(icon, x, y, scale=1, color="url(#brand)", node=YELLOW):
    return f'<g transform="translate({x} {y}) scale({scale})">{icon(color, node)}</g>'


def lockup_body(icon):
    return "".join([
        icon_at(icon, 55, 65, 1.65),
        label(305, 177, "Attention", 72, WHITE, 720, -2),
        label(615, 177, "Signals", 72, "url(#wordmark)", 430, -2),
        label(310, 224, "MEASUREMENT & ATTRIBUTION", 15, MUTED, 600, 4),
    ])


def card(x, y, number, name, headline, detail, icon):
    parts = [f'<g transform="translate({x} {y})">', '<rect width="940" height="530" rx="28" fill="#10192b" stroke="#25314a"/>']
    parts += [label(38, 51, number, 14, CYAN, 750, 2), label(88, 53, name, 30, WHITE, 680, -.5), label(38, 88, headline, 18, MUTED, 450)]
    parts += [icon_at(icon, 52, 132, 1.35), label(265, 224, "Attention", 54, WHITE, 720, -1.5), label(503, 224, "Signals", 54, "url(#wordmark)", 430, -1.5)]
    parts += [label(269, 263, "MEASUREMENT & ATTRIBUTION", 11, MUTED, 600, 3)]
    parts += ['<rect x="38" y="335" width="194" height="139" rx="18" fill="#f8fafc"/>', icon_at(icon, 86, 350, .85, "#111a2e", "#111a2e")]
    parts += ['<rect x="250" y="335" width="194" height="139" rx="18" fill="#080d17" stroke="#25314a"/>', icon_at(icon, 299, 351, .82)]
    parts += [label(477, 365, "ONE COLOR", 11, MUTED, 700, 1.6), label(565, 365, "SMALL SIZE", 11, MUTED, 700, 1.6)]
    parts += ['<rect x="477" y="383" width="56" height="56" rx="12" fill="#f8fafc"/>', icon_at(icon, 481, 387, .375, "#111a2e", "#111a2e"), icon_at(icon, 565, 387, .375)]
    parts += [label(650, 404, detail, 16, MUTED, 450), label(650, 433, "Icon + horizontal lockup", 14, "#71809e", 450), '</g>']
    return "".join(parts)


def main():
    for number, slug, name, headline, detail, icon in CONCEPTS:
        document(f"{number}-{slug}-icon", 256, 256, icon_at(icon, 0, 0, 2), f"Attention Signals {name} icon concept")
        document(f"{number}-{slug}-lockup", 1200, 360, lockup_body(icon), f"Attention Signals {name} horizontal logo concept", NAVY)

    body = [label(60, 57, "ATTENTION SIGNALS / BRAND EXPLORATION", 14, CYAN, 750, 2.4), label(60, 116, "Four standalone brand directions", 48, WHITE, 700, -1.4)]
    body += [label(60, 153, "Simple geometry, product meaning, and a wordmark that can stand on its own.", 20, MUTED, 450)]
    positions = [(60, 195), (1040, 195), (60, 755), (1040, 755)]
    for position, concept in zip(positions, CONCEPTS):
        number, slug, name, headline, detail, icon = concept
        body.append(card(*position, number, name, headline, detail, icon))
    body += [label(60, 1345, "Brand color: MediaJel cyan + violet, with a measured yellow signal point.", 16, MUTED, 450), label(60, 1375, "Each direction includes an icon, horizontal lockup, one-color treatment, and small-size proof.", 16, "#71809e", 450)]
    document("attention-logo-concepts", 2040, 1420, "".join(body), "Four standalone Attention Signals logo concepts", "#060a13")


if __name__ == "__main__":
    main()
