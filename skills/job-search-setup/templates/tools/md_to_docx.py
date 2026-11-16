"""Turn a CV or cover letter .md into a plain, ATS friendly .docx.
Usage: py tools/md_to_docx.py path/to/cv.md [more.md ...]
Writes the .docx next to each .md (same name).
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

HEADING_COLOR = RGBColor(0x1F, 0x3A, 0x5F)


def add_runs(par, text):
    # **bold** support, everything else plain
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part:
            run = par.add_run(part)
            run.bold = i % 2 == 1


def convert(md_path: Path):
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    sec.left_margin = sec.right_margin = Cm(2)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(4)

    first = True
    for raw in md_path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("# "):
            p = doc.add_paragraph()
            r = p.add_run(line[2:].strip())
            r.bold = True
            r.font.size = Pt(20)
            p.paragraph_format.space_after = Pt(2)
            first = False
            continue
        if line.startswith("## ") or line.startswith("### "):
            p = doc.add_paragraph()
            r = p.add_run(line.lstrip("#").strip().upper())
            r.bold = True
            r.font.size = Pt(12)
            r.font.color.rgb = HEADING_COLOR
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            continue
        m = re.match(r"^\s*(?:\d+\.|[*•])\s+(.*)", line)
        if m:
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, m.group(1))
            p.paragraph_format.space_after = Pt(2)
            continue
        p = doc.add_paragraph()
        add_runs(p, line)
        if first:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    out = md_path.with_suffix(".docx")
    doc.save(out)
    return out


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print("wrote", convert(Path(arg)))
