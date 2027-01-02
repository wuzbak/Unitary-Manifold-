# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""
9-INFRASTRUCTURE/generate_live_status.py — Live Status JSON Generator

Produces um_live_status.json: a compact, machine-readable JSON document
containing all values that Base44 (or any frontend) needs to display live
repository status without maintaining its own parallel copy.

Designed for fetching from:
  https://raw.githubusercontent.com/wuzbak/Unitary-Manifold-/main/9-INFRASTRUCTURE/um_live_status.json

Cache recommendation: 1 hour (values change only on sprint merges).

Structure:
  meta            — version, sprint, date, source_of_truth
  tests           — passed, skipped, deselected, failed
  lean4           — historical declaration count, not discharged physics obligations
  pillars         — next_slot, hardgate_count, total_slots
  physics         — declared constants and explicitly qualified model inputs
  predictions     — live falsification-window verdicts
  open_gates      — active non-PASS gates (honest tension inventory)
  fetch_targets   — URLs for the two context files Base44 should fetch

Usage:
  python 9-INFRASTRUCTURE/generate_live_status.py          # writes um_live_status.json
  python 9-INFRASTRUCTURE/generate_live_status.py --check  # validate and compare committed output

Theory & scientific direction: ThomasCory Walker-Pearson.
Code, engineering, synthesis: GitHub Copilot (AI).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
STATUS_PATH = REPO_ROOT / "STATUS.md"
SPRINT_PLAN_PATH = REPO_ROOT / "docs" / "SPRINT_PLAN.md"
OUTPUT_PATH = REPO_ROOT / "9-INFRASTRUCTURE" / "um_live_status.json"

# ---------------------------------------------------------------------------
# Declared constants and model inputs, not universally action-derived quantities
# ---------------------------------------------------------------------------
PHYSICS_CONSTANTS = {
    "winding_number_n_w": 5,
    "cs_level_k_cs": 74,
    "braided_sound_speed_numerator": 12,
    "braided_sound_speed_denominator": 37,
    "braided_sound_speed_decimal": round(12 / 37, 6),
    "cmb_spectral_index_n_s": 0.9635,
    "tensor_to_scalar_ratio_r": 0.0315,
    "birefringence_low_branch_deg": 0.273,
    "birefringence_high_branch_deg": 0.331,
    "birefringence_derived_low_deg": 0.290,
    "birefringence_derived_high_deg": 0.351,
    "birefringence_admissible_window": [0.22, 0.38],
    "birefringence_gap_forbidden": [0.29, 0.31],
    "xi_c_consciousness_coupling": round(35 / 74, 6),
    "sentinel_capacity": round(12 / 37, 6),
    "kk_graviton_mass_tev": None,
    "kk_graviton_mass_status": "MODEL_DEPENDENT_UNESTABLISHED",
    "dark_matter_mass_window_tev": [0.8, 1.3],
    "quark_lepton_cl_split": round(-4 / 222, 6),
    "dimensions": 5,
    "planck_units": True,
}

