from src.registry import INPUT_DEFINITIONS


def build(ws):
    ws["A1"] = "02_INPUTS_REGISTRY"
    ws.append(["Input Key", "Sheet", "Cell", "EN Label", "AR Label"])
    for row in INPUT_DEFINITIONS:
        ws.append(list(row))
