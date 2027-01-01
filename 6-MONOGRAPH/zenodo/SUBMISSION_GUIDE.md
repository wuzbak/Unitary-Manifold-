# Zenodo Submission Guide
## The Unitary Manifold — Current-Version Update Workflow

Use this guide to publish a **new version** of the existing Zenodo record (`10.5281/zenodo.19584531`) without stale metadata drift.

---

## 1) Start from canonical status surfaces

Before uploading, verify these are aligned:

- `STATUS.md`
- `docs/mas_tracker.yml`
- `docs/CLAIM_MASTER_BOARD.md`
- `docs/TRUTH_LAYER.md`
- `docs/GATEKEEPER_SUMMARY.md`
- `docs/WAVE_CHANGELOG.md`
- `docs/SPRINT_PLAN.md`
- `9-INFRASTRUCTURE/um_live_status.json`

---

## 2) Create the upload

1. Go to `https://zenodo.org/record/19584531`
2. Click **New version**
3. Upload the intended full-repository snapshot and the 22-paper collection in
   `7-OUTREACH/A Z PsiCat Literature/Whitepapers/`, including its index, coverage map,
   coverage register, and template. The papers currently record author
   self-check complete and independent internal editorial review pending;
   none is externally peer-reviewed.

Do not use the command below until all intended release changes are committed:
`git archive HEAD` excludes uncommitted and untracked files, including the
whitepaper collection. Build the archive from the exact release commit and
verify that its contents match the metadata before upload.

```bash
git archive --format=zip HEAD -o unitary-manifold-current.zip
```

---

## 3) Metadata files to keep synchronized

- `.zenodo.json`
- `6-MONOGRAPH/zenodo/.zenodo.json`
- `CITATION.cff`
- `9-INFRASTRUCTURE/schema.jsonld`

Do not publish if these disagree on version/status framing.

---

## 4) Metadata and evidence checks

- The Zenodo record, `CITATION.cff`, and JSON-LD contain different kinds of
  license metadata. Resolve the intended license for the deposited artifact
  against `LICENSE` and `12-AZ-IP/README.md` before publishing; do not infer a
  single blanket license from one file.
- Confirm the version-specific DOI and publication date from the draft or
  published Zenodo record. The concept DOI alone does not establish that a new
  version has been deposited.
- Check that the archive actually contains the files described in metadata.

---

## 5) Required epistemic language

- Distinguish restricted derivations, numerical or symbolic checks, tests, and
  empirical confirmation; do not describe them as interchangeable evidence.
- State the open action-to-evolution and relaxation-law obligations explicitly.
- Treat repository test receipts as their recorded scopes, not a whole-repo
  clearance; distinguish historical receipts from fresh runs.
- Preserve the preregistered LiteBIRD primary prediction and rejection rule:
  the branches are \(\beta\approx0.331^\circ\) and \(\beta\approx0.273^\circ\);
  at \(\geq3\sigma\), a result outside \([0.22^\circ,0.38^\circ]\) or inside
  \([0.29^\circ,0.31^\circ]\) falsifies the braided-winding mechanism. The
  secondary radion route is a derivation-path conflict, not an exception or
  amendment to the primary rule.
- Describe LiteBIRD as a future falsification test, not as confirmation.
- Avoid closure, score, or proof-count language that exceeds the cited evidence.

## 6) Publish

1. Save draft
2. Final metadata check
3. Publish

Publishing requires an actual Zenodo draft and final review of its rendered
metadata and attached files. Local metadata edits do not update a public
record.

Zenodo’s concept DOI remains `10.5281/zenodo.19584531`; version DOI updates automatically.

---

## Useful links

- Record: `https://zenodo.org/record/19584531`
- Upload: `https://zenodo.org/uploads/new`
- GitHub integration: `https://zenodo.org/account/settings/github/`
