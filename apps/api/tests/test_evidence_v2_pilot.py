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


def test_full_108_record_platform_migration_validates_against_v2_contracts():
    fixture = ROOT / "data" / "migration-pilots" / "A08_6_4_platform_full_migration.json"
    bundle = json.loads(fixture.read_text(encoding="utf-8"))
    assert bundle["migration_mode"] == "SHADOW_PILOT_NOT_PRODUCTION"
    assert len(bundle["legacy_records"]) == 108
    assert len(bundle["observations"]) == 108
    assert len(bundle["assessments"]) == 108
    assert len({x["observation_id"] for x in bundle["observations"]}) == 108
    assert len({x["indicator_id"] for x in bundle["indicators"]}) == len(bundle["indicators"])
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


def test_full_platform_migration_preserves_legacy_rows_and_blocks_unsafe_promotion():
    fixture = ROOT / "data" / "migration-pilots" / "A08_6_4_platform_full_migration.json"
    bundle = json.loads(fixture.read_text(encoding="utf-8"))
    legacy_ids = {x["id"] for x in bundle["legacy_records"]}
    migrated_ids = {x["observation_id"].removeprefix("OBS-") for x in bundle["observations"]}
    assert legacy_ids == migrated_ids
    assert all(x["quality_state"] in {"SOURCE_REPORTED", "CONFLICTED", "QUARANTINED"} for x in bundle["observations"])
    assert all(x["allowed_use"] == ["RESEARCH_CONTEXT"] for x in bundle["observations"] if x["quality_state"] != "QUARANTINED")
    assert all(x["allowed_use"] == ["NOT_FOR_USE"] for x in bundle["observations"] if x["quality_state"] == "QUARANTINED")
    assert all(x["status"] == "DRAFT" for x in bundle["indicators"])
    assert {x["cluster_id"] for x in bundle["discrepancy_register"]} == {
        "PLATFORM-DISCREPANCY-01", "PLATFORM-DISCREPANCY-02", "PLATFORM-DISCREPANCY-03"
    }
    assert len(bundle["discrepancy_register"]) == 3
