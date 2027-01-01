from src.core.um_sos_registry import export_registry


def test_registry_contains_expected_pillars():
    payload = export_registry()
    pillars = {entry["pillar"] for entry in payload["entries"]}
    assert {435, 437, 442, 467, 468, 469, 475, 486}.issubset(pillars)
    assert payload["entry_count"] == len(payload["entries"])


def test_pillar442_hash_is_not_presented_as_preregistration():
    entry = next(entry for entry in export_registry()["entries"] if entry["pillar"] == 442)
    assert entry["status"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert entry["hash"] is None
    assert len(entry["historical_payload_hash"]) == 64
    assert entry["hash_scope"] == "HISTORICAL_LOCAL_PAYLOAD_ONLY"
    assert entry["tripwire"] is None


def test_pillar469_does_not_claim_preregistration():
    entry = next(entry for entry in export_registry()["entries"] if entry["pillar"] == 469)
    assert entry["status"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert entry["hash"] is None
    assert entry["tripwire"] is None


def test_registry_has_admissions():
    payload = export_registry()
    assert payload["admissions"]
    assert any("Admission 1" in record["name"] for record in payload["admissions"])
