import json
import os
from collections import defaultdict


def _resolve_path(json_path):
    """Resolves a relative path from the repository root."""
    if os.path.isabs(json_path):
        return json_path
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, json_path)


def load_full_units(json_path="data/units_en_fr.json"):
    """Loads full unit objects including English, French/target word, and phonetics."""
    full_path = _resolve_path(json_path)
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, dict) and "units" in data:
        normalized = {}
        for unit in data["units"]:
            title = f"Unit {unit['unit_number']}: {unit['title_en']} ({unit['title_fr']})"
            normalized[title] = unit["vocabulary"]
        return normalized

    return data


def load_units_for_puzzles(json_path="data/units_en_fr.json"):
    """Loads units from JSON and returns {unit_title: [(en, fr), ...]} tuples."""
    raw_data = load_full_units(json_path)
    formatted_units = {}
    for unit_title, items in raw_data.items():
        formatted_units[unit_title] = [(entry["en"], entry["fr"]) for entry in items]
    return formatted_units


def load_drawing_vocab(json_path="data/drawing_vocab.json"):
    """Loads the flat list of drawing items with resolved image paths and existence flags."""
    full_path = _resolve_path(json_path)
    with open(full_path, "r", encoding="utf-8") as f:
        items = json.load(f)

    enriched = []
    for item in items:
        entry = dict(item)
        rel_img = entry.get("image_path", "")
        resolved_img = _resolve_path(rel_img) if rel_img else ""
        entry["resolved_image_path"] = resolved_img
        entry["image_exists"] = bool(resolved_img and os.path.exists(resolved_img))
        enriched.append(entry)

    return enriched


def load_drawing_units(json_path="data/drawing_vocab.json"):
    """Groups drawing vocabulary items by their 'unit' theme for UI display or puzzle reuse."""
    items = load_drawing_vocab(json_path)
    grouped = defaultdict(list)
    for item in items:
        grouped[item["unit"]].append(item)
    return dict(grouped)
