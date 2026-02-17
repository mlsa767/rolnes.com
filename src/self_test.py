from __future__ import annotations

from openpyxl import load_workbook

from src.build_workbook import build_workbook
from src.utils_excel import load_spec


def run_self_test():
    path = build_workbook()
    spec = load_spec()
    wb = load_workbook(path)

    expected_order = spec["sheets_order"]
    if wb.sheetnames != expected_order:
        raise Exception(f"Sheet order mismatch. Expected {expected_order}, got {wb.sheetnames}")

    for sheet_name in spec["engine_sheets"]:
        ws = wb[sheet_name]
        headers = [ws.cell(row=6, column=2 + i).value for i in range(spec["months"])]
        if headers[0] != "M1" or headers[-1] != f"M{spec['months']}":
            raise Exception(f"Month headers missing on {sheet_name} B6:BI6")
        if ws.freeze_panes != "B7":
            raise Exception(f"Freeze pane not set to B7 on {sheet_name}")

    reg = wb["02_INPUTS_REGISTRY"]
    listed = {(reg.cell(row=r, column=2).value, reg.cell(row=r, column=3).value) for r in range(3, reg.max_row + 1)}
    yellow = set()
    for ws in wb.worksheets:
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
            for cell in row:
                if cell.fill and cell.fill.fgColor and cell.fill.fgColor.rgb == "00FFF2CC":
                    yellow.add((ws.title, cell.coordinate))
    if not yellow.issubset(listed):
        missing = sorted(yellow - listed)
        raise Exception(f"Yellow inputs missing in registry: {missing}")

    for sheet_name in [
        "05_CALENDAR_ENGINE",
        "06_REVENUE_ENGINE_LASTMILE",
        "07_COGS_ENGINE_LASTMILE",
        "08_HR_PAYROLL_ENGINE",
        "09_OPEX_ENGINE",
        "11_WORKING_CAPITAL_ENGINE",
        "12_TAX_ENGINE",
        "18_BUSINESSLINE_FREIGHT",
        "19_BUSINESSLINE_WAREHOUSING",
        "20_BUSINESSLINE_FULFILLMENT",
        "21_BUSINESSLINE_CROSSBORDER",
        "22_BUSINESSLINE_REVERSELOG",
        "23_BUSINESSLINE_OTHERS",
    ]:
        ws = wb[sheet_name]
        if ws["A120"].value != "EXPORT_TO_STATEMENTS":
            raise Exception(f"EXPORT block missing on {sheet_name}")

    fin = wb["13_FIN_STATEMENTS"]
    if fin["A26"].value != "BS Equation Check" or not fin["B26"].value:
        raise Exception("Balance sheet equation check cells missing in 13_FIN_STATEMENTS")

    print("Self-test passed")


if __name__ == "__main__":
    run_self_test()
