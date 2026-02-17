from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="12_TAX_ENGINE")
    ws.freeze_panes = "B7"
    ws["A7"] = "Taxable Revenue"
    ws["A8"] = "VAT Output"
    ws["A9"] = "VAT Input"
    ws["A10"] = "VAT Payable"
    ws["A11"] = "EBT Proxy"
    ws["A12"] = "CIT/Zakat"
    ws["A13"] = "WHT Tracker"

    for m in range(months):
        c = 2 + m
        col = ws.cell(row=1, column=c).column_letter
        ws.cell(row=7, column=c, value=f"='06_REVENUE_ENGINE_LASTMILE'!{col}10")
        ws.cell(row=8, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*'03_INPUTS_MASTER'!$F$20")
        ws.cell(row=9, column=c, value=f"='07_COGS_ENGINE_LASTMILE'!{col}9*'03_INPUTS_MASTER'!$F$20")
        ws.cell(row=10, column=c, value=f"={ws.cell(row=8,column=c).coordinate}-{ws.cell(row=9,column=c).coordinate}")
        ws.cell(row=11, column=c, value=f"='06_REVENUE_ENGINE_LASTMILE'!{col}10-'07_COGS_ENGINE_LASTMILE'!{col}9-'08_HR_PAYROLL_ENGINE'!{col}11-'09_OPEX_ENGINE'!{col}12")
        ws.cell(row=12, column=c, value=f"=MAX(0,{ws.cell(row=11,column=c).coordinate}*'03_INPUTS_MASTER'!$F$21)")
        ws.cell(row=13, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*'03_INPUTS_MASTER'!$F$22")
    add_export_block(ws, 120, {"VAT_PAYABLE": 10, "CIT_ZAKAT": 12, "WHT": 13}, months, ("Tax", "الضرائب"))
