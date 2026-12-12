import argparse
import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SRC_DIR)
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from data_loader import load_units_for_puzzles, load_full_units
from puzzle_engine import generate_word_search, generate_crossword
from pdf_exporter import (
    PAGE_WIDTH,
    PAGE_HEIGHT,
    MARGIN,
    draw_tracing_page,
    draw_word_search_page,
    draw_crossword_page,
    draw_answer_key_pages,
    draw_certificate_page,
)
from coding_puzzles import (
    BINARY_PICTURES,
    generate_robot_maze,
    draw_robot_maze_page,
    draw_binary_pixel_page,
    draw_coding_answer_key,
)
from comic_engine import COMIC_EPISODES
from pdf_renderer import render_comic_page, draw_comic_title_page


class NumberedCanvas(canvas.Canvas):
    """Automatically adds 'Page X' footers to every page except the Title Page (page 1)."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        for page_index, state in enumerate(self._saved_page_states):
            self.__dict__.update(state)
            if page_index > 0:
                self.draw_page_number(page_index)
            super().showPage()
        super().save()

    def draw_page_number(self, display_num):
        self.setFont("Helvetica", 9.5)
        self.setFillColor(colors.darkgray)
        self.drawCentredString(PAGE_WIDTH / 2, MARGIN - 22, f"— {display_num} —")
        self.setFillColor(colors.black)


def draw_title_page(c, book_title, book_subtitle):
    """Renders a clean KDP Title Page with safe text wrapping."""
    c.setLineWidth(3)
    c.rect(MARGIN, MARGIN, PAGE_WIDTH - 2 * MARGIN, PAGE_HEIGHT - 2 * MARGIN)

    max_text_width = PAGE_WIDTH - 2 * MARGIN - 40

    c.setFont("Helvetica-Bold", 26)
    title_lines = simpleSplit(book_title, "Helvetica-Bold", 26, max_text_width)
    y = PAGE_HEIGHT - 200
    for line in title_lines:
        c.drawCentredString(PAGE_WIDTH / 2, y, line)
        y -= 34

    y -= 12
    c.setFont("Helvetica", 13)
    c.setFillColor(colors.darkgray)
    sub_lines = simpleSplit(book_subtitle, "Helvetica", 13, max_text_width)
    for line in sub_lines:
        c.drawCentredString(PAGE_WIDTH / 2, y, line)
        y -= 20

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 420, "This Workbook Belongs To:")
    c.setLineWidth(1.2)
    c.line(150, PAGE_HEIGHT - 465, PAGE_WIDTH - 150, PAGE_HEIGHT - 465)

    c.setFont("Helvetica", 11)
    c.drawCentredString(PAGE_WIDTH / 2, MARGIN + 45, "8.5\" x 11\" Activity & Brain Puzzle Edition")
    c.showPage()


def append_vocab_section(c, json_path, unit_solutions):
    """Appends Trace, Word Search, and Crossword pages for a JSON dataset."""
    puzzle_units = load_units_for_puzzles(json_path)
    full_units = load_full_units(json_path)

    for unit_title, words in puzzle_units.items():
        draw_tracing_page(c, unit_title, full_units[unit_title])

        ws_grid, ws_ans, ws_words = generate_word_search(words, size=10)
        cw_grid, cw_placed = generate_crossword(words, size=12)

        draw_word_search_page(c, unit_title, ws_grid, ws_words)
        draw_crossword_page(c, unit_title, cw_grid, cw_placed)
        unit_solutions.append((unit_title, ws_ans, cw_grid))


def build_workbook(mode="full", output_path="output/complete_kdp_workbook.pdf"):
    full_output_path = os.path.join(BASE_DIR, output_path)
    os.makedirs(os.path.dirname(full_output_path), exist_ok=True)

    c = canvas.Canvas(full_output_path, pagesize=letter)
    unit_solutions = []

    if mode == "comics":
        draw_comic_title_page(
            c,
            "MES PREMIÈRES BD RIGOLOTES !",
            "Funny French–English Comic Book & Puzzles for Kids (Ages 4–9)"
        )
        puzzle_units = load_units_for_puzzles("data/units_en_fr.json")

        for unit_title, episode in COMIC_EPISODES.items():
            render_comic_page(c, episode)

            if unit_title in puzzle_units:
                words = puzzle_units[unit_title]
                ws_grid, ws_ans, ws_words = generate_word_search(words, size=10)
                cw_grid, cw_placed = generate_crossword(words, size=12)
                draw_word_search_page(c, unit_title, ws_grid, ws_words)
                draw_crossword_page(c, unit_title, cw_grid, cw_placed)
                unit_solutions.append((unit_title, ws_ans, cw_grid))

        if unit_solutions:
            draw_answer_key_pages(c, unit_solutions)
        draw_certificate_page(c, "Super Bilingual Comic Reader & Puzzle Master")

    elif mode == "bilingual":
        draw_title_page(
            c,
            "ENGLISH–FRENCH WORKBOOK",
            "Bilingual Vocabulary, Handwriting & Brain Puzzles (Ages 5–8)"
        )
        append_vocab_section(c, "data/units_en_fr.json", unit_solutions)
        draw_answer_key_pages(c, unit_solutions)
        draw_certificate_page(c, "English–French Visual Vocabulary Workbook")

    elif mode == "coding":
        draw_title_page(
            c,
            "SCREEN-FREE CODING & LOGIC",
            "Unplugged Algorithms, Robot Mazes & Binary Pixel Art (Ages 6–9)"
        )
        append_vocab_section(c, "data/units_coding_kids.json", unit_solutions)

        maze_solutions = []
        for level in range(1, 9):
            grid, _, arrows = generate_robot_maze(grid_size=6, num_obstacles=min(4 + level, 10))
            draw_robot_maze_page(c, level, grid, arrows)
            maze_solutions.append(arrows)

        for title, matrix in BINARY_PICTURES.items():
            draw_binary_pixel_page(c, title, matrix)

        draw_answer_key_pages(c, unit_solutions)
        draw_coding_answer_key(c, maze_solutions, BINARY_PICTURES)
        draw_certificate_page(c, "Screen-Free Logic & Coding Workbook")

    elif mode == "full":
        draw_title_page(
            c,
            "MEGA KIDS ACTIVITY WORKBOOK",
            "Bilingual French–English, Unplugged Coding & Brain Puzzles"
        )
        append_vocab_section(c, "data/units_en_fr.json", unit_solutions)
        append_vocab_section(c, "data/units_coding_kids.json", unit_solutions)

        maze_solutions = []
        for level in range(1, 9):
            grid, _, arrows = generate_robot_maze(grid_size=6, num_obstacles=min(4 + level, 10))
            draw_robot_maze_page(c, level, grid, arrows)
            maze_solutions.append(arrows)

        for title, matrix in BINARY_PICTURES.items():
            draw_binary_pixel_page(c, title, matrix)

        draw_answer_key_pages(c, unit_solutions)
        draw_coding_answer_key(c, maze_solutions, BINARY_PICTURES)
        draw_certificate_page(c, "Mega Kids Bilingual & Coding Workbook")

    c.save()
    print(f"[SUCCESS] Generated '{mode}' KDP workbook at: {full_output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="KDP Workbook Puzzle Engine CLI")
    parser.add_argument(
        "--mode",
        choices=["full", "bilingual", "coding", "comics"],
        default="full",
        help="Choose workbook type: 'full', 'bilingual', 'coding', or 'comics'"
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Custom output PDF path"
    )
    args = parser.parse_args()

    default_outputs = {
        "full": "output/mega_65page_kdp_workbook.pdf",
        "bilingual": "output/bilingual_en_fr_kdp.pdf",
        "coding": "output/screen_free_coding_kdp.pdf",
        "comics": "output/funny_bilingual_comics_kdp.pdf",
    }
    target_out = args.out if args.out else default_outputs[args.mode]
    build_workbook(mode=args.mode, output_path=target_out)
