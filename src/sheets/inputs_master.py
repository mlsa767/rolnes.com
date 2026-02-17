from openpyxl.styles import Font

from src.registry import INPUT_DEFINITIONS
from src.styles import YELLOW_FILL, BLUE_FILL


def build(ws):
    ws["A1"] = "03_INPUTS_MASTER"
    ws["A2"] = "English"
    ws["B2"] = "العربية"
    ws["A3"] = "No assumptions mode"
    ws["B3"] = "وضع بدون افتراضات"
    defaults = {
        "C3": False,
        "C4": 1.0,
        "C5": "2025-01-01",
        "C10": 10000,
        "C11": 0.02,
        "C12": 18,
        "C13": 0.58,
        "C14": 120,
        "C15": 5500,
        "C16": 0.12,
        "C17": 250000,
        "C18": 45,
        "C19": 50,
        "C20": 0.15,
        "C21": 0.20,
        "C22": 0.05,
        "C25": 0,
        "C26": 0,
        "C27": 0,
        "C28": 0,
        "C29": 0,
        "C30": 0,
    }
    for _key, _sheet, cell, en, ar in INPUT_DEFINITIONS:
        row = ws[cell].row
        ws.cell(row=row, column=1, value=en)
        ws.cell(row=row, column=2, value=ar)
        ws[cell] = defaults.get(cell, 0)
        ws[cell].fill = YELLOW_FILL

    ws["E2"] = "Blue defaults (not used by engines)"
    ws["F2"] = "افتراضات زرقاء غير مستخدمة"
    ws["E3"] = "Sample default"
    ws["F3"] = "افتراض أزرق"
    ws["G3"] = 999
    ws["G3"].fill = BLUE_FILL

    ws["E5"] = "Effective inputs"
    ws["F5"] = "المدخلات الفعالة"
    ws["E5"].font = Font(bold=True)
    ws["F5"].font = Font(bold=True)
    ws["E6"] = "Key"
    ws["F6"] = "Value"
    r = 7
    for key, _sheet, cell, *_ in INPUT_DEFINITIONS:
        if key.startswith("BL") or key == "NO_ASSUMPTIONS_MODE":
            ws.cell(row=r, column=5, value=key)
            ws.cell(row=r, column=6, value=f"={cell}")
        else:
            ws.cell(row=r, column=5, value=key)
            ws.cell(row=r, column=6, value=f"=IF($C$3,0,{cell}*$C$4)")
        r += 1
