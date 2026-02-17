from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="07_COGS_ENGINE_LASTMILE")
    ws.freeze_panes = "B7"
    ws["A7"] = "Revenue Ref"
    ws["A8"] = "COGS %"
    ws["A9"] = "COGS"
    ws["A10"] = "Gross Profit"
    for m in range(months):
        c = 2 + m
        ws.cell(row=7, column=c, value=f"='06_REVENUE_ENGINE_LASTMILE'!{ws.cell(row=10,column=c).column_letter}10")
        ws.cell(row=8, column=c, value="='03_INPUTS_MASTER'!$F$13")
        ws.cell(row=9, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*{ws.cell(row=8,column=c).coordinate}")
        ws.cell(row=10, column=c, value=f"={ws.cell(row=7,column=c).coordinate}-{ws.cell(row=9,column=c).coordinate}")
    add_export_block(ws, 120, {"COGS_LASTMILE": 9, "GROSS_PROFIT": 10}, months, ("Cost", "التكلفة"))
