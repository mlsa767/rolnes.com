from __future__ import annotations

from pathlib import Path
from openpyxl import Workbook

from src.sheets import (
    calendar_engine,
    checks_audit,
    cogs_lastmile,
    fin_statements,
    hr_payroll,
    inputs_master,
    inputs_registry,
    opex_engine,
    placeholders,
    revenue_lastmile,
    tax_engine,
    working_capital,
)
from src.utils_excel import load_spec


def build_workbook(output_path: Path | None = None) -> Path:
    spec = load_spec()
    wb = Workbook()
    wb.remove(wb.active)

    for sheet_name in spec["sheets_order"]:
        wb.create_sheet(sheet_name)

    months = spec["months"]
    inputs_registry.build(wb["02_INPUTS_REGISTRY"])
    inputs_master.build(wb["03_INPUTS_MASTER"])
    placeholders.build_simple(wb["01_README"], "Logistics KSA 60M Model")
    placeholders.build_simple(wb["04_SCENARIO_DASHBOARD"], "Scenario Dashboard")
    calendar_engine.build(wb["05_CALENDAR_ENGINE"], months)
    revenue_lastmile.build(wb["06_REVENUE_ENGINE_LASTMILE"], months)
    cogs_lastmile.build(wb["07_COGS_ENGINE_LASTMILE"], months)
    hr_payroll.build(wb["08_HR_PAYROLL_ENGINE"], months)
    opex_engine.build(wb["09_OPEX_ENGINE"], months)
    placeholders.build_simple(wb["10_CAPEX_DEBT_ENGINE"], "Capex & Debt")
    working_capital.build(wb["11_WORKING_CAPITAL_ENGINE"], months)
    tax_engine.build(wb["12_TAX_ENGINE"], months)
    fin_statements.build(wb["13_FIN_STATEMENTS"], months)
    placeholders.build_simple(wb["14_KPI_DASHBOARD"], "KPI Dashboard")
    placeholders.build_simple(wb["15_SENSITIVITY"], "Sensitivity")
    placeholders.build_simple(wb["16_VALUATION"], "Valuation")
    checks_audit.build(wb["17_CHECKS_AUDIT"])

    for sheet_name, toggle in [
        ("18_BUSINESSLINE_FREIGHT", "C25"),
        ("19_BUSINESSLINE_WAREHOUSING", "C26"),
        ("20_BUSINESSLINE_FULFILLMENT", "C27"),
        ("21_BUSINESSLINE_CROSSBORDER", "C28"),
        ("22_BUSINESSLINE_REVERSELOG", "C29"),
        ("23_BUSINESSLINE_OTHERS", "C30"),
    ]:
        placeholders.build_disabled_business_line(wb[sheet_name], months, toggle)

    out = output_path or Path(spec["workbook_name"])
    wb.save(out)
    return out


if __name__ == "__main__":
    path = build_workbook()
    print(f"Workbook generated: {path}")
