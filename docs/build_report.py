"""Builds the project report as Word (.docx) and Markdown.

Usage (from the project folder):  python docs/build_report.py
Output: docs/DCOMP320_Project_Report.docx, docs/project_report.md,
        docs/test_results.txt, docs/sample_outputs/

Format required by the assignment: Tahoma, size 10, line spacing 1.15, justified.
(Headings are slightly larger and code listings use a monospaced font.)
"""

from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

from docx import Document                                         # noqa: E402
from docx.enum.table import WD_TABLE_ALIGNMENT                    # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK           # noqa: E402
from docx.oxml import OxmlElement                                 # noqa: E402
from docx.oxml.ns import qn                                       # noqa: E402
from docx.shared import Cm, Inches, Pt, RGBColor                          # noqa: E402
from PIL import Image                                             # noqa: E402

import report_content                                             # noqa: E402
import reporting                                                  # noqa: E402
from visualizations import theme as T                             # noqa: E402

NAVY = RGBColor(0x0A, 0x23, 0x42)
FONT = "Tahoma"
DIAGRAMS = os.path.join(ROOT, "diagrams")


# ------------------------------------------------------------ docx helpers
STUDIO = {"05_hanoi_visualization.png", "06_tree_diagram.png", "11_huffman_tree.png", "14_fig1_graph.png", "18_fig2_graph.png", "22_studio_home.png"}
SHOT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots")


def set_font(style, name=FONT, size=None, bold=None, color=None):
    style.font.name = name
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        fonts.attrib.pop(qn(attr), None)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        fonts.set(qn(attr), name)
    if size:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color


def shade(cell_or_par, fill):
    el = cell_or_par._tc.get_or_add_tcPr() if hasattr(cell_or_par, "_tc") else cell_or_par._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    el.append(shd)


def add_field(paragraph, instr, placeholder=""):
    for kind, text in (("begin", None), (None, instr), ("separate", None), (None, placeholder), ("end", None)):
        run = paragraph.add_run()
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
            run._r.append(el)
        elif text is instr:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = instr
            run._r.append(el)
        else:
            run.text = text


def new_document() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.54)
    sec.top_margin = sec.bottom_margin = Cm(2.3)
    normal = doc.styles["Normal"]
    set_font(normal, size=10)
    pf = normal.paragraph_format
    pf.line_spacing = 1.15
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_after = Pt(6)
    for name, size, before in (("Heading 1", 15, 6), ("Heading 2", 11.5, 12), ("Heading 3", 10, 8)):
        st = doc.styles[name]
        set_font(st, size=size, bold=True, color=NAVY)
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.line_spacing = 1.15
    for name in ("List Bullet", "Caption"):
        set_font(doc.styles[name], size=10)
    # footer with page number
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("DCOMP320 Data Structures and Algorithm  |  Final Project  |  Page ")
    run.font.size = Pt(8)
    add_field(footer, "PAGE", "1")
    for r in footer.runs:
        r.font.size = Pt(8)
        r.font.name = FONT
    # ask Word to refresh the table of contents when the file is opened
    settings = doc.settings.element
    upd = OxmlElement("w:updateFields")
    upd.set(qn("w:val"), "true")
    settings.append(upd)
    return doc


