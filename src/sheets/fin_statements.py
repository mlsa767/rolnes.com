from src.utils_excel import set_month_headers


def build(ws, months: int):
    set_month_headers(ws, months, title="13_FIN_STATEMENTS")
    ws.freeze_panes = "B7"

    ws["A7"] = "P&L Revenue"
    ws["A8"] = "COGS"
    ws["A9"] = "Gross Profit"
    ws["A10"] = "HR"
    ws["A11"] = "OPEX"
    ws["A12"] = "EBIT"
    ws["A13"] = "Tax"
    ws["A14"] = "Net Income"

    ws["A20"] = "Balance Sheet - AR"
    ws["A21"] = "Balance Sheet - AP"
    ws["A22"] = "Cash (plug)"
    ws["A23"] = "Equity"
    ws["A24"] = "Assets"
    ws["A25"] = "Liabilities + Equity"
    ws["A26"] = "BS Equation Check"

    ws["A30"] = "Cash Flow - Net Income"
    ws["A31"] = "Change NWC"
    ws["A32"] = "Operating CF"

    for m in range(months):
        c = 2 + m
        col = ws.cell(row=1, column=c).column_letter
        ws.cell(row=7, column=c, value=f"='06_REVENUE_ENGINE_LASTMILE'!{col}121")
        ws.cell(row=8, column=c, value=f"='07_COGS_ENGINE_LASTMILE'!{col}121")
        ws.cell(row=9, column=c, value=f"={col}7-{col}8")
        ws.cell(row=10, column=c, value=f"='08_HR_PAYROLL_ENGINE'!{col}121")
        ws.cell(row=11, column=c, value=f"='09_OPEX_ENGINE'!{col}121")
        ws.cell(row=12, column=c, value=f"={col}9-{col}10-{col}11")
        ws.cell(row=13, column=c, value=f"='12_TAX_ENGINE'!{col}122")
        ws.cell(row=14, column=c, value=f"={col}12-{col}13")

        ws.cell(row=20, column=c, value=f"='11_WORKING_CAPITAL_ENGINE'!{col}121")
        ws.cell(row=21, column=c, value=f"='11_WORKING_CAPITAL_ENGINE'!{col}122")
        ws.cell(row=23, column=c, value=f"=IF({m==0},{col}14,{ws.cell(row=23,column=c-1).coordinate}+{col}14)")
        ws.cell(row=22, column=c, value=f"={col}23+{col}21-{col}20")
        ws.cell(row=24, column=c, value=f"={col}22+{col}20")
        ws.cell(row=25, column=c, value=f"={col}21+{col}23")
        ws.cell(row=26, column=c, value=f"={col}24-{col}25")

        prev_nwc = f"{ws.cell(row=20,column=c-1).coordinate}-{ws.cell(row=21,column=c-1).coordinate}" if m > 0 else "0"
        ws.cell(row=30, column=c, value=f"={col}14")
        ws.cell(row=31, column=c, value=f"=({col}20-{col}21)-({prev_nwc})")
        ws.cell(row=32, column=c, value=f"={col}30-{col}31")
