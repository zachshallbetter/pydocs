"""Project the documented PYDocs flow with source links for each stage."""

from projections import result

CLI = "src/pydocs/cli.py"
API = "src/pydocs/api.py"
EXTRACTOR = "src/pydocs/extractor.py"
MODELS = "src/pydocs/models.py"


def step(key, kind, label, source):
    return {
        "id": key,
        "kind": kind,
        "label": label,
        "evidence": [{"kind": "file", "source": source}],
    }


def flow(start, end):
    return {"id": f"{start}:{end}", "kind": "flows-to", "from": start, "to": end}


result(
    schema="dag/v0",
    entities=[
        step("cli", "input", "CLI · file or stdin", CLI),
        step("api", "input", "Python API · file or text", API),
        step("extract", "processing", "Parse AST and attach tags", EXTRACTOR),
        step("records", "output", "AssociationNode records", MODELS),
        step("json", "output", "JSON · stdout or API string", CLI),
    ],
    relationships=[
        flow("cli", "api"),
        flow("api", "extract"),
        flow("extract", "records"),
        flow("records", "json"),
    ],
)
