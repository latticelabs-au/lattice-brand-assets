"""Generate all Lattice Labs + Lattice Look brand SVGs."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

FONT_PATH = "C:/Users/A/PycharmProjects/latticeLookWebsite/public/fonts/taro-semi-bold.otf"
OUT = "C:/Users/A/PycharmProjects/lattice-brand-assets"

font = TTFont(FONT_PATH)
glyf = font.getGlyphSet()
cmap = font.getBestCmap()

def glyph_path(char):
    gn = cmap.get(ord(char))
    pen = SVGPathPen(glyf)
    glyf[gn].draw(pen)
    return pen.getCommands(), glyf[gn].width

GLYPHS = {}
for c in "LATICEOKBSRN":
    GLYPHS[c] = glyph_path(c)

# ============================================================
# ICON (no background ever)
# ============================================================
ICON_CORE = '''<polygon points="100,20 169.28,60 134.64,80 100,60" fill="{c}" opacity="0.15"/>
  <polygon points="100,20 100,60 65.36,80 30.72,60" fill="{c}" opacity="0.12"/>
  <polygon points="169.28,60 169.28,140 134.64,120 134.64,80" fill="{c}" opacity="0.08"/>
  <polygon points="30.72,60 65.36,80 65.36,120 30.72,140" fill="{c}" opacity="0.10"/>
  <polygon points="169.28,140 100,180 100,140 134.64,120" fill="{c}" opacity="0.05"/>
  <polygon points="30.72,140 65.36,120 100,140 100,180" fill="{c}" opacity="0.06"/>
  <polygon points="100,60 134.64,80 134.64,120 100,140 65.36,120 65.36,80" fill="{f}"/>
  <g stroke="{c}" stroke-width="6" fill="none" stroke-linejoin="round">
    <polygon points="100,20 169.28,60 169.28,140 100,180 30.72,140 30.72,60"/>
    <polygon points="100,60 134.64,80 134.64,120 100,140 65.36,120 65.36,80"/>
    <line x1="100" y1="20" x2="100" y2="60"/>
    <line x1="169.28" y1="60" x2="134.64" y2="80"/>
    <line x1="169.28" y1="140" x2="134.64" y2="120"/>
    <line x1="100" y1="180" x2="100" y2="140"/>
    <line x1="30.72" y1="140" x2="65.36" y2="120"/>
    <line x1="30.72" y1="60" x2="65.36" y2="80"/>
    <line x1="100" y1="60" x2="134.64" y2="40"/>
    <line x1="134.64" y1="120" x2="134.64" y2="160"/>
    <line x1="65.36" y1="120" x2="30.72" y2="100"/>
  </g>
  <g fill="{c}">
    <circle cx="100" cy="20" r="6.5"/><circle cx="169.28" cy="60" r="6.5"/>
    <circle cx="169.28" cy="140" r="6.5"/><circle cx="100" cy="180" r="6.5"/>
    <circle cx="30.72" cy="140" r="6.5"/><circle cx="30.72" cy="60" r="6.5"/>
  </g>
  <text x="100" y="100" text-anchor="middle" dominant-baseline="central" fill="{t}" font-family="Sora,sans-serif" font-weight="600" font-size="42">LL</text>'''

def make_icon(color, inner_fill, text_color, size):
    core = ICON_CORE.format(c=color, f=inner_fill, t=text_color)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 200 200">\n  {core}\n</svg>'

# ============================================================
# VECTORISED TEXT
# ============================================================
def render_word(word, x_start, y_baseline, scale, color):
    """Render word as SVG <path> elements. Font Y is up, SVG Y is down — flip with negative Y scale."""
    paths = []
    x = x_start
    letter_gap = 40 * scale  # extra space between letters
    for char in word:
        d, w = GLYPHS[char]
        paths.append(f'<path d="{d}" fill="{color}" transform="translate({x:.1f},{y_baseline:.1f}) scale({scale:.4f},{-scale:.4f})"/>')
        x += (w * scale) + letter_gap
    return "\n    ".join(paths), x - letter_gap  # return end x without trailing gap

# ============================================================
# WIDE LOGO (no background, tight viewBox)
# ============================================================
def make_wide(color, inner_fill, text_color, top_color, bot_color, word_top, word_bot):
    # Fixed proportions matching the test page that looked good:
    # Icon ~56px, text ~20px font size, tight gap
    W, H = 280, 60
    icon_scale = 56 / 200  # 0.28
    icon_y = (H - 56) / 2  # vertically center icon

    text_x = 56 + 8  # icon width + gap
    text_scale = 0.011  # tuned so text height ≈ 15px
    line_h = 1352 * text_scale
    gap_between_lines = 4
    text_block_h = line_h * 2 + gap_between_lines
    text_top_y = (H / 2) - (gap_between_lines / 2)  # baseline of top line
    text_bot_y = text_top_y + line_h + gap_between_lines

    top_paths, _ = render_word(word_top, text_x, text_top_y, text_scale, top_color)
    bot_paths, _ = render_word(word_bot, text_x, text_bot_y, text_scale, bot_color)

    core = ICON_CORE.format(c=color, f=inner_fill, t=text_color)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none">
  <g transform="translate(0,{icon_y:.1f}) scale({icon_scale})">
    {core}
  </g>
    {top_paths}
    {bot_paths}
</svg>'''

# ============================================================
# SOCIAL OG (1200x630, no background)
# ============================================================
def make_social(color, inner_fill, text_color, top_color, bot_color, word_top, word_bot):
    icon_scale = 1.4
    icon_x = 250
    icon_y = 155
    text_scale = 0.038
    text_x = icon_x + 200 * icon_scale + 30
    line_h = 1352 * text_scale
    line1_y = 315 - line_h / 2
    line2_y = line1_y + line_h + 6

    top_paths, _ = render_word(word_top, text_x, line1_y, text_scale, top_color)
    bot_paths, _ = render_word(word_bot, text_x, line2_y, text_scale, bot_color)
    core = ICON_CORE.format(c=color, f=inner_fill, t=text_color)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
  <g transform="translate({icon_x},{icon_y}) scale({icon_scale})">
    {core}
  </g>
    {top_paths}
    {bot_paths}
</svg>'''

# ============================================================
# GENERATE
# ============================================================
def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"  {path.replace(OUT+'/', '')}")

# Color configs: (color, innerFill, textColor, topTextColor, botTextColor)
LABS_DARK  = ("#39c3cd", "#13263b", "#39c3cd", "#7ab8c4", "#39c3cd")
LABS_LIGHT = ("#0b8291", "#13263b", "#fffefe", "#122638", "#0b8291")
LOOK_DARK  = ("#ea580c", "#292524", "#ea580c", "#fafaf9", "#ea580c")
LOOK_LIGHT = ("#c2410c", "#292524", "#fffefe", "#1c1917", "#c2410c")
# Lattice Learn (W17) — emerald accent, distinct from Look orange + Labs teal.
LEARN_DARK  = ("#10b981", "#06231d", "#10b981", "#ecfdf5", "#10b981")
LEARN_LIGHT = ("#059669", "#06231d", "#fffefe", "#06231d", "#059669")

SIZES = [16, 24, 32, 48, 64, 96, 128, 180, 256, 512, 1024]

print("=== ICONS (transparent only — no backgrounds) ===")
for brand, dark, light in [("labs", LABS_DARK, LABS_LIGHT), ("look", LOOK_DARK, LOOK_LIGHT), ("learn", LEARN_DARK, LEARN_LIGHT)]:
    for size in SIZES:
        # Dark-context version (bright color, for use on dark backgrounds)
        write(f"{OUT}/{brand}/icon/{brand}-icon-{size}-for-dark-bg.svg",
              make_icon(dark[0], dark[1], dark[2], size))
        # Light-context version (dark color, for use on light backgrounds)
        write(f"{OUT}/{brand}/icon/{brand}-icon-{size}-for-light-bg.svg",
              make_icon(light[0], light[1], light[2], size))

print("\n=== WIDE LOGOS (transparent, vectorised text) ===")
for brand, word_bot, dark, light in [
    ("labs", "LABS", LABS_DARK, LABS_LIGHT),
    ("look", "LOOK", LOOK_DARK, LOOK_LIGHT),
    ("learn", "LEARN", LEARN_DARK, LEARN_LIGHT),
]:
    write(f"{OUT}/{brand}/wide/{brand}-wide-for-dark-bg.svg",
          make_wide(dark[0], dark[1], dark[2], dark[3], dark[4], "LATTICE", word_bot))
    write(f"{OUT}/{brand}/wide/{brand}-wide-for-light-bg.svg",
          make_wide(light[0], light[1], light[2], light[3], light[4], "LATTICE", word_bot))

print("\n=== SOCIAL / OG (1200x630 — with background options) ===")
for brand, word_bot, dark, light in [
    ("labs", "LABS", LABS_DARK, LABS_LIGHT),
    ("look", "LOOK", LOOK_DARK, LOOK_LIGHT),
    ("learn", "LEARN", LEARN_DARK, LEARN_LIGHT),
]:
    # Transparent
    write(f"{OUT}/{brand}/social/{brand}-og-transparent.svg",
          make_social(dark[0], dark[1], dark[2], dark[3], dark[4], "LATTICE", word_bot))

    # With dark bg
    bg_dark = "#0c1e2e" if brand == "labs" else ("#06231d" if brand == "learn" else "#1c1917")
    svg = make_social(dark[0], dark[1], dark[2], dark[3], dark[4], "LATTICE", word_bot)
    svg = svg.replace('viewBox="0 0 1200 630">',
        f'viewBox="0 0 1200 630">\n  <rect width="1200" height="630" fill="{bg_dark}"/>')
    write(f"{OUT}/{brand}/social/{brand}-og-dark-bg.svg", svg)

    # With white bg
    svg = make_social(light[0], light[1], light[2], light[3], light[4], "LATTICE", word_bot)
    svg = svg.replace('viewBox="0 0 1200 630">',
        'viewBox="0 0 1200 630">\n  <rect width="1200" height="630" fill="#ffffff"/>')
    write(f"{OUT}/{brand}/social/{brand}-og-light-bg.svg", svg)

# Count
import glob
count = len(glob.glob(f"{OUT}/**/*.svg", recursive=True))
print(f"\nDONE! {count} SVGs generated.")
