"""Generate the two self-contained README header illustrations."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
THEMES = {
    "light": ("#f0f5ef", "#d9eae1", "#102a26", "#315b51", "#6c9387", "#087c67", "#a74329"),
    "dark": ("#101c20", "#172f30", "#edf8ee", "#add4c6", "#587e78", "#a1f0ce", "#ffac8b"),
}
NODES = [(563, 100), (596, 54), (601, 146), (641, 95), (656, 39),
         (649, 168), (709, 66), (715, 132), (771, 105), (817, 52),
         (839, 111), (806, 163), (887, 70), (887, 143), (923, 105)]
EDGES = [(0,1),(0,2),(0,3),(1,3),(1,4),(2,3),(2,5),(3,4),(3,5),
         (3,6),(3,7),(4,6),(5,7),(6,7),(6,8),(7,8),(8,9),(8,10),
         (8,11),(9,10),(9,12),(10,12),(10,13),(11,10),(11,13),
         (12,14),(13,14)]


def path(indices):
    points = [NODES[i] for i in indices]
    data = f"M{points[0][0]} {points[0][1]}"
    for (x, y), (nx, ny) in zip(points, points[1:]):
        middle = (x + nx) / 2
        data += f" C{middle} {y} {middle} {ny} {nx} {ny}"
    return data


def render(colors, animate=True):
    bg, wash, ink, text, wire, signal, warm = colors
    edges = "".join(f'<path d="{path(pair)}"/>' for pair in EDGES)
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{5 if i in {0,3,8,10,14} else 3}"/>'
        for i, (x, y) in enumerate(NODES)
    )
    pulses = ""
    for route, color, begin in [
        ((0,3,6,8,9,12,14), signal, "0s"),
        ((0,2,5,7,8,11,13,14), warm, "1.5s"),
        ((1,4,6,8,10,13,14), signal, "3s"),
    ]:
        pulses += f"""<circle class="pulse" r="4" fill="{color}">
        <animateMotion path="{path(route)}" begin="{begin}" dur="4.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.13;.75;1"
          begin="{begin}" dur="4.8s" repeatCount="indefinite"/>
        </circle>"""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 212" width="960" height="212" role="img" aria-labelledby="title desc">
<title id="title">Ethan Yiu</title>
<desc id="desc">Pulses travel along a schematic network inspired by Synapse.</desc>
<style>.pulse {{opacity:0}} @media (prefers-reduced-motion: reduce) {{.pulse {{display:none}}}}</style>
<defs>
  <linearGradient id="wash"><stop stop-color="{bg}"/><stop offset="1" stop-color="{wash}"/></linearGradient>
  <pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r="1" fill="{wire}" opacity=".25"/>
  </pattern>
</defs>
<rect x=".5" y=".5" width="959" height="211" rx="18" fill="url(#wash)" stroke="{wire}"/>
<rect x="532" y="19" width="404" height="174" fill="url(#grid)"/>
<path d="M47 48h27m7 0h8" stroke="{warm}" stroke-width="3" stroke-linecap="round"/>
<text x="46" y="119" fill="{ink}" font-size="67" font-weight="700" letter-spacing="-2" font-family="system-ui, sans-serif">Ethan Yiu</text>
<text x="49" y="153" fill="{text}" font-size="17" font-family="ui-monospace, monospace">UNIVERSITY OF WATERLOO</text>
<path d="M515 28v156" stroke="{wire}" opacity=".55" stroke-dasharray="2 5"/>
<g stroke="{wire}" opacity=".74" fill="none">{edges}</g>
<g stroke="{signal}" stroke-width="1.5" fill="{bg}">{nodes}</g>
{pulses if animate else ''}
</svg>
'''


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for theme, colors in THEMES.items():
        (ASSETS / f"header-{theme}.svg").write_text(render(colors), encoding="utf-8")
        (ASSETS / f"header-{theme}-still.svg").write_text(render(colors, animate=False), encoding="utf-8")
