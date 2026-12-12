import io
from pathlib import Path
import streamlit as st
from reportlab.lib.pagesizes import letter

from main import NumberedCanvas
from data_loader import load_units_for_puzzles
from puzzle_engine import generate_word_search, generate_crossword
from pdf_exporter import (
    draw_word_search_page,
    draw_crossword_page,
    draw_answer_key_pages,
    draw_certificate_page,
)
from comic_engine import COMIC_EPISODES, KID_PALETTE
from pdf_renderer import render_comic_page, draw_comic_title_page


def build_comic_book_bytes(
    book_title: str,
    book_subtitle: str,
    selected_units: list,
    include_puzzles: bool = True,
) -> bytes:
    """Builds the full-color KDP comic PDF in memory and returns raw PDF bytes."""
    buf = io.BytesIO()
    c = NumberedCanvas(buf, pagesize=letter)

    draw_comic_title_page(c, book_title, book_subtitle)

    puzzle_units = load_units_for_puzzles("data/units_en_fr.json") if include_puzzles else {}
    unit_solutions = []

    assets_path = Path(__file__).resolve().parent.parent / "assets" / "comics"

    for unit_title in selected_units:
        episode = COMIC_EPISODES[unit_title]
        render_comic_page(c, episode, assets_dir=assets_path)

        if include_puzzles and unit_title in puzzle_units:
            words = puzzle_units[unit_title]
            ws_grid, ws_ans, ws_words = generate_word_search(words, size=10)
            cw_grid, cw_placed = generate_crossword(words, size=12)
            draw_word_search_page(c, unit_title, ws_grid, ws_words)
            draw_crossword_page(c, unit_title, cw_grid, cw_placed)
            unit_solutions.append((unit_title, ws_ans, cw_grid))

    if unit_solutions:
        draw_answer_key_pages(c, unit_solutions)
    draw_certificate_page(c, "Super Bilingual Comic Reader & Puzzle Master")

    c.save()
    buf.seek(0)
    return buf.read()


def render_comic_book_tab():
    """Renders the Funny Bilingual Comics tab with direct PNG uploader inside Streamlit."""
    st.subheader("🎭 Funny French–English Comic Book Builder")
    st.caption("Full-color 8.5\" x 11\" KDP comic pages with kid-favorite colors, speech bubbles & matching puzzles.")

    assets_path = Path(__file__).resolve().parent.parent / "assets" / "comics"
    assets_path.mkdir(parents=True, exist_ok=True)

    # Build catalog of all panel slots across all episodes
    panel_slots = {}
    ready_count = 0
    for unit_key, ep in COMIC_EPISODES.items():
        unit_slug = ep.unit_key.split(":")[0].lower().replace(" ", "_")
        for p in ep.panels:
            filename = f"{unit_slug}_panel_{p.panel_num}.png"
            file_path = assets_path / filename
            is_ready = file_path.exists()
            if is_ready:
                ready_count += 1
            status_icon = "✅" if is_ready else "⏳"
            label = f"{status_icon} {ep.unit_key.split(':')[0]} • Panel {p.panel_num} ({ep.title_en}) -> assets/comics/{filename}"
            panel_slots[label] = file_path

    # Top Metrics Row (matching Drawing Book Builder)
    total_panels = len(panel_slots)
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Episodes", f"{len(COMIC_EPISODES)} Comics")
    m2.metric("Panel Art Ready", f"{ready_count} / {total_panels} PNGs")
    m3.metric("Trim Size", "8.5\" x 11\" Color")

    # Direct Panel PNG Uploader Expander (no GitHub upload needed!)
    with st.expander("📤 Upload Comic Panel PNG to assets/comics/", expanded=(ready_count < total_panels)):
        selected_slot_label = st.selectbox(
            "Choose comic panel slot:",
            options=list(panel_slots.keys()),
            key="comic_panel_slot_select",
        )
        target_file_path = panel_slots[selected_slot_label]

        uploaded_png = st.file_uploader(
            f"Upload colorful cartoon PNG for {target_file_path.name}",
            type=["png", "jpg", "jpeg"],
            key="comic_panel_png_uploader",
        )
        if uploaded_png is not None:
            if st.button("💾 Save Panel Artwork", type="primary", key="save_comic_panel_btn"):
                target_file_path.write_bytes(uploaded_png.getvalue())
                st.success(f"Saved {target_file_path.name}!")
                st.rerun()

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        comic_title = st.text_input(
            "Comic Book Title",
            value="MES PREMIÈRES BD RIGOLOTES !",
            key="comic_book_title",
        )
    with col2:
        comic_subtitle = st.text_input(
            "Comic Book Subtitle",
            value="Funny French–English Comic Book & Puzzles for Kids (Ages 4–9)",
            key="comic_book_subtitle",
        )

    all_episodes = list(COMIC_EPISODES.keys())
    selected_units = st.multiselect(
        "Select Comic Episodes to Include",
        options=all_episodes,
        default=all_episodes,
        key="comic_selected_units",
    )

    include_puzzles = st.checkbox(
        "Include matching Word Search & Crossword after each comic",
        value=True,
        key="comic_include_puzzles",
    )

    # Interactive Preview of Selected Episode
    if selected_units:
        preview_key = st.selectbox("Preview Episode Script & Artwork", options=selected_units)
        ep = COMIC_EPISODES[preview_key]
        unit_slug = ep.unit_key.split(":")[0].lower().replace(" ", "_")

        st.markdown(f"**{ep.title_fr}** — *{ep.title_en}*")
        cols = st.columns(2)
        for idx, panel in enumerate(ep.panels):
            with cols[idx % 2]:
                st.markdown(
                    f"""
                    <div style="border: 2px solid {KID_PALETTE['panel_border']}; border-radius: 10px; padding: 10px; margin-bottom: 10px; background-color: {KID_PALETTE['page_bg']}; color: #111827;">
                        <strong>Panel {panel.panel_num}</strong> <span style="color:{KID_PALETTE['sfx_color']}; font-weight:bold; float:right;">{panel.sfx}</span><br/>
                        <div style="background:{KID_PALETTE['fr_bubble_bg']}; border-left: 4px solid {KID_PALETTE['fr_bubble_border']}; padding: 4px 8px; margin-top: 6px; border-radius: 4px;">
                            <b>FR:</b> {panel.dialogue_fr}
                        </div>
                        <div style="background:{KID_PALETTE['en_bubble_bg']}; border-left: 4px solid {KID_PALETTE['en_bubble_border']}; padding: 4px 8px; margin-top: 4px; border-radius: 4px;">
                            <b>EN:</b> {panel.dialogue_en}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                img_file = assets_path / f"{unit_slug}_panel_{panel.panel_num}.png"
                if img_file.exists():
                    st.image(str(img_file), use_container_width=True)
                else:
                    st.info(f"Artwork slot: `assets/comics/{unit_slug}_panel_{panel.panel_num}.png`")

    st.divider()
    if st.button("🎨 Generate Full-Color Comic Book PDF", type="primary", use_container_width=True):
        if not selected_units:
            st.warning("Please select at least one comic episode.")
        else:
            with st.spinner("Rendering full-color comic pages & puzzles..."):
                pdf_bytes = build_comic_book_bytes(
                    book_title=comic_title,
                    book_subtitle=comic_subtitle,
                    selected_units=selected_units,
                    include_puzzles=include_puzzles,
                )
            st.success("Your KDP Comic Book PDF is ready!")
            st.download_button(
                label="⬇️ Download Funny Bilingual Comics PDF",
                data=pdf_bytes,
                file_name="funny_bilingual_comics_kdp.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
