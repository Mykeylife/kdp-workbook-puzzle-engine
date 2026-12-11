from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

from src.comic_engine import ComicEpisode, KID_PALETTE

PAGE_WIDTH, PAGE_HEIGHT = letter  # 8.5 x 11 inches (612 x 792 pt)
MARGIN = 0.65 * inch              # Safe KDP no-bleed margin


def hex_color(hex_str: str) -> colors.Color:
    return colors.HexColor(hex_str)


def draw_wrapped_text(c: canvas.Canvas, text: str, x: float, y: float, max_width: float, font_name: str, font_size: int, leading: float):
    """Wraps text cleanly inside speech bubbles and returns final y."""
    c.setFont(font_name, font_size)
    words = text.split()
    lines = []
    current = ""
    for w in words:
        test = f"{current} {w}".strip()
        if stringWidth(test, font_name, font_size) <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = w
    if current:
        lines.append(current)

    for line in lines:
        c.drawString(x, y, line)
        y -= leading
    return y


def draw_speech_bubble(
    c: canvas.Canvas,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    tag: str,
    bg_hex: str,
    border_hex: str,
    text_hex: str = "#111827",
):
    """Draws a kid-friendly rounded speech bubble with a FR/EN badge."""
    c.saveState()
    c.setFillColor(hex_color(bg_hex))
    c.setStrokeColor(hex_color(border_hex))
    c.setLineWidth(1.8)
    c.roundRect(x, y, w, h, radius=10, stroke=1, fill=1)

    # Language pill badge (FR / EN)
    badge_w, badge_h = 24, 13
    c.setFillColor(hex_color(border_hex))
    c.roundRect(x + 6, y + h - badge_h - 4, badge_w, badge_h, radius=4, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 7.5)
    c.drawCentredString(x + 6 + badge_w / 2, y + h - badge_h - 0.5, tag)

    # Dialogue text
    c.setFillColor(hex_color(text_hex))
    draw_wrapped_text(
        c,
        text,
        x + 35,
        y + h - 14,
        max_width=w - 42,
        font_name="Helvetica-Bold" if tag == "EN" else "Helvetica",
        font_size=8.8,
        leading=10.5,
    )
    c.restoreState()


