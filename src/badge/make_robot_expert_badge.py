"""Build the circular "Robot Expert" badge for students who finish every station.

Writes docs/img/robot-expert-badge.svg (vector, prints at any size) and
docs/img/robot-expert-badge.png (1200 px, transparent corners).

The lettering is turned into outlines, and the robot art is embedded in the
SVG, so the file looks the same on any computer, whether or not it has the
font installed.

Run from the repository root:
    python3 src/badge/make_robot_expert_badge.py
Needs: Pillow, fontTools, cairosvg (cairosvg only for the PNG).
"""

import base64
import io
import math
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from PIL import Image

# ---------- settings you might want to change ----------

TOP_TEXT = "THE THINKING SPOT"
BOTTOM_TEXT = "ROBOT EXPERT"
FONT_FILE = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"

NAVY = "#0e3f8f"        # text ring
GOLD = "#ffc629"        # rims and stars (matches the robot's yellow wheels)
EDGE = "#0a2a63"        # thin cut line around the outside
TEXT = "#ffffff"

ROOT = Path(__file__).resolve().parents[2]
ROBOT_PNG = ROOT / "media/stickers/stem-robot.png"
OUT_SVG = ROOT / "docs/img/robot-expert-badge.svg"
OUT_PNG = ROOT / "docs/img/robot-expert-badge.png"
PNG_SIZE = 1200

# ---------- geometry (SVG units, badge is 1000 x 1000) ----------

C = 500                 # center
R_EDGE = 498            # outside of the badge
R_GOLD_OUT = 490        # outer gold rim
R_BAND_OUT = 476        # navy text ring, outside
R_BAND_IN = 336         # navy text ring, inside
R_GOLD_IN = 322         # inner gold rim, inside edge = picture disc
R_STITCH_OUT = 462      # dashed "stitching" lines inside the navy ring
R_STITCH_IN = 350
FONT_SIZE = 74
TRACK_TOP = 4           # extra space between letters, SVG units
TRACK_BOTTOM = 14


def load_font():
    font = TTFont(FONT_FILE)
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    bp = BoundsPen(glyphs)
    glyphs[cmap[ord("H")]].draw(bp)
    cap_height = bp.bounds[3]
    return font, glyphs, cmap, upm, cap_height


def arc_text(text, radius, center_deg, on_top, size, tracking, font_bits):
    """Outline glyphs placed along a circle.

    on_top=True: reads clockwise over the top, letters point outward.
    on_top=False: reads left to right along the bottom (a smile),
    letters point toward the center.
    Returns (svg_group, half_span_degrees).
    """
    font, glyphs, cmap, upm, _ = font_bits
    hmtx = font["hmtx"]
    k = size / upm
    names = [cmap[ord(ch)] for ch in text]
    advances = [hmtx[n][0] * k for n in names]
    total = sum(advances) + tracking * (len(names) - 1)
    half_span = math.degrees(total / 2 / radius)

    parts = []
    cursor = 0.0
    for name, adv in zip(names, advances):
        mid = cursor + adv / 2
        cursor += adv + tracking
        if name == "space":
            continue
        offset = math.degrees((mid - total / 2) / radius)
        theta = center_deg + offset if on_top else center_deg - offset
        rot = theta + 90 if on_top else theta - 90
        x = C + radius * math.cos(math.radians(theta))
        y = C + radius * math.sin(math.radians(theta))
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        parts.append(
            f'<path transform="translate({x:.2f} {y:.2f}) rotate({rot:.3f}) '
            f'scale({k:.5f} {-k:.5f}) translate({-adv / k / 2:.1f} 0)" '
            f'd="{pen.getCommands()}"/>'
        )
    return f'<g fill="{TEXT}">' + "".join(parts) + "</g>", half_span


def star(cx, cy, r_out, r_in, rot_deg):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot_deg - 90 + i * 36)
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{GOLD}"/>'


