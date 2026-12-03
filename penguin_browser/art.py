"""Waddles art pack — flat vector illustrations built from one consistent
character sheet, so every pose shares the same proportions and palette.

Style rules (deliberately simple, not AI-generic):
- one smooth egg body, head merged into the silhouette
- face anchored in the upper third, features centred on one axis
- flat fills only, no outlines except tiny facial details
- every pose grounded on a soft shadow, sitting poses on the yellow perch
"""
from math import cos, sin

INK = "#2b333b"
ORANGE = "#ff9a3c"
ORANGE_DEEP = "#e8721c"
BELLY = "#ffffff"
YELLOW = "#ffd54f"
CHEEK = "#ffb9a3"
SKY_DEEP = "#a8d8ee"
LEATHER = "#8d6e63"
LEATHER_DEEP = "#5d4037"
SHADOW = "#1d252b"


def _star_points(cx, cy, outer, inner, points=5, rotation=-90):
    coords = []
    for i in range(points * 2):
        r = outer if i % 2 == 0 else inner
        a = (rotation + i * 180 / points) * 3.14159 / 180
        coords.append(f"{cx + r * cos(a):.1f},{cy + r * sin(a):.1f}")
    return " ".join(coords)


# ---------------------------------------------------------------- sitting pose

def penguin_sitting(size: int = 200) -> str:
    """Meditating Waddles on his yellow perch."""
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 200 200">
  <ellipse cx="100" cy="176" rx="66" ry="16" fill="{YELLOW}"/>
  <ellipse cx="100" cy="174" rx="42" ry="9" fill="{INK}" opacity="0.10"/>
  <ellipse cx="100" cy="116" rx="58" ry="62" fill="{INK}"/>
  <ellipse cx="100" cy="132" rx="36" ry="40" fill="{BELLY}"/>
  <ellipse cx="82" cy="140" rx="10" ry="21" fill="{INK}" transform="rotate(26 82 140)"/>
  <ellipse cx="118" cy="140" rx="10" ry="21" fill="{INK}" transform="rotate(-26 118 140)"/>
  <ellipse cx="83" cy="177" rx="12" ry="6" fill="{ORANGE}"/>
  <ellipse cx="117" cy="177" rx="12" ry="6" fill="{ORANGE}"/>
  <path d="M54,82 Q100,40 146,82 Q100,64 54,82 Z" fill="{ORANGE}"/>
  <path d="M56,80 Q100,63 144,80" stroke="{ORANGE_DEEP}" stroke-width="9"
        fill="none" stroke-linecap="round"/>
  <circle cx="100" cy="47" r="9" fill="{BELLY}"/>
  <path d="M72,92 q9,-9 17,0" stroke="{INK}" stroke-width="4.5"
        fill="none" stroke-linecap="round"/>
  <path d="M111,92 q9,-9 17,0" stroke="{INK}" stroke-width="4.5"
        fill="none" stroke-linecap="round"/>
  <path d="M91,97 L109,97 Q100,108 91,97 Z" fill="{ORANGE}"/>
  <circle cx="66" cy="104" r="6" fill="{CHEEK}" opacity="0.85"/>
  <circle cx="134" cy="104" r="6" fill="{CHEEK}" opacity="0.85"/>
</svg>"""


# ----------------------------------------------------------------- mini poses

def _mini_penguin(eyes: str, face_extra: str = "", right_flipper: str = "") -> str:
    """Shared 150x150 standing-Waddles construction used by all mini poses."""
    return f"""<svg width="150" height="150" viewBox="0 0 150 150">
  <ellipse cx="75" cy="127" rx="40" ry="8" fill="{INK}" opacity="0.10"/>
  <ellipse cx="75" cy="80" rx="34" ry="44" fill="{INK}"/>
  <ellipse cx="75" cy="92" rx="21" ry="28" fill="{BELLY}"/>
  <ellipse cx="42" cy="88" rx="7.5" ry="17" fill="{SHADOW}" transform="rotate(20 42 88)"/>
  {right_flipper}
  <ellipse cx="63" cy="122" rx="11" ry="6" fill="{ORANGE}"/>
  <ellipse cx="87" cy="122" rx="11" ry="6" fill="{ORANGE}"/>
  <path d="M47,52 Q75,22 103,52 Q75,38 47,52 Z" fill="{ORANGE}"/>
  <path d="M49,51 Q75,37 101,51" stroke="{ORANGE_DEEP}" stroke-width="7"
        fill="none" stroke-linecap="round"/>
  <circle cx="75" cy="29" r="6.5" fill="{BELLY}"/>
  {eyes}
  {face_extra}
