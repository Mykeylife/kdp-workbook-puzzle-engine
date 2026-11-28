import json
from pathlib import Path
import streamlit as st
from src.data_loader import load_drawing_vocab, load_drawing_units
from src.build_drawing_book import build_pdf, BASE_DIR


def render_drawing_book_tab():
    st.header("🎨 Bilingual Drawing Book Builder (English & French)")
    st.caption("Target Audience: Kids Ages 4–8 • Format: 8.5\" × 11\" • 64 Pages (B&W KDP Interior)")

    vocab_path = BASE_DIR / "data" / "drawing_vocab.json"
    assets_dir = BASE_DIR / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    output_pdf_path = BASE_DIR / "output" / "Learn_to_Draw_English_French_Ages_4_8.pdf"

    if not vocab_path.exists():
        st.error(f"Missing dataset: `{vocab_path}`. Create `data/drawing_vocab.json` first.")
        return

    vocab_items = load_drawing_vocab(str(vocab_path))
    grouped_units = load_drawing_units(str(vocab_path))

    # --- Top Progress Metrics ---
    total_words = len(vocab_items)
    ready_pngs = sum(1 for item in vocab_items if item["image_exists"])
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Drawings", f"{total_words} Words")
    col2.metric("Line Art Ready", f"{ready_pngs} / {total_words} PNGs")
    col3.metric("Interior Page Count", f"{total_words * 2 + 4} Pages")

    st.progress(ready_pngs / total_words if total_words else 0.0)

    # --- Section 1: Browse & Inspect Vocabulary by Theme ---
    with st.expander("📚 Preview Vocabulary & Missing Artwork Status", expanded=False):
        selected_unit = st.selectbox("Filter by Theme:", ["All Themes"] + list(grouped_units.keys()))
        filtered_items = (
            vocab_items
            if selected_unit == "All Themes"
            else grouped_units.get(selected_unit, [])
        )

        for item in filtered_items:
            status_icon = "✅" if item["image_exists"] else "⏳"
            with st.container():
                c_info, c_preview = st.columns([3, 1])
                with c_info:
                    st.markdown(f"**{status_icon} {item['en']} / {item['fr']}** *({item['phonetic']})*")
                    st.caption(f"Shapes: {item['shapes']}")
                    st.caption(f"File: `{item['image_path']}`")
                with c_preview:
                    if item["image_exists"]:
                        st.image(item["resolved_image_path"], width=110)
                    else:
                        st.info("No PNG yet")
            st.divider()

    # --- Section 2: Upload 4-Step Line Art PNGs ---
    with st.expander("📤 Upload 4-Step Line Art PNG to assets/", expanded=True):
        missing_first = sorted(
            vocab_items,
            key=lambda x: (x["image_exists"], x["en"])
        )
        options = {
            f"{'✅' if x['image_exists'] else '⏳'} {x['en']} / {x['fr']} → {x['image_path']}": x
            for x in missing_first
        }

        if options:
            chosen_label = st.selectbox("Choose drawing slot:", list(options.keys()))
            chosen_item = options[chosen_label]
            uploaded_file = st.file_uploader(
                f"Upload black-and-white 4-step PNG for {chosen_item['en']}",
                type=["png", "jpg", "jpeg"],
                key="drawing_png_uploader",
            )

            if uploaded_file is not None:
                st.image(uploaded_file, caption="Preview", width=220)
                if st.button("💾 Save PNG to assets/", key="save_drawing_png"):
                    target_path = Path(chosen_item["resolved_image_path"])
                    target_path.parent.mkdir(parents=True, exist_ok=True)
                    target_path.write_bytes(uploaded_file.getvalue())
                    st.success(f"Saved `{chosen_item['image_path']}`!")
                    st.rerun()

    # --- Section 3: Add New Bilingual Word ---
    with st.expander("➕ Add a New Drawing Word to drawing_vocab.json", expanded=False):
        with st.form("add_drawing_word_form", clear_on_submit=True):
            unit_choice = st.selectbox(
                "Theme / Unit",
                [
                    "1. Cute Animals / Les Animaux",
                    "2. Yummy Food / La Nourriture",
                    "3. Vehicles / Les Transports",
                    "4. Nature / La Nature",
                    "5. Everyday Objects / Les Objets",
                ],
            )
            c1, c2 = st.columns(2)
            en_word = c1.text_input("English Word (e.g., Turtle)")
            fr_word = c2.text_input("French Word with Article (e.g., La Tortue)")
            phonetic = st.text_input("French Phonetic Guide (e.g., lah tor-tyoo)")
            shapes = st.text_input("Simple Shapes Breakdown (e.g., Half-circle shell + oval head + 4 legs)")
            prompt_en = st.text_input("English Coloring Prompt", value="Color your drawing with bright colors!")
            prompt_fr = st.text_input("French Coloring Prompt", value="Colorie ton dessin avec des couleurs vives !")

            if st.form_submit_button("Add Word to Dataset"):
                if en_word.strip() and fr_word.strip():
                    raw_list = json.loads(vocab_path.read_text(encoding="utf-8"))
                    slug = en_word.strip().lower().replace(" ", "_")
                    raw_list.append({
                        "unit": unit_choice,
                        "en": en_word.strip(),
                        "fr": fr_word.strip(),
                        "phonetic": phonetic.strip(),
                        "shapes": shapes.strip(),
                        "prompt_en": prompt_en.strip(),
                        "prompt_fr": prompt_fr.strip(),
                        "image_path": f"assets/{slug}_steps.png",
                    })
                    vocab_path.write_text(
                        json.dumps(raw_list, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8",
                    )
                    st.success(f"Added **{en_word.strip()} / {fr_word.strip()}**!")
                    st.rerun()
                else:
                    st.warning("Please enter both the English and French words.")

    # --- Section 4: Build & Download KDP Interior PDF ---
    st.subheader("📄 Generate KDP Interior PDF")
    if st.button("🚀 Build Drawing Book PDF", type="primary", key="build_drawing_pdf_btn"):
        with st.spinner("Generating KDP-ready interior PDF..."):
            build_pdf(json_file=str(vocab_path), output_pdf=output_pdf_path)
        st.success(f"Built `{output_pdf_path.name}` ({total_words * 2 + 4} pages)!")

    if output_pdf_path.exists():
        st.download_button(
            label=f"⬇️ Download {output_pdf_path.name}",
            data=output_pdf_path.read_bytes(),
            file_name=output_pdf_path.name,
            mime="application/pdf",
            key="download_drawing_pdf_btn",
        )