def sunburst(radius, rays=24):
    """Pale wedges behind the robot, like the rays on a prize ribbon."""
    out = []
    step = 360 / rays
    for i in range(0, rays, 2):
        a1 = math.radians(i * step - 90)
        a2 = math.radians((i + 1) * step - 90)
        out.append(
            f'<path d="M{C} {C} L{C + radius * math.cos(a1):.2f} {C + radius * math.sin(a1):.2f} '
            f'A{radius} {radius} 0 0 1 {C + radius * math.cos(a2):.2f} {C + radius * math.sin(a2):.2f} Z"/>'
        )
    return '<g fill="#ffffff" opacity="0.55">' + "".join(out) + "</g>"


def robot_image(max_width):
    """The robot art, cropped to its outline, shrunk and base64 encoded."""
    im = Image.open(ROBOT_PNG).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
    scale = 760 / im.width
    im = im.resize((760, round(im.height * scale)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    data = base64.b64encode(buf.getvalue()).decode("ascii")
    w = max_width
    h = w * im.height / im.width
    return w, h, data


def build_svg():
    font_bits = load_font()
    cap = font_bits[4] * FONT_SIZE / font_bits[3]
    band_mid = (R_BAND_OUT + R_BAND_IN) / 2
    # Both lines of text sit centered in the navy ring. The top line's
    # letters grow outward from the baseline, the bottom line's grow inward.
    top_svg, top_half = arc_text(TOP_TEXT, band_mid - cap / 2, -90, True,
                                 FONT_SIZE, TRACK_TOP, font_bits)
    bot_svg, bot_half = arc_text(BOTTOM_TEXT, band_mid + cap / 2, 90, False,
                                 FONT_SIZE, TRACK_BOTTOM, font_bits)

    # One star on each side, halfway between the end of the top line and
    # the start of the bottom line.
    gap_mid = ((-90 + top_half) + (90 - bot_half)) / 2
    stars = ""
    for deg in (gap_mid, 180 - gap_mid):
        x = C + band_mid * math.cos(math.radians(deg))
        y = C + band_mid * math.sin(math.radians(deg))
        stars += star(x, y, 30, 12.5, deg + 90)

    rw, rh, robot_b64 = robot_image(590)
    rx = C - rw / 2
    ry = C - rh / 2 + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 1000" width="1000" height="1000">
  <title>Robot Expert badge: The Thinking Spot</title>
  <defs>
    <radialGradient id="sky" cx="50%" cy="45%" r="55%">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="1" stop-color="#bcd7f5"/>
    </radialGradient>
    <clipPath id="disc"><circle cx="{C}" cy="{C}" r="{R_GOLD_IN}"/></clipPath>
  </defs>
  <circle cx="{C}" cy="{C}" r="{R_EDGE}" fill="{EDGE}"/>
  <circle cx="{C}" cy="{C}" r="{R_GOLD_OUT}" fill="{GOLD}"/>
  <circle cx="{C}" cy="{C}" r="{R_BAND_OUT}" fill="{NAVY}"/>
  <circle cx="{C}" cy="{C}" r="{R_STITCH_OUT}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8" opacity="0.8"/>
  <circle cx="{C}" cy="{C}" r="{R_STITCH_IN}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8" opacity="0.8"/>
  <circle cx="{C}" cy="{C}" r="{R_BAND_IN}" fill="{GOLD}"/>
  <circle cx="{C}" cy="{C}" r="{R_GOLD_IN}" fill="url(#sky)"/>
  <g clip-path="url(#disc)">{sunburst(R_GOLD_IN)}</g>
  {top_svg}
  {bot_svg}
  {stars}
  <image x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" xlink:href="data:image/png;base64,{robot_b64}"/>
</svg>
"""


def main():
    svg = build_svg()
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"wrote {OUT_SVG.relative_to(ROOT)} ({len(svg) // 1024} KB)")
    try:
        import cairosvg
    except ImportError:
        print("cairosvg not installed: skipped the PNG")
        return
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=str(OUT_PNG),
                     output_width=PNG_SIZE, output_height=PNG_SIZE)
    print(f"wrote {OUT_PNG.relative_to(ROOT)} ({PNG_SIZE} px)")


if __name__ == "__main__":
    main()
