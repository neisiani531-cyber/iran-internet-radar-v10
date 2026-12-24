import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[3]
CONTRACTS = ROOT / "packages" / "contracts" / "v2"
FIXTURE = ROOT / "data" / "migration-pilots" / "A08_6_3_platform_evidence_pilot.json"


def _schema(name):
    schema = json.loads((CONTRACTS / f"{name}.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def test_platform_pilot_records_validate_against_v2_contracts():
    bundle = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert bundle["migration_mode"] == "SHADOW_PILOT_NOT_PRODUCTION"
    assert len(bundle["observations"]) == 2
    for record_type in ("sources", "indicators", "observations", "claims", "assessments"):
        assert bundle[record_type], f"pilot has no {record_type}"
    validators = {
        "sources": _schema("source"),
        "indicators": _schema("indicator"),
        "observations": _schema("observation"),
        "claims": _schema("claim"),
        "assessments": _schema("assessment"),
    }
    errors = []
    for record_type, validator in validators.items():
        for index, record in enumerate(bundle[record_type]):
            for error in validator.iter_errors(record):
                errors.append(f"{record_type}[{index}] {error.json_path}: {error.message}")
    assert not errors, "\\n".join(errors)


def test_pilot_does_not_promote_reported_platform_values_to_public_kpis():
    bundle = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert all(x["quality_state"] == "SOURCE_REPORTED" for x in bundle["observations"])
    assert all(x["allowed_use"] == ["RESEARCH_CONTEXT"] for x in bundle["observations"])
    assert all(x["decision"] == "ADMIT_RESEARCH" for x in bundle["assessments"])
    assert all("PUBLIC_DASHBOARD" not in x["allowed_use"] for x in bundle["assessments"])
    assert all(x["time"]["period_start"] is None for x in bundle["observations"])