def render_comic_page(c: canvas.Canvas, episode: ComicEpisode, assets_dir: Path = Path("assets/comics")):
    """Renders one full-color 4-panel bilingual comic page."""
    c.saveState()

    # 1. Warm Sunny Cream Page Background inside safe margin
    c.setFillColor(hex_color(KID_PALETTE["page_bg"]))
    c.setStrokeColor(hex_color(KID_PALETTE["panel_border"]))
    c.setLineWidth(3)
    c.roundRect(
        MARGIN,
        MARGIN,
        PAGE_WIDTH - 2 * MARGIN,
        PAGE_HEIGHT - 2 * MARGIN,
        radius=14,
        stroke=1,
        fill=1,
    )

    # 2. Berry Purple Header Banner
    banner_h = 0.72 * inch
    banner_y = PAGE_HEIGHT - MARGIN - banner_h - 8
    banner_x = MARGIN + 10
    banner_w = PAGE_WIDTH - 2 * MARGIN - 20

    c.setFillColor(hex_color(KID_PALETTE["title_banner"]))
    c.roundRect(banner_x, banner_y, banner_w, banner_h, radius=10, stroke=0, fill=1)

    c.setFillColor(hex_color(KID_PALETTE["title_text"]))
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, banner_y + banner_h - 22, f"FR: {episode.title_fr}")
    c.setFillColor(hex_color("#FFF3B0"))
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(PAGE_WIDTH / 2, banner_y + 11, f"EN: {episode.title_en}")

    # 3. Bottom Vocabulary Footer Bar (Mint Green)
    vocab_h = 0.75 * inch
    vocab_y = MARGIN + 10
    c.setFillColor(hex_color(KID_PALETTE["vocab_badge_bg"]))
    c.setStrokeColor(hex_color("#52B788"))
    c.setLineWidth(1.5)
    c.roundRect(banner_x, vocab_y, banner_w, vocab_h, radius=10, stroke=1, fill=1)

    c.setFillColor(hex_color(KID_PALETTE["vocab_badge_text"]))
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(banner_x + 12, vocab_y + vocab_h - 16, "MOTS RIGOLOS / FUNNY WORDS TO REMEMBER:")

    vocab_line = "   •   ".join([f"{en.upper()} = {fr}" for en, fr in episode.target_vocab])
    c.setFont("Helvetica-Bold", 10)
    c.drawString(banner_x + 12, vocab_y + 16, vocab_line)

    # 4. 2x2 Comic Panel Grid
    grid_top = banner_y - 12
    grid_bottom = vocab_y + vocab_h + 12
    grid_h = grid_top - grid_bottom
    gap = 12
    panel_w = (banner_w - gap) / 2
    panel_h = (grid_h - gap) / 2

    unit_slug = episode.unit_key.split(":")[0].lower().replace(" ", "_")

    for idx, panel in enumerate(episode.panels[:4]):
        row = idx // 2  # 0 = top, 1 = bottom
        col = idx % 2   # 0 = left, 1 = right

        px = banner_x + col * (panel_w + gap)
        py = grid_top - (row + 1) * panel_h - row * gap

        # Panel Outer Card
        c.setFillColor(colors.white)
        c.setStrokeColor(hex_color(KID_PALETTE["panel_border"]))
        c.setLineWidth(2.5)
        c.roundRect(px, py, panel_w, panel_h, radius=10, stroke=1, fill=1)

        # Panel Number Badge (Top-Left)
        c.setFillColor(hex_color(KID_PALETTE["panel_border"]))
        c.circle(px + 14, py + panel_h - 14, 10, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(px + 14, py + panel_h - 17, str(panel.panel_num))

        # Candy Red SFX Burst (Top-Right)
        c.setFillColor(hex_color(KID_PALETTE["sfx_color"]))
        c.setFont("Helvetica-BoldOblique", 10)
        c.drawRightString(px + panel_w - 10, py + panel_h - 17, panel.sfx)

        # Speech Bubbles (FR on top, EN right underneath)
        bubble_w = panel_w - 16
        bubble_h = 34
        fr_y = py + panel_h - 28 - bubble_h
        en_y = fr_y - bubble_h - 5

        draw_speech_bubble(
            c,
            px + 8,
            fr_y,
            bubble_w,
            bubble_h,
            panel.dialogue_fr,
            tag="FR",
            bg_hex=KID_PALETTE["fr_bubble_bg"],
            border_hex=KID_PALETTE["fr_bubble_border"],
        )
        draw_speech_bubble(
            c,
            px + 8,
            en_y,
            bubble_w,
            bubble_h,
            panel.dialogue_en,
            tag="EN",
            bg_hex=KID_PALETTE["en_bubble_bg"],
            border_hex=KID_PALETTE["en_bubble_border"],
        )

        # Illustration Box (Bottom half of panel)
        art_x = px + 8
        art_y = py + 8
        art_w = panel_w - 16
        art_h = en_y - art_y - 6

        img_path = assets_dir / f"{unit_slug}_panel_{panel.panel_num}.png"
        if img_path.exists():
            c.drawImage(str(img_path), art_x, art_y, width=art_w, height=art_h, preserveAspectRatio=True, anchor="c")
        else:
            # Cheerful placeholder box showing the scene prompt until PNG is added
            c.setFillColor(hex_color("#F0F8FF"))
            c.setStrokeColor(hex_color("#90E0EF"))
            c.setLineWidth(1)
            c.roundRect(art_x, art_y, art_w, art_h, radius=6, stroke=1, fill=1)
            c.setFillColor(hex_color("#0077B6"))
            c.setFont("Helvetica-Bold", 8)
            c.drawString(art_x + 8, art_y + art_h - 14, f"[{panel.character}]")
            c.setFillColor(hex_color("#334155"))
            draw_wrapped_text(
                c,
                panel.scene_visual,
                art_x + 8,
                art_y + art_h - 26,
                max_width=art_w - 16,
                font_name="Helvetica-Oblique",
                font_size=7.5,
                leading=9.5,
            )

    c.restoreState()
    c.showPage()
