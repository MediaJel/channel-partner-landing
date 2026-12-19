from html import escape
from pathlib import Path
import subprocess

ASSETS = Path(__file__).resolve().parents[2]
CONCEPTS = Path(__file__).resolve().parent
FONT = "Inter, Helvetica Neue, Arial, sans-serif"
NAVY = "#090e1a"
WHITE = "#f8fafc"
MUTED = "#a3b1c8"
CYAN = "#00baff"

DEFS = '''
<linearGradient id="signal" x1="18" y1="0" x2="111" y2="0" gradientUnits="userSpaceOnUse">
  <stop stop-color="#00baff"/><stop offset=".48" stop-color="#168cf4"/><stop offset="1" stop-color="#7240e9"/>
</linearGradient>
<linearGradient id="wordmark" x1="0" y1="0" x2="1" y2="0">
  <stop stop-color="#00baff"/><stop offset="1" stop-color="#a88bff"/>
</linearGradient>
'''


def text(x, y, value, size, fill, weight=500, spacing=0):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}">{escape(value)}</text>'


def symbol(mono=None):
    bars = [(22, 18), (36, 36), (50, 56), (64, 78), (78, 56), (92, 36), (106, 18)]
    parts = []
    for x, height in bars:
        fill = mono or ("#ffbf06" if x == 64 else "url(#signal)")
        parts.append(f'<rect x="{x - 4.5}" y="{64 - height / 2}" width="9" height="{height}" rx="4.5" fill="{fill}"/>')
    return "".join(parts)


def lockup(foreground=WHITE, secondary=MUTED):
    return ''.join([
        '<g transform="translate(25 32) scale(1.4)">', symbol(), '</g>',
        text(245, 112, "Attention", 62, foreground, 720, -1.5),
        text(520, 112, "Signals", 62, "url(#wordmark)", 430, -1.5),
        text(248, 158, "MEASUREMENT & ATTRIBUTION", 12, secondary, 600, 3.3),
    ])


def save(path, width, height, body, description, background=None, png=True):
    backdrop = f'<rect width="{width}" height="{height}" fill="{background}"/>' if background else ""
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc"><title id="title">Attention Signals</title><desc id="desc">{escape(description)}</desc><defs>{DEFS}</defs>{backdrop}{body}</svg>'''
    path.write_text(source)
    if png:
        subprocess.run(["sips", "-s", "format", "png", str(path), "--out", str(path.with_suffix(".png"))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def main():
    save(ASSETS / "attention-signals-symbol.svg", 256, 256, f'<g transform="scale(2)">{symbol()}</g>', "Attention Signals waveform symbol")
    save(ASSETS / "attention-signals-symbol-mono.svg", 256, 256, f'<g transform="scale(2)">{symbol(NAVY)}</g>', "Attention Signals monochrome symbol")
    save(ASSETS / "attention-signals-symbol-mono-white.svg", 256, 256, f'<g transform="scale(2)">{symbol(WHITE)}</g>', "Attention Signals white monochrome symbol", png=False)
    save(ASSETS / "attention-signals-favicon.svg", 128, 128, symbol(), "Attention Signals favicon", png=False)
    save(ASSETS / "attention-signals-logo.svg", 860, 240, lockup(), "Attention Signals horizontal logo for dark backgrounds")
    save(ASSETS / "attention-signals-logo-on-light.svg", 860, 240, lockup(NAVY, "#52627e"), "Attention Signals horizontal logo for light backgrounds")

    preview = [text(60, 58, "WAVEFORM / FINAL DIRECTION", 14, CYAN, 750, 2.2), text(60, 116, "Attention Signals", 48, WHITE, 700, -1.3), text(60, 153, "A standalone identity built around the signal itself.", 20, MUTED, 450)]
    preview += ['<rect x="60" y="190" width="1480" height="370" rx="28" fill="#10192b" stroke="#25314a"/>', '<g transform="translate(210 225) scale(1.35)">', lockup(), '</g>']
    preview += ['<rect x="60" y="600" width="920" height="370" rx="28" fill="#f8fafc"/>', '<g transform="translate(115 675) scale(.92)">', lockup(NAVY, "#52627e"), '</g>']
    preview += ['<rect x="1020" y="600" width="520" height="370" rx="28" fill="#10192b" stroke="#25314a"/>', '<g transform="translate(1100 665) scale(1.8)">', symbol(), '</g>']
    preview += ['<rect x="1350" y="704" width="96" height="96" rx="20" fill="#f8fafc"/>', '<g transform="translate(1364 718) scale(.53125)">', symbol(NAVY), '</g>', text(1350, 842, "ONE COLOR", 11, MUTED, 700, 1.5)]
    preview += ['<g transform="translate(1368 879) scale(.25)">', symbol(), '</g>', text(1100, 938, "SYMBOL / FAVICON / SMALL SIZE", 11, MUTED, 700, 1.5)]
    preview += [text(60, 1035, "Seven rounded bars. One clear center. Cyan to violet with a measured yellow signal.", 16, MUTED, 450)]
    save(CONCEPTS / "waveform-final-preview.svg", 1600, 1080, "".join(preview), "Final Attention Signals Waveform logo system", "#060a13")


if __name__ == "__main__":
    main()
