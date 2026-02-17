
def build(ws):
    ws["A1"] = "17_CHECKS_AUDIT"
    ws["A2"] = "Check"
    ws["B2"] = "Status"
    ws["C2"] = "Result"

    checks = [
        ("BS Equation", "=IF(MAX(ABS('13_FIN_STATEMENTS'!B26:BI26))<0.01,\"PASS\",\"FAIL\")"),
        ("No assumptions mode active", "=IF('03_INPUTS_MASTER'!C3,\"WARN\",\"PASS\")"),
        ("Business lines disabled", "=IF(SUM('03_INPUTS_MASTER'!C25:C30)=0,\"PASS\",\"WARN\")"),
    ]
    for i, (name, formula) in enumerate(checks, start=3):
        ws.cell(row=i, column=1, value=name)
        ws.cell(row=i, column=2, value=formula)
        ws.cell(row=i, column=3, value=f"=IF(B{i}=\"PASS\",1,IF(B{i}=\"WARN\",0.5,0))")

    ws["A10"] = "Health Score"
    ws["B10"] = "=AVERAGE(C3:C5)"
