from __future__ import annotations

INPUT_DEFINITIONS = [
    ("NO_ASSUMPTIONS_MODE", "03_INPUTS_MASTER", "C3", "No assumptions mode", "وضع بدون افتراضات"),
    ("SCENARIO_FACTOR", "03_INPUTS_MASTER", "C4", "Scenario factor", "معامل السيناريو"),
    ("START_DATE", "03_INPUTS_MASTER", "C5", "Start date", "تاريخ البدء"),
    ("LM_SHIPMENTS_M1", "03_INPUTS_MASTER", "C10", "Last mile shipments M1", "شحنات الميل الأخير الشهر الأول"),
    ("LM_GROWTH", "03_INPUTS_MASTER", "C11", "Shipment growth %", "نسبة نمو الشحنات"),
    ("LM_AVG_TICKET", "03_INPUTS_MASTER", "C12", "Average ticket", "متوسط سعر الخدمة"),
    ("COGS_PCT", "03_INPUTS_MASTER", "C13", "COGS % of revenue", "نسبة التكلفة من الإيراد"),
    ("FTE", "03_INPUTS_MASTER", "C14", "FTE count", "عدد الموظفين"),
    ("AVG_SALARY", "03_INPUTS_MASTER", "C15", "Average salary", "متوسط الراتب"),
    ("GOSI_RATE", "03_INPUTS_MASTER", "C16", "GOSI rate", "نسبة التأمينات"),
    ("OPEX_BASE", "03_INPUTS_MASTER", "C17", "Monthly opex base", "مصروفات تشغيل أساسية"),
    ("DSO", "03_INPUTS_MASTER", "C18", "Days sales outstanding", "أيام التحصيل"),
    ("DPO", "03_INPUTS_MASTER", "C19", "Days payable outstanding", "أيام السداد"),
    ("VAT_RATE", "03_INPUTS_MASTER", "C20", "VAT rate", "ضريبة القيمة المضافة"),
    ("CIT_RATE", "03_INPUTS_MASTER", "C21", "CIT/Zakat rate", "نسبة ضريبة الدخل/الزكاة"),
    ("WHT_RATE", "03_INPUTS_MASTER", "C22", "Withholding tax rate", "نسبة ضريبة الاستقطاع"),
    ("BL18_ON", "03_INPUTS_MASTER", "C25", "Business line 18 toggle", "تشغيل خط الأعمال 18"),
    ("BL19_ON", "03_INPUTS_MASTER", "C26", "Business line 19 toggle", "تشغيل خط الأعمال 19"),
    ("BL20_ON", "03_INPUTS_MASTER", "C27", "Business line 20 toggle", "تشغيل خط الأعمال 20"),
    ("BL21_ON", "03_INPUTS_MASTER", "C28", "Business line 21 toggle", "تشغيل خط الأعمال 21"),
    ("BL22_ON", "03_INPUTS_MASTER", "C29", "Business line 22 toggle", "تشغيل خط الأعمال 22"),
    ("BL23_ON", "03_INPUTS_MASTER", "C30", "Business line 23 toggle", "تشغيل خط الأعمال 23")
]


def input_map() -> dict[str, tuple[str, str]]:
    return {key: (sheet, cell) for key, sheet, cell, *_ in INPUT_DEFINITIONS}