</svg>"""


def _open_eyes(pupil_dx=0.0, pupil_dy=0.0) -> str:
    dx, dy = pupil_dx, pupil_dy
    return f"""  <circle cx="63" cy="63" r="5.5" fill="{BELLY}"/>
  <circle cx="87" cy="63" r="5.5" fill="{BELLY}"/>
  <circle cx="{63 + dx}" cy="{63 + dy}" r="2.6" fill="{INK}"/>
  <circle cx="{87 + dx}" cy="{63 + dy}" r="2.6" fill="{INK}"/>"""


def _beak() -> str:
    return f'  <path d="M68,70 L82,70 Q75,79 68,70 Z" fill="{ORANGE}"/>'


def penguin_stargazer(size: int = 150) -> str:
    """Looking up at a little star (empty bookmarks page)."""
    star = _star_points(112, 34, 16, 6.5)
    glow = _star_points(112, 34, 22, 9)
    eyes = _open_eyes(pupil_dx=1.6, pupil_dy=-1.6)
    return _mini_penguin(
        eyes=eyes,
        face_extra=(f'  <polygon points="{glow}" fill="{YELLOW}" opacity="0.25"/>\n'
                    f'  <polygon points="{star}" fill="{YELLOW}"/>\n'
                    f'  {_beak()}'),
    )


def penguin_scrolled(size: int = 150) -> str:
    """Holding an empty scroll (empty history page)."""
    right_flipper = (f'  <ellipse cx="108" cy="88" rx="7.5" ry="17" fill="{SHADOW}" '
                     f'transform="rotate(-20 108 88)"/>\n'
                     f'  <rect x="94" y="80" width="34" height="26" rx="4" '
                     f'fill="{SKY_DEEP}" stroke="{INK}" stroke-width="2.5"/>\n'
                     f'  <line x1="100" y1="89" x2="122" y2="89" stroke="{INK}" '
                     f'stroke-width="2.5" stroke-linecap="round"/>\n'
                     f'  <line x1="100" y1="97" x2="116" y2="97" stroke="{INK}" '
                     f'stroke-width="2.5" stroke-linecap="round"/>')
    return _mini_penguin(_open_eyes(), face_extra=_beak(),
                         right_flipper=right_flipper)


def penguin_incognito(size: int = 150) -> str:
    """Shades-on Waddles for private windows."""
    shades = f"""  <rect x="46" y="57" width="22" height="13" rx="6" fill="{INK}"/>
  <rect x="82" y="57" width="22" height="13" rx="6" fill="{INK}"/>
  <line x1="68" y1="62" x2="82" y2="62" stroke="{INK}" stroke-width="3.5"/>
  <line x1="46" y1="60" x2="39" y2="57" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
  <line x1="104" y1="60" x2="111" y2="57" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
  <rect x="48" y="59" width="18" height="3.5" rx="1.75" fill="{SKY_DEEP}" opacity="0.55"/>
  <rect x="84" y="59" width="18" height="3.5" rx="1.75" fill="{SKY_DEEP}" opacity="0.55"/>
  <path d="M68,74 L82,74 Q75,83 68,74 Z" fill="{ORANGE}"/>"""
    return _mini_penguin(eyes="", face_extra=shades)


# -------------------------------------------------------------------- aviator

def penguin_aviator(width: int = 340, height: int = 190) -> str:
    """Pilot Waddles banking gently in an orange tail-dragger plane."""
    clouds_group = f"""  <g fill="{BELLY}" opacity="0.85">
    <ellipse cx="52" cy="44" rx="24" ry="9"/>
    <ellipse cx="70" cy="38" rx="15" ry="7"/>
    <ellipse cx="296" cy="160" rx="20" ry="8"/>
  </g>"""
    prop = f"""  <g class="prop">
    <ellipse cx="313" cy="96" rx="4" ry="33" fill="{BELLY}" opacity="0.9"/>
    <ellipse cx="313" cy="96" rx="2" ry="33" fill="{SKY_DEEP}" opacity="0.9"/>
  </g>"""
    plane = f"""  <g transform="rotate(-4 200 100)">
    <line x1="66" y1="78" x2="98" y2="78" stroke="{SKY_DEEP}" stroke-width="4" stroke-linecap="round"/>
    <line x1="74" y1="94" x2="100" y2="94" stroke="{SKY_DEEP}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>
    <path d="M130,86 L102,50 L122,50 Q140,60 144,84 Z" fill="{ORANGE}"/>
    <path d="M124,46 L142,40 Q150,42 148,50 L132,54 Z" fill="{ORANGE_DEEP}"/>
    <path d="M122,98 Q116,72 154,68 L266,60 Q300,58 306,88 Q310,110 288,118 L156,126 Q128,126 122,98 Z" fill="{ORANGE}"/>
    <path d="M266,60 Q300,58 306,88 Q310,110 288,118 L262,121 Q284,96 266,60 Z" fill="{ORANGE_DEEP}" opacity="0.35"/>
    <ellipse cx="206" cy="74" rx="40" ry="9" fill="{ORANGE_DEEP}" transform="rotate(-8 206 74)" opacity="0.9"/>
    <ellipse cx="218" cy="112" rx="56" ry="12" fill="{ORANGE_DEEP}" transform="rotate(-4 218 112)"/>
    <rect x="196" y="62" width="50" height="11" rx="5.5" fill="{SHADOW}"/>
    <ellipse cx="240" cy="74" rx="16" ry="12" fill="{INK}"/>
    <circle cx="238" cy="52" r="17" fill="{INK}"/>
    <ellipse cx="244" cy="55" rx="9" ry="11" fill="{BELLY}"/>
    <circle cx="247" cy="51" r="4.2" fill="{BELLY}"/>
    <circle cx="248" cy="52" r="2" fill="{INK}"/>
    <path d="M221,52 Q238,34 255,52 Q246,45 238,46 Q230,45 221,52 Z" fill="{LEATHER}"/>
    <line x1="222" y1="50" x2="254" y2="49" stroke="{LEATHER_DEEP}" stroke-width="4" stroke-linecap="round"/>
    <circle cx="247" cy="52" r="6.2" fill="{SKY_DEEP}" stroke="{LEATHER_DEEP}" stroke-width="2.5"/>
    <polygon points="255,58 255,65 264,61.5" fill="{ORANGE}"/>
    <circle cx="306" cy="92" r="11" fill="{ORANGE_DEEP}"/>
    {prop}
    <line x1="258" y1="118" x2="268" y2="140" stroke="{ORANGE_DEEP}" stroke-width="6" stroke-linecap="round"/>
    <line x1="180" y1="122" x2="172" y2="140" stroke="{ORANGE_DEEP}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="269" cy="148" r="10.5" fill="{INK}"/>
    <circle cx="269" cy="148" r="3.2" fill="{BELLY}"/>
    <circle cx="171" cy="148" r="10.5" fill="{INK}"/>
    <circle cx="171" cy="148" r="3.2" fill="{BELLY}"/>
    <line x1="128" y1="118" x2="128" y2="128" stroke="{ORANGE_DEEP}" stroke-width="4" stroke-linecap="round"/>
  </g>"""
    return f"""<svg width="{width}" height="{height}" viewBox="0 0 340 190">
  {clouds_group}
  {plane}
</svg>"""


# ---------------------------------------------------------------------- clouds

def clouds(width: int = 340, height: int = 90) -> str:
    return f"""<svg width="{width}" height="{height}" viewBox="0 0 340 90">
  <g fill="{BELLY}" opacity="0.9">
    <ellipse cx="60" cy="58" rx="38" ry="17"/>
    <ellipse cx="86" cy="46" rx="26" ry="14"/>
    <ellipse cx="230" cy="34" rx="30" ry="13"/>
    <ellipse cx="252" cy="26" rx="20" ry="10"/>
    <ellipse cx="300" cy="62" rx="26" ry="12"/>
  </g>
</svg>"""
