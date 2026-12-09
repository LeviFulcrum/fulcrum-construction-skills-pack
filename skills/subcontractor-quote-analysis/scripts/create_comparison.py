#!/usr/bin/env python3
"""
Subcontractor Quote Comparison — Template Generator

Creates a professionally formatted Excel workbook with all tabs needed for
tender analysis. The skill populates this template with extracted data.

Usage:
    python create_comparison.py --output "Quote_Comparison_MEP.xlsx" \
        --subbies "SubCo A,SubCo B,SubCo C" --currency GBP

Optional:
    --budget 500000          Include a budget column for variance analysis
    --package "M&E Install"  Package name for headers
    --scoring                Include the weighted scoring matrix tab
"""

import argparse
import sys
from datetime import date

try:
    from openpyxl import Workbook
    from openpyxl.styles import (
        Font, PatternFill, Alignment, Border, Side, numbers
    )
    from openpyxl.utils import get_column_letter
except ImportError:
    print("openpyxl not installed. Run: pip install openpyxl --break-system-packages")
    sys.exit(1)


# ── Colour palette ──────────────────────────────────────────────────────────
DARK_BLUE = "1F3864"
MID_BLUE = "2E75B6"
LIGHT_BLUE = "D6E4F0"
LIGHT_GREEN = "C6EFCE"
LIGHT_RED = "FFC7CE"
LIGHT_YELLOW = "FFEB9C"
WHITE = "FFFFFF"
LIGHT_GREY = "F2F2F2"
DARK_GREY = "404040"

# ── Style helpers ───────────────────────────────────────────────────────────
HEADER_FONT = Font(bold=True, color=WHITE, size=11, name="Calibri")
HEADER_FILL = PatternFill("solid", fgColor=DARK_BLUE)
SUBHEADER_FONT = Font(bold=True, color=DARK_GREY, size=10, name="Calibri")
SUBHEADER_FILL = PatternFill("solid", fgColor=LIGHT_BLUE)
BODY_FONT = Font(color=DARK_GREY, size=10, name="Calibri")
CURRENCY_FMT = '#,##0'
PERCENT_FMT = '0.0%'
THIN_BORDER = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9"),
)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)


def style_header_row(ws, row, max_col):
    """Apply header styling to a row."""
    for col in range(1, max_col + 1):
        cell = ws.cell(row=row, column=col)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER
        cell.border = THIN_BORDER


def style_subheader_row(ws, row, max_col):
    """Apply subheader styling to a row."""
    for col in range(1, max_col + 1):
        cell = ws.cell(row=row, column=col)
        cell.font = SUBHEADER_FONT
        cell.fill = SUBHEADER_FILL
        cell.alignment = CENTER
        cell.border = THIN_BORDER


def style_body_range(ws, start_row, end_row, max_col):
    """Apply body styling and alternating rows."""
    for r in range(start_row, end_row + 1):
        for c in range(1, max_col + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = BODY_FONT
            cell.border = THIN_BORDER
            cell.alignment = LEFT_WRAP
            if r % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=LIGHT_GREY)


def auto_width(ws, min_width=10, max_width=40):
    """Set column widths based on content, clamped to min/max."""
    for col_cells in ws.columns:
        col_letter = get_column_letter(col_cells[0].column)
        max_len = 0
        for cell in col_cells:
            if cell.value:
                max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = max(min_width, min(max_len + 2, max_width))


# ── Tab builders ────────────────────────────────────────────────────────────