# ---------------------------------------------------------------------------
# Live falsification-window verdicts — updated each sprint
# Keep aligned with STATUS.md, FALLIBILITY.md, CLAIM_MASTER_BOARD.md,
# GATEKEEPER_SUMMARY.md, TRUTH_LAYER.md, and the observation-gated freeze lanes.
# ---------------------------------------------------------------------------
PREDICTIONS = [
    {
        "id": "EXP-1",
        "name": "LiteBIRD CMB birefringence β",
        "status": "EXTERNAL_WAIT_ONLY",
        "sigma": 4.8,
        "measured_value": "β=0.277°±0.057° (ACT+Planck DR6)",
        "predicted_range": "[0.22°, 0.38°] excl. [0.29°–0.31°]",
        "verdict": "ACT+Planck DR6 remains consistent with the low branch, but the live lane stays external-wait-only pending LiteBIRD/SO discrimination.",
        "kill_condition": "β outside [0.22°,0.38°] OR β in [0.29°,0.31°]",
        "decision_window": "LiteBIRD ~2032 / Simons Observatory ~2028",
        "pillar": 795,
    },
    {
        "id": "EXP-2",
        "name": "DESI dark energy w_a",
        "status": "HIGH_TENSION",
        "verdict": "DESI DR2/Year 3 leaves the frozen-radion lane under high tension: BAO-only ≈2.07σ on w_a, combined BAO+CMB+SNe ≈2.75σ, 2D correlated tension ≈2.30σ; below the 3σ falsifier.",
        "kill_condition": "w_a ≠ 0 confirmed >3σ by ≥3 independent datasets",
        "decision_window": "DESI DR3 / late-2026 publication window",
        "pillar": 797,
    },
    {
        "id": "EXP-3",
        "name": "JUNO neutrino mass ordering + Δm²₁₂",
        "status": "TENSION_ESCALATED",
        "sigma": 1.71,
        "measured_value": "sin²θ₁₂=0.3092±0.0087",
        "verdict": "G4 tension 1.07σ→1.71σ (JUNO 2026 first data); NH preferred 2.2–2.3σ",
        "kill_condition": "IH confirmed >3σ OR Δm²₂₁ measured value excludes UM window",
        "decision_window": "JUNO Year 2 ~2027",
        "pillar": 796,
    },
    {
        "id": "EXP-4",
        "name": "CMB-S4 / ACT tensor-to-scalar ratio r",
        "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "verdict": "The code output r≈0.0315 is not itself a verified physical prediction. The previously cited ACT r<0.016 source is unrelated; BICEP/Keck XIII reports r_0.05<0.036 at 95% CL, but model pivot and likelihood compatibility remain unaudited.",
        "kill_condition": "r < 0.010 at >3σ (CMB-S4 ~2030)",
        "kill_condition_scope": "Historical routing threshold only; physical derivation, model pivot, primary likelihood and decision rule require reassessment before empirical use.",
        "references": ["docs/R_TENSION_FORMAL_STATUS.md", "https://arxiv.org/abs/2110.00483"],
        "decision_window": "Simons Observatory ~2027 / CMB-S4 ~2028-2030",
        "pillar": 793,
    },
    {
        "id": "EXP-5",
        "name": "HL-LHC KK graviton M_G*",
        "status": "MODEL_DEPENDENT_UNESTABLISHED",
        "verdict": "No universal PASS: historical Admission 10 separates M_KK≈1.04 TeV from the first graviton≈3.98 TeV and reports gluon-channel tension. P793's assumed braided spectrum instead computes ≈0.403 TeV, not its supplied 1 TeV headline. Spectrum, coupling and channel assumptions require reconciliation.",
        "kill_condition": "M_G* excluded up to 10 TeV",
        "kill_condition_scope": "Historical lane rule only; a physical exclusion requires a specified spectrum, coupling and detector channel.",
        "references": ["FALLIBILITY.md", "docs/CLAIM_MASTER_BOARD.md", "src/core/pillar793_graviton_mass_bound_kk.py"],
        "decision_window": "HL-LHC Run 4 2029–2033",
        "pillar": 793,
    },
    {
        "id": "EXP-6",
        "name": "nEDM@SNS neutron EDM",
        "status": "PASS",
        "verdict": "d_n≈7.8×10⁻²⁷ e·cm; current bound 1.8×10⁻²⁶ e·cm — PASS",
        "kill_condition": "d_n > 10⁻²⁶ e·cm confirmed",
        "decision_window": "nEDM@SNS ~2028",
        "pillar": 540,
    },
    {
        "id": "EXP-7",
        "name": "XENON-nT dark matter σ_SI",
        "status": "UNSUPPORTED",
        "verdict": "No physical cross-section or detector-limit comparison is established. The retained proxy is not an area; particle/mediator identity, recoil amplitude and mass-dependent limits remain unspecified. Neither a positive nor a null recoil result confirms or refutes this unspecified prediction.",
        "kill_condition": "σ_SI excluded above 10⁻⁴⁷ cm²",
        "kill_condition_scope": "Historical proxy threshold, not an operative physical falsifier without a dimensionally valid scattering prediction and mass-dependent detector contract.",
        "cross_section_cm2": None,
        "limit_ratio": None,
        "references": ["docs/TRUTH_LAYER.md#synthesis-repair-2026-10-05"],
        "decision_window": "XENON-nT ongoing",
        "pillar": 790,
    },
]

