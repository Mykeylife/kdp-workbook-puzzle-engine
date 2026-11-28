from src.data_loader import load_drawing_vocab, load_drawing_units
from src.build_drawing_book import build_pdf


def test_load_drawing_vocab_structure():
    items = load_drawing_vocab("data/drawing_vocab.json")
    assert isinstance(items, list)
    assert len(items) == 30

    required_keys = {
        "unit",
        "en",
        "fr",
        "phonetic",
        "shapes",
        "prompt_en",
        "prompt_fr",
        "image_path",
        "resolved_image_path",
        "image_exists",
    }
    for item in items:
        assert required_keys.issubset(item.keys())
        assert item["en"].strip() != ""
        assert item["fr"].strip() != ""


def test_load_drawing_units_grouping():
    grouped = load_drawing_units("data/drawing_vocab.json")
    assert len(grouped) == 5
    for unit_title, entries in grouped.items():
        assert len(entries) == 6


def test_build_drawing_book_pdf(tmp_path):
    pdf_out = tmp_path / "test_drawing_book.pdf"
    build_pdf(json_file="data/drawing_vocab.json", output_pdf=pdf_out)
    assert pdf_out.exists()
    assert pdf_out.stat().st_size > 10_000