def build_executive_summary(wb, subbies, package, currency, budget):
    ws = wb.active
    ws.title = "Executive Summary"
    ws.sheet_properties.tabColor = DARK_BLUE

    # Title block
    ws.merge_cells("A1:H1")
    ws["A1"] = f"SUBCONTRACTOR QUOTE ANALYSIS — {package.upper()}"
    ws["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
    ws["A1"].fill = PatternFill("solid", fgColor=DARK_BLUE)
    ws["A1"].alignment = Alignment(horizontal="center", vertical="center")

    ws["A3"] = "Date of Analysis:"
    ws["B3"] = date.today().strftime("%d %B %Y")
    ws["A4"] = "Package:"
    ws["B4"] = package
    ws["A5"] = "Currency:"
    ws["B5"] = currency
    ws["A6"] = "Number of Quotes:"
    ws["B6"] = len(subbies)
    if budget:
        ws["A7"] = "Budget Estimate:"
        ws["B7"] = budget
        ws["B7"].number_format = CURRENCY_FMT

    for r in range(3, 8):
        ws.cell(row=r, column=1).font = Font(bold=True, size=10, name="Calibri")
        ws.cell(row=r, column=2).font = BODY_FONT

    # Headline comparison table
    row = 9
    headers = ["Subcontractor", "Total Quoted", "Variance from Lowest", "Variance %"]
    if budget:
        headers += ["Variance from Budget", "Budget Variance %"]
    headers += ["Scope Coverage", "Overall Risk", "Notes"]

    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, len(headers))

    # Placeholder rows for each subbie
    for idx, sub in enumerate(subbies):
        r = row + 1 + idx
        ws.cell(row=r, column=1, value=sub)
        # Total Quoted — to be filled
        ws.cell(row=r, column=2).number_format = CURRENCY_FMT
        # Variance from lowest (formula placeholder)
        col_letter = get_column_letter(2)
        lowest_range = f"{col_letter}{row+1}:{col_letter}{row+len(subbies)}"
        ws.cell(row=r, column=3, value=f"={col_letter}{r}-MIN({lowest_range})")
        ws.cell(row=r, column=3).number_format = CURRENCY_FMT
        ws.cell(row=r, column=4, value=f"=IF(MIN({lowest_range})=0,0,{col_letter}{r}/MIN({lowest_range})-1)")
        ws.cell(row=r, column=4).number_format = PERCENT_FMT

    style_body_range(ws, row + 1, row + len(subbies), len(headers))

    # Key findings section
    findings_row = row + len(subbies) + 3
    ws.cell(row=findings_row, column=1, value="KEY FINDINGS")
    ws.cell(row=findings_row, column=1).font = Font(bold=True, size=12, color=DARK_BLUE, name="Calibri")
    for i in range(1, 6):
        ws.cell(row=findings_row + i, column=1, value=f"{i}.")
        ws.cell(row=findings_row + i, column=1).font = BODY_FONT
        ws.merge_cells(start_row=findings_row + i, start_column=2,
                       end_row=findings_row + i, end_column=8)

    # Clarifications section
    clar_row = findings_row + 8
    ws.cell(row=clar_row, column=1, value="CLARIFICATIONS REQUIRED")
    ws.cell(row=clar_row, column=1).font = Font(bold=True, size=12, color=DARK_BLUE, name="Calibri")
    for i in range(1, 6):
        ws.cell(row=clar_row + i, column=1, value=f"{i}.")
        ws.merge_cells(start_row=clar_row + i, start_column=2,
                       end_row=clar_row + i, end_column=8)

    auto_width(ws)
    ws.column_dimensions["A"].width = 22
    ws.column_dimensions["B"].width = 18


def build_price_comparison(wb, subbies, currency):
    ws = wb.create_sheet("Price Comparison")
    ws.sheet_properties.tabColor = MID_BLUE

    # Build header row
    headers = ["Ref", "Section", "Scope Item", "Unit", "Qty"]
    for sub in subbies:
        headers += [f"{sub} Rate", f"{sub} Total"]
    headers += ["Lowest", "Highest", "Spread %", "Notes"]

    for i, h in enumerate(headers, 1):
        ws.cell(row=1, column=i, value=h)
    style_header_row(ws, 1, len(headers))

    # 30 placeholder rows for data
    style_body_range(ws, 2, 31, len(headers))

    # Apply currency format to rate/total columns
    for idx in range(len(subbies)):
        rate_col = 6 + idx * 2
        total_col = 7 + idx * 2
        for r in range(2, 32):
            ws.cell(row=r, column=rate_col).number_format = CURRENCY_FMT
            ws.cell(row=r, column=total_col).number_format = CURRENCY_FMT

    # Lowest/Highest/Spread columns
    lowest_col = 6 + len(subbies) * 2
    highest_col = lowest_col + 1
    spread_col = highest_col + 1
    for r in range(2, 32):
        ws.cell(row=r, column=lowest_col).number_format = CURRENCY_FMT
        ws.cell(row=r, column=highest_col).number_format = CURRENCY_FMT
        ws.cell(row=r, column=spread_col).number_format = PERCENT_FMT

    # Total row placeholder
    total_row = 33
    ws.cell(row=total_row, column=3, value="TOTAL TENDER SUM")
    ws.cell(row=total_row, column=3).font = Font(bold=True, size=11, name="Calibri")
    for idx in range(len(subbies)):
        total_col = 7 + idx * 2
        col_l = get_column_letter(total_col)
        ws.cell(row=total_row, column=total_col,
                value=f"=SUM({col_l}2:{col_l}31)")
        ws.cell(row=total_row, column=total_col).number_format = CURRENCY_FMT
        ws.cell(row=total_row, column=total_col).font = Font(bold=True, size=11, name="Calibri")

    auto_width(ws)
    ws.freeze_panes = "F2"


