from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "profile"
INK, PANEL, WHITE, SOFT = "#0a0b10", "#11131b", "#f0f2ff", "#b0b9d0"
VIOLET, CYAN, GREEN, GOLD = "#ad91ff", "#54d9ef", "#48e599", "#ffcd71"
LINE = "#292e42"
MONO = "Consolas,DejaVu Sans Mono,monospace"
SANS = "Segoe UI,Arial,sans-serif"


def rect(x, y, w, h, fill=PANEL, radius=0, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'


def label(x, y, value, size=17, color=WHITE, weight=400, mono=False, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def tags(items, x, y, color=VIOLET, size=14):
    output = ""
    for item in items:
        w = round(len(item) * size * .62) + 22
        output += rect(x, y, w, 28, color + "12", 14, color + "66")
        output += label(x+w/2, y+19, item, size, color, 600, True, "middle")
        x += w + 7
    return output


def save(name, title, body, height, width=880, bg=PANEL):
    base = rect(1, 1, width-2, height-2, bg, 14, LINE) if bg else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">
<title>{escape(title)}</title>
<style>
.cursor{{animation:blink 1.1s step-end infinite}}
@keyframes blink{{50%{{opacity:0}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
{base}{body}
</svg>
"""
    OUT.mkdir(exist_ok=True)
    (OUT / (name + ".svg")).write_text(svg, encoding="utf-8", newline="\n")
    return title
