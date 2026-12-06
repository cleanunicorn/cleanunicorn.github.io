#!/usr/bin/env python3
"""Generate the Open Graph / social share card (static/og-image.png).

Produces a 1200x630 Swiss Technical Print broadsheet card matching the site's
warm archival paper, carbon ink rules, and International Orange signal accents.
Requires Pillow.

Usage:
    python3 scripts/generate_og_image.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PORTRAIT_CANDIDATES = [
    ROOT / "static" / "images" / "daniel-luca.jpg",
    ROOT / "static" / "images" / "me.png",
]
OUTPUT = ROOT / "static" / "og-image.png"

W, H = 1200, 630
PAPER = (245, 242, 234)       # --background #f5f2ea
STONE = (237, 233, 223)       # --surface-1  #ede9df
SHADOW = (227, 222, 209)      # --surface-2  #e3ded1
INK = (20, 19, 17)            # --text       #141311
ACCENT = (200, 62, 11)        # --accent     #c83e0b
MUTED = (88, 84, 76)          # --text-muted #58544c
DOT = (222, 218, 208)

FONT_CANDIDATES = {
    "display": [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "mono_bold": [
        "/mnt/skills/examples/canvas-design/canvas-fonts/JetBrainsMono-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    ],
    "mono": [
        "/mnt/skills/examples/canvas-design/canvas-fonts/JetBrainsMono-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ],
}


def load_font(kind: str, size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES[kind]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def fit_font(
    draw: ImageDraw.ImageDraw, text: str, kind: str, max_size: int, max_width: int
) -> ImageFont.FreeTypeFont:
    """Largest font of `kind` at which `text` fits within `max_width`."""
    size = max_size
    while size > 10:
        font = load_font(kind, size)
        if draw.textlength(text, font=font) <= max_width:
            return font
        size -= 2
    return load_font(kind, 10)


def draw_crop_marks(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], length: int = 12) -> None:
    x0, y0, x1, y1 = box
    w = 2
    # Top-left
    draw.line([(x0, y0), (x0 + length, y0)], fill=ACCENT, width=w)
    draw.line([(x0, y0), (x0, y0 + length)], fill=ACCENT, width=w)
    # Top-right
    draw.line([(x1 - length, y0), (x1, y0)], fill=ACCENT, width=w)
    draw.line([(x1, y0), (x1, y0 + length)], fill=ACCENT, width=w)
    # Bottom-left
    draw.line([(x0, y1), (x0 + length, y1)], fill=ACCENT, width=w)
    draw.line([(x0, y1 - length), (x0, y1)], fill=ACCENT, width=w)
    # Bottom-right
    draw.line([(x1 - length, y1), (x1, y1)], fill=ACCENT, width=w)
    draw.line([(x1, y1 - length), (x1, y1)], fill=ACCENT, width=w)


def main() -> None:
    card = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(card)

    # 24px engineering dot-grid background
    for gx in range(12, W, 24):
        for gy in range(12, H, 24):
            card.putpixel((gx, gy), DOT)
            if gx + 1 < W:
                card.putpixel((gx + 1, gy), DOT)

    # Swiss broadsheet outer frame + offset shadow
    pad_x, pad_y = 48, 42
    fx0, fy0, fx1, fy1 = pad_x, pad_y, W - pad_x, H - pad_y
    draw.rectangle((fx0 + 8, fy0 + 8, fx1 + 8, fy1 + 8), fill=SHADOW)
    draw.rectangle((fx0, fy0, fx1, fy1), fill=PAPER, outline=INK, width=3)

    # Top carbon telemetry bar
    bar_h = 44
    draw.rectangle((fx0, fy0, fx1, fy0 + bar_h), fill=INK)
    f_bar = load_font("mono_bold", 15)
    draw.text((fx0 + 22, fy0 + 13), "EDITION // SWISS TECHNICAL PRINT", font=f_bar, fill=PAPER)
    right_tag = "OPEN SOURCE · AI AGENTS · SECURITY"
    rt_w = draw.textlength(right_tag, font=f_bar)
    draw.text((fx1 - 22 - rt_w, fy0 + 13), right_tag, font=f_bar, fill=PAPER)

    # Right dossier column
    col_split = fx1 - 360
    draw.line([(col_split, fy0 + bar_h), (col_split, fy1)], fill=INK, width=3)
    draw.rectangle((col_split + 2, fy0 + bar_h + 1, fx1 - 2, fy1 - 2), fill=STONE)

    # Dossier sub-bar & footer
    f_meta = load_font("mono_bold", 14)
    draw.rectangle((col_split + 2, fy0 + bar_h + 1, fx1 - 2, fy0 + bar_h + 38), fill=SHADOW)
    draw.line([(col_split, fy0 + bar_h + 38), (fx1, fy0 + bar_h + 38)], fill=INK, width=2)
    draw.text((col_split + 18, fy0 + bar_h + 11), "FIG. 01 // CLEANUNICORN", font=f_meta, fill=INK)
    draw.rectangle((fx1 - 84, fy0 + bar_h + 14, fx1 - 75, fy0 + bar_h + 23), fill=ACCENT)
    draw.text((fx1 - 70, fy0 + bar_h + 11), "ACTIVE", font=f_meta, fill=ACCENT)

    draw.rectangle((col_split + 2, fy1 - 40, fx1 - 2, fy1 - 2), fill=SHADOW)
    draw.line([(col_split, fy1 - 40), (fx1, fy1 - 40)], fill=INK, width=2)
    draw.text((col_split + 18, fy1 - 28), "BUCHAREST, RO", font=f_meta, fill=INK)
    est_w = draw.textlength("EST. 2008", font=f_meta)
    draw.text((fx1 - 18 - est_w, fy1 - 28), "EST. 2008", font=f_meta, fill=INK)

    # Portrait inside calibrated mat + optical crosshairs
    portrait_path = next((p for p in PORTRAIT_CANDIDATES if p.exists()), None)
    if portrait_path:
        p_size = 268
        px = col_split + (360 - p_size) // 2
        py = fy0 + bar_h + 38 + ((fy1 - 40) - (fy0 + bar_h + 38) - p_size) // 2
        mat = (px - 14, py - 14, px + p_size + 14, py + p_size + 14)
        draw.rectangle(mat, fill=(250, 248, 243), outline=(190, 184, 172), width=1)
        draw_crop_marks(draw, (px - 8, py - 8, px + p_size + 8, py + p_size + 8), length=11)
        portrait = ImageOps.fit(Image.open(portrait_path).convert("RGB"), (p_size, p_size), Image.LANCZOS, centering=(0.5, 0.2))
        card.paste(portrait, (px, py))
        draw.rectangle((px, py, px + p_size, py + p_size), outline=INK, width=2)

    # Left broadsheet copy column
    draw.rectangle((fx0 + 1, fy0 + bar_h, fx0 + 9, fy1 - 1), fill=ACCENT)
    x = fx0 + 40
    avail = col_split - x - 36

    f_eyebrow = load_font("mono_bold", 18)
    draw.text((x, fy0 + bar_h + 34), "01 // @CLEANUNICORN", font=f_eyebrow, fill=ACCENT)

    f_name = fit_font(draw, "Daniel Luca", "display", 86, avail)
    draw.text((x, fy0 + bar_h + 68), "Daniel Luca", font=f_name, fill=INK)

    sub_text = "Builder · Hacker · Extropian"
    f_sub = fit_font(draw, sub_text, "mono_bold", 26, avail)
    # Carbon terminal strip for sub_text
    strip_y = fy0 + bar_h + 184
    draw.rectangle((x, strip_y, x + avail, strip_y + 50), fill=INK)
    draw.rectangle((x, strip_y, x + 5, strip_y + 50), fill=ACCENT)
    draw.text((x + 18, strip_y + 11), sub_text, font=f_sub, fill=PAPER)

    proof_lines = [
        "▪ Built Earheart · Agents Library · Gensyn RL-Swarm",
        "▪ Audited Uniswap · Aave · Filecoin · Polygon",
        "▪ ConsenSys Diligence · Eden Block · DEF CON",
    ]
    f_proof = min(
        (fit_font(draw, line, "mono", 20, avail) for line in proof_lines),
        key=lambda f: f.size,
    )

    yy = strip_y + 82
    for line in proof_lines:
        draw.text((x, yy), line, font=f_proof, fill=MUTED)
        yy += 38

    draw.line([(x, fy1 - 54), (x + avail, fy1 - 54)], fill=(200, 195, 184), width=1)
    f_url = load_font("mono_bold", 15)
    draw.text((x, fy1 - 36), "CLEANUNICORN.GITHUB.IO", font=f_url, fill=INK)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    card.save(OUTPUT, "PNG")
    print(f"OG image written to {OUTPUT} ({W}x{H})")


if __name__ == "__main__":
    main()