def build_scope_exclusions(wb, subbies):
    ws = wb.create_sheet("Scope & Exclusions")
    ws.sheet_properties.tabColor = "C00000"

    headers = ["Ref", "Scope Item", "Required?"]
    for sub in subbies:
        headers.append(sub)
    headers += ["Risk Impact", "Estimated Cost if Excluded", "Notes"]

    for i, h in enumerate(headers, 1):
        ws.cell(row=1, column=i, value=h)
    style_header_row(ws, 1, len(headers))

    # Legend row
    legend_row = 2
    ws.cell(row=legend_row, column=1, value="KEY:")
    ws.cell(row=legend_row, column=2, value="INCL = Included | EXCL = Excluded | SILENT = Not mentioned | PARTIAL = Partially included")
    ws.cell(row=legend_row, column=1).font = Font(bold=True, italic=True, size=9, name="Calibri")
    ws.cell(row=legend_row, column=2).font = Font(italic=True, size=9, name="Calibri")
    ws.merge_cells(start_row=legend_row, start_column=2,
                   end_row=legend_row, end_column=len(headers))

    style_body_range(ws, 3, 32, len(headers))

    auto_width(ws)
    ws.freeze_panes = "D3"


def build_commercial_terms(wb, subbies):
    ws = wb.create_sheet("Commercial Terms")
    ws.sheet_properties.tabColor = "BF8F00"

    headers = ["Commercial Term"]
    for sub in subbies:
        headers.append(sub)
    headers += ["Standard Position", "Risk Flag"]

    for i, h in enumerate(headers, 1):
        ws.cell(row=1, column=i, value=h)
    style_header_row(ws, 1, len(headers))

    # Pre-populate standard commercial terms to compare
    terms = [
        "Payment Cycle",
        "Retention %",
        "Retention Release Mechanism",
        "Advance Payment Required",
        "Proposed Duration",
        "Start Date / Lead Time",
        "Key Materials Lead Times",
        "Design Responsibility",
        "PI Insurance Level",
        "PL Insurance Level",
        "EL Insurance Level",
        "Product Warranty Period",
        "Workmanship Warranty Period",
        "Defects Liability Period",
        "Daywork Labour Rate",
        "Daywork Plant Rate",
        "Daywork Materials Markup",
        "Quote Validity Period",
        "Key Personnel — PM",
        "Key Personnel — Site Foreman",
        "Subcontract Form Accepted",
        "Bond / Guarantee Offered",
        "Key Caveats",
    ]

    for idx, term in enumerate(terms):
        r = idx + 2
        ws.cell(row=r, column=1, value=term)

    style_body_range(ws, 2, 2 + len(terms), len(headers))
    auto_width(ws)
    ws.column_dimensions["A"].width = 30


def build_adjusted_comparison(wb, subbies, currency):
    ws = wb.create_sheet("Adjusted Comparison")
    ws.sheet_properties.tabColor = "548235"

    headers = ["Item"]
    for sub in subbies:
        headers.append(sub)

    for i, h in enumerate(headers, 1):
        ws.cell(row=1, column=i, value=h)
    style_header_row(ws, 1, len(headers))

    rows = [
        "Quoted Total",
        "",
        "ADD BACK: Excluded Scope Items",
        "(itemise each excluded scope item below)",
        "",
        "",
        "",
        "",
        "",
        "Subtotal — Excluded Scope",
        "",
        "ADD: Risk Allowance for Caveats",
        "(allowance for qualifications/conditions that may crystallise)",
        "",
        "ADJUSTED TOTAL",
        "",
        "Rank (1 = lowest adjusted)",
    ]

    for idx, label in enumerate(rows):
        r = idx + 2
        ws.cell(row=r, column=1, value=label)
        if label in ("Quoted Total", "Subtotal — Excluded Scope", "ADJUSTED TOTAL", "Rank (1 = lowest adjusted)"):
            ws.cell(row=r, column=1).font = Font(bold=True, size=11, name="Calibri")
            for c in range(2, len(headers) + 1):
                ws.cell(row=r, column=c).font = Font(bold=True, size=11, name="Calibri")
                ws.cell(row=r, column=c).number_format = CURRENCY_FMT

    style_body_range(ws, 2, 2 + len(rows), len(headers))
    auto_width(ws)
    ws.column_dimensions["A"].width = 45


