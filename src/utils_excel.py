from __future__ import annotations

import json
from pathlib import Path
from openpyxl.utils import get_column_letter


def load_spec() -> dict:
    spec_path = Path(__file__).resolve().parent / "spec" / "workbook_spec.json"
    return json.loads(spec_path.read_text(encoding="utf-8"))


def month_col(month_index: int, start_col: int = 2) -> int:
    return start_col + month_index


def month_cell(row: int, month_index: int, start_col: int = 2) -> str:
    return f"{get_column_letter(month_col(month_index, start_col))}{row}"


def set_month_headers(ws, months: int, start_row: int = 6, start_col: int = 2, title: str | None = None):
    if title:
        ws["A1"] = title
    ws["A2"] = "English"
    ws["B2"] = "العربية"
    for i in range(months):
        col = start_col + i
        ws.cell(row=start_row, column=col, value=f"M{i+1}")


def add_export_block(ws, row_start: int, metrics: dict[str, int], months: int, en_ar_label: tuple[str, str]):
    ws.cell(row=row_start, column=1, value="EXPORT_TO_STATEMENTS")
    ws.cell(row=row_start, column=2, value="تصدير إلى القوائم")
    r = row_start + 1
    for metric, source_row in metrics.items():
        ws.cell(row=r, column=1, value=metric)
        ws.cell(row=r, column=2, value=en_ar_label[1])
        for m in range(months):
            col = 2 + m
            source = ws.cell(row=source_row, column=col).coordinate
            ws.cell(row=r, column=col, value=f"={source}")
        r += 1