# ---------------------------------------------------------------------------
# Active open gates (honest tension inventory — not failures, honest status)
# ---------------------------------------------------------------------------
OPEN_GATES = [
    {
        "gate": "CKM_SHADOW_ARCHITECTURE_LIMIT_CERTIFIED",
        "description": "Flavor shared-root blocker remains open; assigned blocker contraction is not scientific progress.",
        "pillar": 1085,
    },
    {
        "gate": "FERMION_MAGNITUDE_RADII_ARCHITECTURE_LIMIT_CERTIFIED",
        "description": "Species-resolved RI geometry with bundle-moduli lock remains unresolved.",
        "pillar": 1085,
    },
    {
        "gate": "JARLSKOG_LAYER2_ARCHITECTURE_LIMIT_CERTIFIED",
        "description": "Global CKM phase geometry remains unresolved; no derived contraction or universal limit is established.",
        "pillar": 1085,
    },
    {
        "gate": "ALPHA_S_TYPE_B_FLOOR",
        "description": "Joint α_s/Higgs prediction requires a specified compactification and matching calculation.",
        "pillar": 1085,
    },
    {
        "gate": "HIGGS_MASS_ARCHITECTURE_LIMIT_WINDOW",
        "description": "Joint α_s/Higgs prediction requires a specified compactification and matching calculation.",
        "pillar": 1085,
    },
    {
        "gate": "CMB_AMP_CONFIRMED_IRREDUCIBLE",
        "description": "Independent CMB normalization and UM transfer corrections remain open; the reciprocal-bound irreducibility inference is invalid.",
        "pillar": 1085,
    },
    {
        "gate": "NON_PERTURBATIVE_QG_IRREDUCIBLE_LIMIT",
        "description": "Non-perturbative QG remains unresolved; declared O1–O4 obligations are not a universal impossibility theorem.",
        "pillar": 1085,
    },
    {
        "gate": "DESI_DR3_MONITORING",
        "description": "External wait only; frozen-radion dark-energy lane awaits DESI DR3.",
        "pillar": 1085,
    },
    {
        "gate": "LITEBIRD_BIREFRINGENCE",
        "description": "External wait only; birefringence lane awaits LiteBIRD.",
        "pillar": 1085,
    },
]

# ---------------------------------------------------------------------------
# Fetch targets for Base44
# ---------------------------------------------------------------------------
BASE_RAW_URL = "https://raw.githubusercontent.com/wuzbak/Unitary-Manifold-/main"
FETCH_TARGETS = {
    "live_status_json": f"{BASE_RAW_URL}/9-INFRASTRUCTURE/um_live_status.json",
    "ox_full_context_md": f"{BASE_RAW_URL}/9-INFRASTRUCTURE/ox_full_context.md",
    "status_md": f"{BASE_RAW_URL}/STATUS.md",
    "fallibility_md": f"{BASE_RAW_URL}/FALLIBILITY.md",
    "claim_master_board_md": f"{BASE_RAW_URL}/docs/CLAIM_MASTER_BOARD.md",
    "interrogator_kb_json": f"{BASE_RAW_URL}/public-site/data/interrogator-kb.json",
}


# ---------------------------------------------------------------------------
# Parser — extract live counts from STATUS.md
# ---------------------------------------------------------------------------