def build_scoring_matrix(wb, subbies):
    ws = wb.create_sheet("Scoring Matrix")
    ws.sheet_properties.tabColor = "7030A0"

    headers = ["Criteria", "Weight"]
    for sub in subbies:
        headers += [f"{sub} Score (1-5)", f"{sub} Weighted"]
    headers.append("Notes")

    for i, h in enumerate(headers, 1):
        ws.cell(row=1, column=i, value=h)
    style_header_row(ws, 1, len(headers))

    criteria = [
        ("Price (adjusted)", 0.40),
        ("Scope Completeness", 0.20),
        ("Programme / Lead Time", 0.15),
        ("Commercial Terms", 0.15),
        ("Risk Profile", 0.10),
    ]

    for idx, (crit, weight) in enumerate(criteria):
        r = idx + 2
        ws.cell(row=r, column=1, value=crit)
        ws.cell(row=r, column=2, value=weight)
        ws.cell(row=r, column=2).number_format = PERCENT_FMT

        # Weighted score formulas
        for s_idx in range(len(subbies)):
            score_col = 3 + s_idx * 2
            weighted_col = 4 + s_idx * 2
            score_letter = get_column_letter(score_col)
            weight_letter = get_column_letter(2)
            ws.cell(row=r, column=weighted_col,
                    value=f"={score_letter}{r}*{weight_letter}{r}")
            ws.cell(row=r, column=weighted_col).number_format = '0.00'

    # Total weighted score row
    total_row = len(criteria) + 2
    ws.cell(row=total_row, column=1, value="TOTAL WEIGHTED SCORE")
    ws.cell(row=total_row, column=1).font = Font(bold=True, size=11, name="Calibri")
    for s_idx in range(len(subbies)):
        weighted_col = 4 + s_idx * 2
        col_l = get_column_letter(weighted_col)
        ws.cell(row=total_row, column=weighted_col,
                value=f"=SUM({col_l}2:{col_l}{total_row-1})")
        ws.cell(row=total_row, column=weighted_col).font = Font(bold=True, size=11, name="Calibri")
        ws.cell(row=total_row, column=weighted_col).number_format = '0.00'

    # Rank row
    rank_row = total_row + 1
    ws.cell(row=rank_row, column=1, value="RANK")
    ws.cell(row=rank_row, column=1).font = Font(bold=True, size=11, name="Calibri")

    style_body_range(ws, 2, rank_row, len(headers))
    auto_width(ws)
    ws.column_dimensions["A"].width = 28

    # Instructions
    instr_row = rank_row + 3
    ws.cell(row=instr_row, column=1, value="INSTRUCTIONS")
    ws.cell(row=instr_row, column=1).font = Font(bold=True, size=11, color=DARK_BLUE, name="Calibri")
    ws.cell(row=instr_row + 1, column=1,
            value="Score each subcontractor 1-5 for each criterion (1=poor, 5=excellent).")
    ws.cell(row=instr_row + 2, column=1,
            value="Adjust weights in column B to match your project priorities. Weights must sum to 100%.")
    ws.cell(row=instr_row + 3, column=1,
            value="Weighted scores calculate automatically. Use the Notes column to record rationale.")


# ── Main ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Create subcontractor quote comparison template")
    parser.add_argument("--output", required=True, help="Output filename")
    parser.add_argument("--subbies", required=True, help="Comma-separated subcontractor names")
    parser.add_argument("--currency", default="GBP", help="Currency code")
    parser.add_argument("--budget", type=float, default=None, help="Budget estimate")
    parser.add_argument("--package", default="[Package Name]", help="Work package name")
    parser.add_argument("--scoring", action="store_true", help="Include scoring matrix tab")
    args = parser.parse_args()

    subbies = [s.strip() for s in args.subbies.split(",")]
    if len(subbies) < 1:
        print("Error: at least one subcontractor name required.")
        sys.exit(1)

    wb = Workbook()
    build_executive_summary(wb, subbies, args.package, args.currency, args.budget)
    build_price_comparison(wb, subbies, args.currency)
    build_scope_exclusions(wb, subbies)
    build_commercial_terms(wb, subbies)
    build_adjusted_comparison(wb, subbies, args.currency)
    if args.scoring:
        build_scoring_matrix(wb, subbies)

    wb.save(args.output)
    print(f"Template created: {args.output}")
    print(f"  Subbies: {', '.join(subbies)}")
    print(f"  Currency: {args.currency}")
    print(f"  Tabs: {', '.join(wb.sheetnames)}")
    if args.scoring:
        print("  Scoring matrix: included")


if __name__ == "__main__":
    main()
