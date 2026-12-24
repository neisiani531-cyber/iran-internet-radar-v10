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


def test_cra57_130_indicator_registry_is_metadata_only():
    fixture = ROOT / "data" / "migration-pilots" / "A08_6_4_cra57_metadata_registry.json"
    bundle = json.loads(fixture.read_text(encoding="utf-8"))
    assert len(bundle["legacy_catalog_records"]) == 130
    assert len(bundle["indicators"]) == 130
    assert bundle["observations"] == []
    assert all(x["status"] == "DRAFT" for x in bundle["indicators"])
    assert bundle["migration_mode"] == "METADATA_CANDIDATES_ONLY_NO_OBSERVATIONS"
    validator = _schema("indicator")
    errors = [f"{i} {e.json_path}: {e.message}" for i, x in enumerate(bundle["indicators"]) for e in validator.iter_errors(x)]
    assert not errors, "\\n".join(errors)
    assert bundle["assessments"][0]["decision"] == "HOLD"
    assert bundle["assessments"][0]["allowed_use"] == ["NOT_FOR_USE"]


def test_adsl_fixed_access_sheet_pilot_preserves_cells_and_aggregate_lineage():
    fixture = ROOT / "data" / "migration-pilots" / "A08_6_4_adsl_fixed_access_sheet.json"
    bundle = json.loads(fixture.read_text(encoding="utf-8"))
    assert len(bundle["indicators"]) == 24
    assert len(bundle["observations"]) == 406
    assert len(bundle["assessments"]) == 406
    assert bundle["migration_metadata"]["provider_rows"] == 22
    assert bundle["migration_metadata"]["original_xlsx_library_reference_found"] is True
    assert bundle["migration_metadata"]["original_xlsx_raw_bytes_available"] is False
    assert all(x["quality_state"] == "TRANSCRIBED_UNVERIFIED" for x in bundle["observations"])
    assert all(x["allowed_use"] == ["RESEARCH_CONTEXT"] for x in bundle["observations"])
    assert any(x["geography"]["code"] == "REPORTED_TOTAL" for x in bundle["observations"])
    assert all(x["status"] == "DRAFT" for x in bundle["indicators"])
    validators = {
        "sources": _schema("source"),
        "indicators": _schema("indicator"),
        "observations": _schema("observation"),
        "assessments": _schema("assessment"),
    }
    errors = []
    for record_type, validator in validators.items():
        for index, record in enumerate(bundle[record_type]):
            for error in validator.iter_errors(record):
                errors.append(f"{record_type}[{index}] {error.json_path}: {error.message}")
    assert not errors, "\\n".join(errors)

# Re-run contract validation after canonical SHA256 source hash enum correction.



def test_migration_bundles_match_archived_legacy_snapshots_exactly():
    platform = json.loads((ROOT / "data/migration-pilots/A08_6_4_platform_full_migration.json").read_text(encoding="utf-8"))
    platform_raw = json.loads((ROOT / "data/legacy-intake/platform-report-complete.source.json").read_text(encoding="utf-8"))
    assert platform["legacy_records"] == platform_raw["records"]

    cra = json.loads((ROOT / "data/migration-pilots/A08_6_4_cra57_metadata_registry.json").read_text(encoding="utf-8"))
    cra_raw = json.loads((ROOT / "data/legacy-intake/cra57-v917-official-catalog.source.json").read_text(encoding="utf-8"))
    assert cra["legacy_catalog_records"] == cra_raw["observations"]

    adsl = json.loads((ROOT / "data/migration-pilots/A08_6_4_adsl_fixed_access_sheet.json").read_text(encoding="utf-8"))
    access_raw = json.loads((ROOT / "data/legacy-intake/command-access-normalized.source.json").read_text(encoding="utf-8"))
    assert adsl["legacy_sheet_snapshot"] == next(x for x in access_raw["speed"] if x["sheet"] == "ADSL")
    assert adsl["migration_metadata"]["row_reconciliation"]["rows_with_all_7_speed_bands_missing"] == 6
    assert adsl["migration_metadata"]["row_reconciliation"]["overall_sum_difference"] == 0