def _parse_status_md() -> dict:
    """Parse the canonical values from the first sprint entry in STATUS.md."""
    text = STATUS_PATH.read_text(encoding="utf-8")
    sprint_start = text.find("*v")
    sprint_entry = text[sprint_start:].split("\n\n", 1)[0].strip() if sprint_start >= 0 else text

    # Version + sprint label
    version_match = re.search(r"\*v([\d.]+) Sprint (\w+)", sprint_entry)
    version = version_match.group(1) if version_match else "unknown"
    sprint = version_match.group(2) if version_match else "unknown"

    # Date
    date_match = re.search(r"\((\d{4}-\d{2}-\d{2})\)", sprint_entry)
    date = date_match.group(1) if date_match else "unknown"

    # Test counts — parse canonical representations in priority order
    tests = _parse_canonical_test_counts(
        sprint_entry=sprint_entry,
        canonical_prefix=text[:sprint_start] if sprint_start >= 0 else text,
    )

    # Lean4 theorem count — first occurrence = latest sprint's final total
    lean4_matches = re.findall(r"Lean4[^)]*?(?:total\s+|→|\u2192)(\d{3,5})", sprint_entry)
    lean4_count = int(lean4_matches[0]) if lean4_matches else 0

    # Next pillar slot
    next_slot_match = re.search(r"next slot (\d+)", sprint_entry)
    next_slot = int(next_slot_match.group(1)) if next_slot_match else 0

    return {
        "version": version,
        "sprint": sprint,
        "date": date,
        "tests": tests,
        "lean4_theorem_count": lean4_count,
        "next_pillar_slot": next_slot,
    }


def _parse_canonical_test_counts(*, sprint_entry: str, canonical_prefix: str) -> dict[str, int]:
    primary_pattern = (
        r"~?([\d,]+)\s+passed\s*[·•]\s*(\d+)\s+skipped\s*[·•]\s*(\d+)\s+deselected\s*[·•]\s*(\d+)\s+failed"
    )
    match = re.search(primary_pattern, sprint_entry)
    if match:
        return {
            "passed": int(match.group(1).replace(",", "")),
            "skipped": int(match.group(2)),
            "deselected": int(match.group(3)),
            "failed": int(match.group(4)),
        }

    slash_match = re.search(
        r"Resumed combined regression record:\s*(?:\*\*)?([\d,]+)\s*/\s*(\d+)\s*/\s*(\d+)\s*/\s*(\d+)(?:\*\*)?",
        canonical_prefix,
        flags=re.IGNORECASE,
    )
    if slash_match:
        return {
            "passed": int(slash_match.group(1).replace(",", "")),
            "skipped": int(slash_match.group(2)),
            "deselected": int(slash_match.group(3)),
            "failed": int(slash_match.group(4)),
        }

    summary_matches = list(re.finditer(primary_pattern, canonical_prefix))
    if summary_matches:
        latest = summary_matches[-1]
        return {
            "passed": int(latest.group(1).replace(",", "")),
            "skipped": int(latest.group(2)),
            "deselected": int(latest.group(3)),
            "failed": int(latest.group(4)),
        }

    raise ValueError(
        "Unable to parse canonical test counts from STATUS.md. "
        "Expected sprint-entry bullet counts, resumed combined regression record, "
        "or a canonical preamble regression summary."
    )


def _parse_historical_continuity() -> list[dict[str, object]]:
    """Extract historical continuity entries from docs/SPRINT_PLAN.md."""
    try:
        text = SPRINT_PLAN_PATH.read_text(encoding="utf-8")
    except OSError:
        return []

    entries: list[dict[str, object]] = []
    pattern = re.compile(
        r"Historical continuity:\s+v(?P<version>[\d.]+)\s+Sprint\s+(?P<sprint>\w+)\s+"
        r"\((?P<pillars_label>Pillar|Pillars)\s+(?P<pillars>[\d\-–]+);\s+next slot\s+(?P<next_slot>\d+)\)"
    )
    for match in pattern.finditer(text):
        entries.append(
            {
                "version": match.group("version"),
                "sprint": match.group("sprint"),
                "pillars": match.group("pillars").replace("–", "-"),
                "next_slot": int(match.group("next_slot")),
            }
        )
    return entries