def make_banner() -> str:
    logo = T.logo_image()
    w = 1500
    h = int(w * 0.3)
    banner = Image.new("RGB", (w, h), (0, 0, 0))
    scale = (h * 0.7) / logo.height
    resized = logo.resize((int(logo.width * scale), int(logo.height * scale)))
    banner.paste(resized, ((w - resized.width) // 2, (h - resized.height) // 2))
    path = os.path.join(ROOT, "assets", "logo_banner.png")
    banner.save(path)
    return path


def cover(doc: Document) -> None:
    doc.add_picture(make_banner(), width=Cm(15.9))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    lines = [
        ("Limkokwing University of Creative Technology, Sierra Leone", 13, True),
        ("Department of Information and Communication Technology", 11, False),
        ("", 10, False),
        ("DCOMP320", 20, True),
        ("Data Structures and Algorithm", 16, True),
        ("", 10, False),
        ("FINAL PROJECT", 14, True),
        ("Group Project (30% of the module)", 11, False),
        ("Tower of Hanoi, Binary Tree Traversals, Huffman Coding and Graph Algorithms", 11, False),
        ("", 10, False),
        ("Semester 03&05  |  Academic period: September 2026 to February 2027", 10, False),
    ]
    for text, size, bold in lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        if size >= 13:
            r.font.color.rgb = NAVY
    doc.add_paragraph()
    table = doc.add_table(rows=1, cols=3)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for cell, text in zip(table.rows[0].cells, ["Group member name", "Student ID", "Contribution"]):
        cell.text = ""
        run = cell.paragraphs[0].add_run(text)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        shade(cell, "0A2342")
    for name, sid in MEMBERS:
        cells = table.add_row().cells
        cells[0].text = name
        cells[1].text = sid
        cells[2].text = "[Contribution]"
    doc.add_paragraph()
    for label, value in (("Examiner / Lecturer", "Amandus Benjamin Coker (as named in the assignment)"),
                         ("Lecturer contact (from the assignment)", "amandus.bcoker@limkokwing.edu.sl"),
                         ("GitHub repository", "[paste the repository link here]"),
                         ("Date of submission", "[date]")):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(f"{label}: ")
        r.bold = True
        p.add_run(value)
    doc.add_page_break()


MEMBERS = [("Joshua Osangie Kamara", "905004108"), ("Abraham Bobson Turay", "905004736"),
           ("Isatu Bah", "905004741"), ("Nusaibatu Kabba", "905004364"),
           ("Princess Kpundeh", "905003651")]


def toc(doc: Document, blocks) -> None:
    h = doc.add_paragraph()
    r = h.add_run("Table of Contents")
    r.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = NAVY
    entries = [(k, t) for k, *rest in blocks for t in ([rest[0]] if k in ("h1", "h2") else [])]
    first = True
    for i, (kind, text) in enumerate(entries):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.left_indent = Cm(0 if kind == "h1" else 0.8)
        if first:
            for kindname, instr in (("begin", None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ("separate", None)):
                run = p.add_run()
                if kindname:
                    el = OxmlElement("w:fldChar")
                    el.set(qn("w:fldCharType"), kindname)
                    run._r.append(el)
                else:
                    el = OxmlElement("w:instrText")
                    el.set(qn("xml:space"), "preserve")
                    el.text = instr
                    run._r.append(el)
            first = False
        run = p.add_run(text)
        run.bold = kind == "h1"
        if i == len(entries) - 1:
            end = p.add_run()
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), "end")
            end._r.append(el)
    note = doc.add_paragraph()
    n = note.add_run("Page numbers: in Word press Ctrl+A then F9 (or answer Yes when Word offers to update fields) "
                     "to fill in the page numbers. Delete this line afterwards.")
    n.italic = True
    n.font.size = Pt(8)
    doc.add_page_break()


def add_table(doc, header, rows, small):
    size = 8 if small else 10
    table = doc.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for cell, text in zip(table.rows[0].cells, header):
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(255, 255, 255)
        shade(cell, "0A2342")
    for r_i, row in enumerate(rows):
        cells = table.add_row().cells
        for cell, text in zip(cells, row):
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(str(text))
            run.font.size = Pt(size)
            if r_i % 2:
                shade(cell, "F5F2EB")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_code(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(8)
    shade(p, "F5F2EB")
    lines = text.replace("\t", "    ").split("\n")
    for i, line in enumerate(lines):
        run = p.add_run(line)
        run.font.name = "Consolas"
        run._r.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Consolas")
        run.font.size = Pt(7.5)
        if i < len(lines) - 1:
            run.add_break()


def render_docx(blocks, path):
    doc = new_document()
    cover(doc)
    toc(doc, blocks)
    fig_no = shot_no = 0
    for block in blocks:
        kind = block[0]
        if kind in ("h1", "h2", "h3"):
            doc.add_heading(block[1], level=int(kind[1]))
        elif kind == "p":
            doc.add_paragraph(block[1])
        elif kind == "bullets":
            for item in block[1]:
                doc.add_paragraph(item, style="List Bullet")
        elif kind == "code":
            add_code(doc, block[1])
        elif kind == "table":
            add_table(doc, block[1], block[2], block[3])
        elif kind == "img":
            fig_no += 1
            doc.add_picture(os.path.join(DIAGRAMS, block[1]), width=Cm(15.5))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap = doc.add_paragraph(f"Figure {fig_no}: {block[2]}", style="Caption")
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif kind == "shot":
            shot_no += 1
            names = [t.strip() for t in re.split(r"[/,]| \.\.\. ", block[2]) if t.strip().endswith(".png")]
            have = [n for n in names if os.path.exists(os.path.join(SHOT_DIR, n))]
            missing = [n for n in names if n not in have]
            for n in have:                                   # genuine captures found in screenshots/
                pic = doc.add_paragraph()
                pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pic.add_run().add_picture(os.path.join(SHOT_DIR, n), width=Inches(5.9))
            if missing or not names:
                table = doc.add_table(rows=1, cols=1)
                table.style = "Table Grid"
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                cell = table.rows[0].cells[0]
                cell.text = ""
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for _ in range(3):
                    p.add_run().add_break()
                r = p.add_run("[Insert your screenshot here]\nSave the capture as: " + (", ".join(missing) if missing else block[2]))
                r.italic = True
                r.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
                for _ in range(3):
                    p.add_run().add_break()
            cap = doc.add_paragraph(f"Screenshot {shot_no}: {block[1].replace('Screenshot: ', '')}" + (" (" + ("captured from the running DCOMP320 Studio" if all(n in STUDIO for n in have) else "captured from the running program") + ")" if have else ""), style="Caption")
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif kind == "pagebreak":
            doc.add_page_break()
    doc.save(path)


# ----------------------------------------------------------------- markdown
def render_md(blocks, path):
    out = ["# DCOMP320 Data Structures and Algorithm - Final Project Report", "",
           "Limkokwing University of Creative Technology, Sierra Leone - Department of Information and "
           "Communication Technology - Group Project - Semester 03&05 (September 2026 to February 2027)", "",
           "Examiner: Amandus Benjamin Coker (as named in the assignment). Group members: [add names]. "
           "GitHub repository: [add link].", "",
           "> The printable version with the required formatting (Tahoma 10, 1.15 spacing, justified) is "
           "`DCOMP320_Project_Report.docx`. This Markdown file has the same content.", ""]
    fig_no = shot_no = 0
    for block in blocks:
        kind = block[0]
        if kind == "h1":
            out += ["", f"## {block[1]}", ""]
        elif kind == "h2":
            out += ["", f"### {block[1]}", ""]
        elif kind == "h3":
            out += ["", f"#### {block[1]}", ""]
        elif kind == "p":
            out += [block[1], ""]
        elif kind == "bullets":
            out += [f"- {i}" for i in block[1]] + [""]
        elif kind == "code":
            out += ["```text", block[1], "```", ""]
        elif kind == "table":
            header, rows = block[1], block[2]
            out.append("| " + " | ".join(header) + " |")
            out.append("|" + "|".join("---" for _ in header) + "|")
            for row in rows:
                out.append("| " + " | ".join(str(c).replace("|", "/") for c in row) + " |")
            out.append("")
        elif kind == "img":
            fig_no += 1
            out += [f"![Figure {fig_no}: {block[2]}](../diagrams/{block[1]})", "", f"*Figure {fig_no}: {block[2]}*", ""]
        elif kind == "shot":
            shot_no += 1
            out += [f"> **[Screenshot {shot_no} - to be captured by the group]** {block[1].replace('Screenshot: ', '')} "
                    f"(save as `{block[2]}`)", ""]
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(out))


def main():
    blocks, test_output, summary = report_content.build_blocks()
    with open(os.path.join(HERE, "test_results.txt"), "w", encoding="utf-8") as handle:
        handle.write(test_output)
    outputs = os.path.join(HERE, "sample_outputs")
    os.makedirs(outputs, exist_ok=True)
    for name, text in (("hanoi_3_disks.txt", reporting.hanoi_report(3)), ("binary_tree.txt", reporting.tree_report()),
                       ("huffman.txt", reporting.huffman_report("abcde")),
                       ("graph_figure1.txt", reporting.graph_report(1)), ("graph_figure2.txt", reporting.graph_report(2))):
        with open(os.path.join(outputs, name), "w", encoding="utf-8") as handle:
            handle.write(text.strip() + "\n")
    render_md(blocks, os.path.join(HERE, "project_report.md"))
    render_docx(blocks, os.path.join(HERE, "DCOMP320_Project_Report.docx"))
    print("Tests:", summary)
    print("Report written to docs/DCOMP320_Project_Report.docx and docs/project_report.md")


if __name__ == "__main__":
    main()
