from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="08_HR_PAYROLL_ENGINE")
    ws.freeze_panes = "B7"
    ws["A7"] = "FTE"
    ws["A8"] = "Average Salary"
    ws["A9"] = "Payroll"
    ws["A10"] = "GOSI Placeholder"
    ws["A11"] = "Total HR Cost"
    for m in range(months):
        c = 2 + m
        ws.cell(row=7, column=c, value="='03_INPUTS_MASTER'!$F$14")
        ws.cell(row=8, column=c, value="='03_INPUTS_MASTER'!$F$15")
        ws.cell(row=9, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*{ws.cell(row=8,column=c).coordinate}")
        ws.cell(row=10, column=c, value=f"={ws.cell(row=9,column=c).coordinate}*'03_INPUTS_MASTER'!$F$16")
        ws.cell(row=11, column=c, value=f"={ws.cell(row=9,column=c).coordinate}+{ws.cell(row=10,column=c).coordinate}")
    add_export_block(ws, 120, {"HR_COST": 11}, months, ("HR", "الموارد البشرية"))