def build_live_status() -> dict:
    """Assemble the full live status document."""
    parsed = _parse_status_md()

    return {
        "_comment": "Auto-generated by 9-INFRASTRUCTURE/generate_live_status.py — do not edit manually. Fetch live from GitHub raw URL.",
        "_fetch_url": FETCH_TARGETS["live_status_json"],
        "_cache_ttl_seconds": 3600,
        "meta": {
            "version": parsed["version"],
            "sprint": parsed["sprint"],
            "date": parsed["date"],
            "source_of_truth": "https://github.com/wuzbak/Unitary-Manifold-/blob/main/STATUS.md",
            "generated_by": "9-INFRASTRUCTURE/generate_live_status.py",
            "regression_provenance": "Historical headline record; see docs/TRUTH_LAYER.md for this environment's verification.",
        },
        "tests": parsed["tests"],
        "lean4": {
            "theorem_count": parsed["lean4_theorem_count"],
            "count_scope": "HISTORICAL_DECLARATIONS_NOT_PHYSICAL_PROOF_OBLIGATIONS",
            "physical_proof_count": None,
        },
        "pillars": {
            "next_slot": parsed["next_pillar_slot"],
            "hardgate_count": 208,
            "total_slots": parsed["next_pillar_slot"] - 1,
        },
        "historical_continuity": _parse_historical_continuity(),
        "physics": PHYSICS_CONSTANTS,
        "scientific_assessment": {
            "scope": "FOUNDATION_REASSESSMENT",
            "closure_earned": False,
            "reference": "docs/TRUTH_LAYER.md#foundation-reassessment",
            "registry_labels": "Historical lane identifiers are retained; they do not establish universal impossibility theorems.",
            "photon_origin": "OPEN: a regular odd composite vanishes at an orbifold fixed point.",
            "cmb_normalization": "CALIBRATED: primordial normalization and transfer-spectrum errors are separate questions.",
            "flavor_uniqueness": "UNESTABLISHED: parity alone does not fix bulk masses or the internal gauge involution.",
            "uv_predictivity": "UNESTABLISHED: an empty declared parameter list is not a derivation.",
            "action_to_evolution": "PARTIAL: the default flow's field equations are action-derived within a 1-D periodic zero-mode perimeter (Pillar 1130), and linearized coordinate-time radion/transverse-gauge evolution is certified around constant-radion Minkowski space (Pillar 1138); the t-relaxation law remains declared, general nonlinear physical-time evolution is not certified, and the legacy flow remains phenomenological.",
        },
        "predictions": PREDICTIONS,
        "open_gates": OPEN_GATES,
        "fetch_targets": FETCH_TARGETS,
    }


