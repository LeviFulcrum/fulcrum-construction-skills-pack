#!/usr/bin/env python3
"""
create_ncr.py — generate a construction Non-Conformance Report (.docx) from
structured JSON input, with embedded photos.

Usage:
  python create_ncr.py --input ncr_data.json --output NCR-001.docx [--photos p1.jpg p2.jpg ...]

The JSON payload structure is documented in SKILL.md. Photos are passed via
--photos and embedded into the Description section in order, sized to fit the
page width with the user-supplied caption beneath each.

Dependencies: python-docx (install with: pip install python-docx)
Optional for HEIC support: pillow-heif (pip install pillow-heif)
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_ALIGN_VERTICAL
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("ERROR: python-docx is not installed. Install with: pip install python-docx --break-system-packages")
    sys.exit(1)


# -------- Styling helpers --------

BRAND_DARK = RGBColor(0x1A, 0x1A, 0x1A)
BRAND_ACCENT = RGBColor(0x2A, 0x6E, 0xC6)  # brand blue
LIGHT_GREY = RGBColor(0x66, 0x66, 0x66)
TABLE_HEADER_FILL = "EDEFF2"


def set_cell_shading(cell, fill_hex):
    """Apply a background colour to a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tc_pr.append(shd)


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = BRAND_ACCENT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(2)
    # Bottom border
    p_pr = p._p.get_or_add_pPr()
    p_bdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '2A6EC6')
    p_bdr.append(bottom)
    p_pr.append(p_bdr)
    return p


def add_body_paragraph(doc, text, italic=False):
    p = doc.add_paragraph()
    run = p.add_run(text or "—")
    run.font.size = Pt(10)
    run.italic = italic
    p.paragraph_format.space_after = Pt(6)
    return p


# -------- Image sizing helper --------

def safe_load_image_path(path: str) -> str:
    """Return path if file exists and is a supported format. Otherwise warn and skip.
    Supported: JPG, JPEG, PNG. HEIC requires pillow-heif (optional)."""
    if not path:
        return None
    p = Path(path)
    if not p.exists():
        print(f"  ! photo not found, skipping: {path}", file=sys.stderr)
        return None
    ext = p.suffix.lower()
    if ext in ('.jpg', '.jpeg', '.png'):
        return str(p)
    if ext in ('.heic', '.heif'):
        # try pillow-heif conversion
        try:
            from pillow_heif import register_heif_opener
            from PIL import Image
            register_heif_opener()
            out_path = str(p.with_suffix('.jpg'))
            Image.open(p).convert('RGB').save(out_path, 'JPEG', quality=88)
            return out_path
        except ImportError:
            print(f"  ! HEIC photo skipped (pillow-heif not installed): {path}", file=sys.stderr)
            return None
        except Exception as e:
            print(f"  ! HEIC conversion failed for {path}: {e}", file=sys.stderr)
            return None
    print(f"  ! unsupported photo format ({ext}), skipping: {path}", file=sys.stderr)
    return None


# -------- Build the document --------