def test_all_fixed_access_speed_shards_validate_and_reconcile_to_legacy_source():
    legacy = json.loads((ROOT / "data/legacy-intake/command-access-normalized.source.json").read_text(encoding="utf-8"))
    fixtures = sorted((ROOT / "data/migration-pilots").glob("A08_6_5_speed_*.json"))
    assert len(fixtures) == 12
    bundles = [json.loads(p.read_text(encoding="utf-8")) for p in fixtures]
    assert sum(len(b["indicators"]) for b in bundles) == 288
    assert sum(len(b["observations"]) for b in bundles) == 7424
    all_obs = {}
    for bundle in bundles:
        assert bundle["migration_mode"] == "SHADOW_PILOT_NOT_PRODUCTION"
        s = next(x for x in legacy["speed"] if x["id"] == bundle["migration_metadata"]["sheet_id"])
        assert bundle["legacy_sheet_snapshot"] == s
        assert all(x["status"] == "DRAFT" for x in bundle["indicators"])
        for obs in bundle["observations"]:
            assert obs["observation_id"] not in all_obs
            all_obs[obs["observation_id"]] = obs
    expected = 0
    expected_quarantine = 0
    for s in legacy["speed"]:
        index_to_indicator = {}
        cats = [("PERSON", "person_index"), ("LEGAL", "legal_index"), ("TOTAL", "total_index")]
        for bi, band in enumerate(s["bands"], 1):
            for cat, field in cats:
                index_to_indicator[band[field]] = f"IND-SPEED-{s['id'].upper()}-B{bi:02d}-{cat}"
        for cat, _field in cats:
            index_to_indicator[21 + cats.index((cat, _field))] = f"IND-SPEED-{s['id'].upper()}-OVERALL-{cat}"
        for ri, row in enumerate(s["rows"] + [{**s["total"], "_aggregate": True, "company": "جمع گزارش‌شده"}]):
            for idx, value in enumerate(row["values"]):
                if value is None:
                    continue
                expected += 1
                col = idx + 3
                def excel_col(n):
                    out = ""
                    while n:
                        n, rem = divmod(n - 1, 26)
                        out = chr(65 + rem) + out
                    return out
                oid = f"OBS-{s['id'].upper()}-{'TOTAL' if row.get('_aggregate') else 'R' + str(row['row'])}-C{excel_col(col)}"
                assert oid in all_obs
                obs = all_obs[oid]
                assert obs["value"] == value
                assert obs["indicator_id"] == index_to_indicator[idx]
                if not row.get("_aggregate"):
                    assert obs["geography"]["code"] == f"OP-{s['id'].upper()}-R{row['row']}"
                    assert obs["geography"]["code"] != "OP-UNKNOWN"
                if isinstance(value, (int, float)) and not float(value).is_integer():
                    expected_quarantine += 1
                    assert obs["quality_state"] == "QUARANTINED"
                    assert obs["allowed_use"] == ["NOT_FOR_USE"]
                else:
                    assert obs["quality_state"] == "TRANSCRIBED_UNVERIFIED"
    assert expected == len(all_obs) == 7424
    assert expected_quarantine == 39


def test_all_fixed_access_port_shards_preserve_every_column_and_value():
    legacy = json.loads((ROOT / "data/legacy-intake/command-access-normalized.source.json").read_text(encoding="utf-8"))
    fixtures = sorted((ROOT / "data/migration-pilots").glob("A08_6_5_port_*.json"))
    assert len(fixtures) == 36
    bundles = [json.loads(p.read_text(encoding="utf-8")) for p in fixtures]
    assert sum(len(b["indicators"]) for b in bundles) == 1309
    assert sum(len(b["observations"]) for b in bundles) == 33252
    all_obs = {}
    columns_by_sheet = {}
    for bundle in bundles:
        assert bundle["migration_mode"] == "SHADOW_PILOT_NOT_PRODUCTION"
        sheet_id = bundle["migration_metadata"]["sheet_id"]
        columns_by_sheet.setdefault(sheet_id, []).extend(x["column"] for x in bundle["column_snapshot"])
        for obs in bundle["observations"]:
            assert obs["observation_id"] not in all_obs
            all_obs[obs["observation_id"]] = obs
            assert obs["quality_state"] in {"TRANSCRIBED_UNVERIFIED", "QUARANTINED", "CONFLICTED"}
            assert obs["allowed_use"] in (["RESEARCH_CONTEXT"], ["NOT_FOR_USE"])
    expected = 0
    expected_quarantine = 0
    expected_conflicts = set()
    for s in legacy["ports"]:
        assert sorted(columns_by_sheet[s["id"]]) == sorted(x["column"] for x in s["columns"])
        rows = s["rows"] + [{**s["total"], "_aggregate": True, "province": "مجموع گزارش‌شده کشوری", "iso": "IR"}]
        provider_groups = {}
        for ci, column in enumerate(s["columns"]):
            provider_groups.setdefault(column["provider"], []).append((ci, column))
        for row in rows:
            for provider, entries in provider_groups.items():
                installed = next(((i, c) for i, c in entries if c["metric"] == "کل منصوبه"), None)
                active = next(((i, c) for i, c in entries if c["metric"] in {"کل دایری", "کل دايري"}), None)
                if installed and active:
                    iv, av = row["values"][installed[0]], row["values"][active[0]]
                    if iv is not None and av is not None and av > iv + 1e-6:
                        geo = "TOTAL" if row.get("_aggregate") else row["iso"]
                        expected_conflicts.add(f"OBS-{s['id'].upper()}-{geo}-C{installed[1]['column']:03d}")
                        expected_conflicts.add(f"OBS-{s['id'].upper()}-{geo}-C{active[1]['column']:03d}")
        for row in rows:
            for ci, column in enumerate(s["columns"]):
                value = row["values"][ci]
                if value is None:
                    continue
                expected += 1
                oid = f"OBS-{s['id'].upper()}-{'TOTAL' if row.get('_aggregate') else row['iso']}-C{column['column']:03d}"
                assert oid in all_obs
                obs = all_obs[oid]
                assert obs["value"] == value
                assert obs["indicator_id"] == f"IND-PORT-{s['id'].upper()}-C{column['column']:03d}"
                if oid in expected_conflicts:
                    assert obs["quality_state"] == "CONFLICTED"
                    assert obs["allowed_use"] == ["RESEARCH_CONTEXT"]
                elif isinstance(value, (int, float)) and not float(value).is_integer():
                    expected_quarantine += 1
                    assert obs["quality_state"] == "QUARANTINED"
                    assert obs["allowed_use"] == ["NOT_FOR_USE"]
                else:
                    assert obs["quality_state"] == "TRANSCRIBED_UNVERIFIED"
    assert expected == len(all_obs) == 33252
    assert expected_quarantine == 243
    assert len(expected_conflicts) == 172