def validate(data: dict) -> list[str]:
    """Return list of validation errors (empty = valid)."""
    errors = []
    if data["tests"]["failed"] != 0:
        errors.append(f"tests.failed = {data['tests']['failed']} (must be 0)")
    if data["tests"]["passed"] < 50000:
        errors.append(f"tests.passed = {data['tests']['passed']} (suspiciously low)")
    if data["lean4"]["theorem_count"] < 1000:
        errors.append(f"lean4.theorem_count = {data['lean4']['theorem_count']} (suspiciously low)")
    if data["pillars"]["next_slot"] < 801:
        errors.append(f"pillars.next_slot = {data['pillars']['next_slot']} (should be ≥ 801)")
    if data["physics"]["winding_number_n_w"] != 5:
        errors.append("physics.winding_number_n_w must be 5")
    if data["physics"]["cs_level_k_cs"] != 74:
        errors.append("physics.cs_level_k_cs must be 74")
    parsed = _parse_status_md()
    for field in ("version", "sprint", "date"):
        if data["meta"].get(field) != parsed[field] or parsed[field] == "unknown":
            errors.append(f"meta.{field} must match a known canonical STATUS.md value")
    if data["physics"].get("kk_graviton_mass_tev") is not None:
        errors.append("physics.kk_graviton_mass_tev must remain unset pending spectrum reconciliation")
    predictions = {row["id"]: row for row in data["predictions"]}
    if predictions.get("EXP-5", {}).get("status") != "MODEL_DEPENDENT_UNESTABLISHED":
        errors.append("EXP-5 must not assert PASS before spectrum/channel reconciliation")
    dark_matter = predictions.get("EXP-7", {})
    if dark_matter.get("status") != "UNSUPPORTED":
        errors.append("EXP-7 must remain UNSUPPORTED until a physical detector contract is derived")
    if dark_matter.get("cross_section_cm2") is not None or dark_matter.get("limit_ratio") is not None:
        errors.append("EXP-7 physical cross-section and limit ratio must remain unset")
    if predictions.get("EXP-2", {}).get("status") != "HIGH_TENSION":
        errors.append("EXP-2 must remain HIGH_TENSION until canonical truth surfaces change")
    if "DESI DR3" not in predictions.get("EXP-2", {}).get("decision_window", ""):
        errors.append("EXP-2 decision_window must mention DESI DR3")
    if predictions.get("EXP-4", {}).get("status") != "OBSERVATIONAL_COMPARISON_UNVERIFIED":
        errors.append("EXP-4 observational comparison remains unverified pending source and pivot audit")
    if "CMB-S4" not in predictions.get("EXP-4", {}).get("decision_window", ""):
        errors.append("EXP-4 decision_window must mention CMB-S4")
    required_open_gates = {
        "CKM_SHADOW_ARCHITECTURE_LIMIT_CERTIFIED",
        "FERMION_MAGNITUDE_RADII_ARCHITECTURE_LIMIT_CERTIFIED",
        "JARLSKOG_LAYER2_ARCHITECTURE_LIMIT_CERTIFIED",
        "ALPHA_S_TYPE_B_FLOOR",
        "HIGGS_MASS_ARCHITECTURE_LIMIT_WINDOW",
        "CMB_AMP_CONFIRMED_IRREDUCIBLE",
        "NON_PERTURBATIVE_QG_IRREDUCIBLE_LIMIT",
        "DESI_DR3_MONITORING",
        "LITEBIRD_BIREFRINGENCE",
    }
    live_gate_names = {row.get("gate") for row in data.get("open_gates", [])}
    missing_gates = sorted(required_open_gates - live_gate_names)
    if missing_gates:
        errors.append(f"open_gates missing required current lanes: {', '.join(missing_gates)}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate um_live_status.json")
    parser.add_argument("--check", action="store_true", help="Validate and compare output; exit non-zero if invalid or stale")
    parser.add_argument("--output", type=str, default=str(OUTPUT_PATH), help="Output path")
    args = parser.parse_args(argv)

    data = build_live_status()
    errors = validate(data)

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.check:
        out_path = Path(args.output)
        try:
            recorded = json.loads(out_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"ERROR: cannot read live-status artifact {out_path}: {exc}", file=sys.stderr)
            return 1
        if recorded != data:
            print(f"ERROR: stale live-status artifact {out_path}; run the generator", file=sys.stderr)
            return 1
        print(f"OK: um_live_status.json matches generated status (v{data['meta']['version']}, "
              f"{data['tests']['passed']:,} historical test passes, "
              f"{data['lean4']['theorem_count']} historical Lean4 declarations, "
              f"next slot {data['pillars']['next_slot']})")
        return 0

    out_path = Path(args.output)
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Written: {out_path} ({out_path.stat().st_size:,} bytes)")
    print(f"  version: v{data['meta']['version']} Sprint {data['meta']['sprint']}")
    print(f"  historical tests: {data['tests']['passed']:,} passed · {data['tests']['failed']} failed")
    print(f"  historical lean4 declarations: {data['lean4']['theorem_count']} (not physical proof obligations)")
    print(f"  next pillar slot: {data['pillars']['next_slot']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