def build_ncr(data: dict, photo_paths: list, output_path: str):
    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.8)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

    # ----- Header band -----
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title_run = title_p.add_run("NON-CONFORMANCE REPORT")
    title_run.bold = True
    title_run.font.size = Pt(18)
    title_run.font.color.rgb = BRAND_DARK

    sub_p = doc.add_paragraph()
    sub_run = sub_p.add_run(f"{data.get('project', '—')}   |   {data.get('ncr_id', '—')}")
    sub_run.font.size = Pt(11)
    sub_run.font.color.rgb = LIGHT_GREY
    sub_p.paragraph_format.space_after = Pt(8)

    # ----- Identification table -----
    add_section_heading(doc, "Identification")

    table = doc.add_table(rows=4, cols=4)
    table.style = 'Light Grid Accent 1'
    table.autofit = False
    ident_rows = [
        ("Date raised", data.get('date_raised', ''), "Raised by", f"{data.get('raised_by', '')} ({data.get('raiser_role', '')})".strip(" ()")),
        ("Responsible trade / subcontractor", data.get('responsible_trade', ''), "Category", (data.get('category') or '').title()),
        ("Reference violated", data.get('reference_violated', ''), "Location", data.get('location', '')),
        ("Quantity affected", data.get('quantity_affected', '') or '—', "Photos attached", str(len(photo_paths) if photo_paths else 0)),
    ]
    for r, (k1, v1, k2, v2) in enumerate(ident_rows):
        cells = table.rows[r].cells
        for col_idx, (label, value) in enumerate(((k1, v1), (k2, v2))):
            label_cell = cells[col_idx * 2]
            value_cell = cells[col_idx * 2 + 1]
            label_cell.text = ""
            value_cell.text = ""
            lp = label_cell.paragraphs[0]
            lr = lp.add_run(label)
            lr.bold = True
            lr.font.size = Pt(9)
            lr.font.color.rgb = LIGHT_GREY
            vp = value_cell.paragraphs[0]
            vr = vp.add_run(str(value) if value else "—")
            vr.font.size = Pt(10)
            set_cell_shading(label_cell, TABLE_HEADER_FILL)

    # ----- Description -----
    add_section_heading(doc, "Description of non-conformance")
    add_body_paragraph(doc, data.get('description', ''))

    # Embed photos with captions
    if photo_paths:
        captions = data.get('photo_captions') or []
        for idx, raw_path in enumerate(photo_paths):
            resolved = safe_load_image_path(raw_path)
            if not resolved:
                continue
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run()
            try:
                run.add_picture(resolved, width=Inches(5.5))
            except Exception as e:
                print(f"  ! couldn't embed {raw_path}: {e}", file=sys.stderr)
                continue
            caption_text = captions[idx] if idx < len(captions) else f"Photo {idx + 1}"
            cp = doc.add_paragraph()
            cr = cp.add_run(f"Figure {idx + 1}. {caption_text}")
            cr.italic = True
            cr.font.size = Pt(9)
            cr.font.color.rgb = LIGHT_GREY
            cp.paragraph_format.space_after = Pt(8)

    # ----- Containment -----
    add_section_heading(doc, "Containment action")
    add_body_paragraph(doc, data.get('containment', ''))

    # ----- Root cause -----
    add_section_heading(doc, "Root cause analysis (5 Whys)")
    five_whys = data.get('five_whys') or []
    if five_whys:
        for i, why in enumerate(five_whys, start=1):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(f"Why {i}: ")
            run.bold = True
            run.font.size = Pt(10)
            run2 = p.add_run(why)
            run2.font.size = Pt(10)
    else:
        add_body_paragraph(doc, "—")

    # ----- Resolution -----
    add_section_heading(doc, "Resolution")
    resolution = data.get('resolution', '')
    p = doc.add_paragraph()
    run = p.add_run(f"Selected: ")
    run.bold = True
    run.font.size = Pt(10)
    run2 = p.add_run(resolution or "—")
    run2.font.size = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    if resolution and resolution.lower().startswith("accept as-is"):
        just = data.get('resolution_justification', '')
        jp = doc.add_paragraph()
        jr = jp.add_run("Justification: ")
        jr.bold = True
        jr.font.size = Pt(10)
        jr2 = jp.add_run(just or "—")
        jr2.font.size = Pt(10)
        jp.paragraph_format.space_after = Pt(6)

    # ----- Corrective action -----
    add_section_heading(doc, "Corrective action")
    add_body_paragraph(doc, data.get('corrective_action', ''))

    # ----- Preventive action -----
    add_section_heading(doc, "Preventive action")
    add_body_paragraph(doc, data.get('preventive_action', ''))

    # ----- Sign-off -----
    add_section_heading(doc, "Sign-off and closeout")

    signoff_table = doc.add_table(rows=5, cols=3)
    signoff_table.style = 'Light Grid Accent 1'
    headers = ["Role", "Name", "Date"]
    for c, h in enumerate(headers):
        hc = signoff_table.rows[0].cells[c]
        hc.text = ""
        hp = hc.paragraphs[0]
        hr = hp.add_run(h)
        hr.bold = True
        hr.font.size = Pt(9)
        hr.font.color.rgb = LIGHT_GREY
        set_cell_shading(hc, TABLE_HEADER_FILL)

    qm_default = data.get('quality_manager', '')
    rows = [
        ("Raised by (originator)", f"{data.get('raised_by', '')} ({data.get('raiser_role', '')})".strip(" ()"), data.get('date_raised', '')),
        ("Quality Manager (approval of resolution)", qm_default, ""),
        ("Engineer / Architect (if required)", "", ""),
        ("Closeout (verification of effectiveness)", "", ""),
    ]
    for r_idx, (role, name, date) in enumerate(rows, start=1):
        cells = signoff_table.rows[r_idx].cells
        cells[0].text = ""
        cells[1].text = ""
        cells[2].text = ""
        for col_idx, val in enumerate((role, name, date)):
            cp = cells[col_idx].paragraphs[0]
            cr = cp.add_run(val or "—")
            cr.font.size = Pt(10)
            if col_idx == 0:
                cr.bold = True

    # ----- Footer note -----
    note = doc.add_paragraph()
    note_run = note.add_run(
        f"Generated {datetime.now().strftime('%Y-%m-%d %H:%M')} via Fulcrum NCR Drafter. "
        f"Review before issuing."
    )
    note_run.font.size = Pt(8)
    note_run.italic = True
    note_run.font.color.rgb = LIGHT_GREY
    note.paragraph_format.space_before = Pt(16)

    # Save
    out_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(out_dir, exist_ok=True)
    doc.save(output_path)
    return output_path


# -------- CLI --------

def main():
    parser = argparse.ArgumentParser(description="Generate a construction NCR Word document.")
    parser.add_argument('--input', required=True, help='Path to the NCR JSON payload')
    parser.add_argument('--output', required=True, help='Output .docx path')
    parser.add_argument('--photos', nargs='*', default=[], help='Photo file paths to embed')
    args = parser.parse_args()

    with open(args.input, 'r', encoding='utf-8') as f:
        data = json.load(f)

    output = build_ncr(data, args.photos, args.output)
    print(f"OK NCR written to: {output}")


if __name__ == '__main__':
    main()