def test_fixed_access_migration_records_pass_all_v2_schemas_and_remain_shadow_only():
    validators = {
        "sources": _schema("source"),
        "indicators": _schema("indicator"),
        "observations": _schema("observation"),
        "claims": _schema("claim"),
        "assessments": _schema("assessment"),
    }
    fixtures = sorted((ROOT / "data/migration-pilots").glob("A08_6_5_speed_*.json"))
    fixtures += sorted((ROOT / "data/migration-pilots").glob("A08_6_5_port_*.json"))
    assert len(fixtures) == 48
    errors = []
    for path in fixtures:
        bundle = json.loads(path.read_text(encoding="utf-8"))
        assert bundle["migration_mode"] == "SHADOW_PILOT_NOT_PRODUCTION"
        for record_type, validator in validators.items():
            for index, record in enumerate(bundle[record_type]):
                for error in validator.iter_errors(record):
                    errors.append(f"{path.name}:{record_type}[{index}] {error.json_path}: {error.message}")
    assert not errors, "\\n".join(errors)


def test_cra57_page19_satellite_bandwidth_correction_preserves_raw_lineage():
    catalog = json.loads((ROOT / "public/data/v917-official-catalog.json").read_text(encoding="utf-8"))
    raw = json.loads((ROOT / "data/legacy-intake/cra57-v917-official-catalog.source.json").read_text(encoding="utf-8"))
    corrected = next(x for x in catalog["observations"] if x["id"] == "CRA57-SAT-MHZ")
    original = next(x for x in raw["observations"] if x["id"] == "CRA57-SAT-MHZ")
    assert corrected["value"] == 32.01
    assert corrected["unit"] == "MHz"
    assert original["value"] == 320.01
    assert "physical page 19" in corrected["note"]


def test_cra57_page27_download_throughput_is_not_mislabeled_as_latency():
    catalog = json.loads((ROOT / "public/data/v917-official-catalog.json").read_text(encoding="utf-8"))
    expected = {
        "CRA57-MCI-ping3g": 4.26, "CRA57-MCI-ping4g": 22.78,
        "CRA57-MTN-ping3g": 2.84, "CRA57-MTN-ping4g": 16.07,
        "CRA57-RIGHTEL-ping3g": 3.82, "CRA57-RIGHTEL-ping4g": 19.39,
    }
    by_id = {x["id"]: x for x in catalog["observations"]}
    for key, value in expected.items():
        row = by_id[key]
        assert row["value"] == value
        assert row["unit"] == "Mbps"
        assert row["canonical_measure"] in {"download_throughput_3g", "download_throughput_4g"}
        assert "not latency" in row["note"]
        assert "download throughput" in row["en"].lower()
    comparison = json.loads((ROOT / "public/data/cra57-operator-comparison.json").read_text(encoding="utf-8"))
    metrics = {x["key"]: x for x in comparison["metrics"]}
    for key in ("ping3g", "ping4g"):
        assert metrics[key]["semantic_measure"] == "download_throughput"
        assert metrics[key]["canonical_key"] == f"download_throughput_{key[-2:]}"


def test_cra57_original_pdf_recovery_and_visual_qa_register_is_consistent():
    corrections = json.loads((ROOT / "data/quality-overrides/CRA57_130_VISUAL_QA_CORRECTIONS.json").read_text(encoding="utf-8"))
    matrix = json.loads((ROOT / "docs/audits/cra57-indicator-to-ui-matrix.json").read_text(encoding="utf-8"))
    assert corrections["source"]["pages"] == 28
    assert corrections["source"]["byte_size"] == 2518778
    assert corrections["source"]["sha256"] == "3ca563e683de5aa30e55ae65b282dabca36d7d63fc63edbad83d6b304bfe0210"
    reviewed = [x for x in matrix["indicators"] if x.get("visual_qa_evidence", {}).get("audit_id") == "A08.6.6-CRA57-PDF-RECOVERY"]
    assert len(reviewed) == 130
    sat = next(x for x in reviewed if x["id"] == "CRA57-SAT-MHZ")
    assert sat["verified_value"] == 32.01
    assert sat["transcribed_value"] == 320.01
