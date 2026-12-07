# CI Path-Scoping Policy — Deterministic Skip for Non-Functional Changes

**Status: policy document, binding for any workflow that implements this
pattern. Implemented so far in: `mutation-hard-gate.yml`.**

## The problem this solves

This repository's hard requirement is **0 test failures, always** — and
several of its CI gates (most notably `mutation-hard-gate.yml`'s
`mutation-gate` job) are intentionally expensive: mutation testing against
`src/core/inflation.py` routinely takes 1–2.5 hours per run. That cost is
correct and necessary when a change could actually affect tested
physics/code behavior. It is **wasted process** when a pull request only
touches documentation, production-office artifacts (the embargoed `AOS/`
folder), or other files that cannot possibly change what the mutation
gate is checking.

The user's framing for this policy: *"work that does not require
mutation and long testing should skip it. This should be deterministic...
Work that does affect the monorepo or carry higher weight or risk should
always be fully tested, appropriately... do not waste process when it is
legitimately unnecessary, ensure with document and clear our self imposed
bottlenecks appropriately."*

## The rule

A gate that implements this policy:

1. **Always triggers and always reports a status**, on every pull
   request, exactly as before. It is never removed from the workflow's
   `on:` triggers and never uses `paths-ignore` at the workflow level —
   doing so would make the check simply not report at all for
   path-filtered PRs, which can silently block merges if the check is
   configured as required in branch protection. That failure mode is
   worse than the problem being solved, so it is explicitly avoided.
2. **Computes the PR's actual changed-file list** via
   `git diff --name-only <base-sha> <head-sha>`, using the real
   `github.event.pull_request.base.sha` / `.head.sha` — not branch names,
   not PR titles, not folder conventions guessed from context.
3. **Skips only the expensive step(s)**, not the whole job, when *every*
   changed file matches an explicitly-listed safe pattern. For
   `mutation-hard-gate.yml` today, that safe set is:
   - `AOS/**` — the embargoed documentary-production folder; confirmed
     non-functional, does not import into or affect any Python module.
   - `COMPACTIFICATION/monorepo_map.json` — a generated inventory file,
     deterministically produced by `COMPACTIFICATION/build_maps.py`, never
     hand-edited, and already covered by its own `test_maps.py` check.
   - Any `*.md` file, anywhere in the repository.
4. **Fails safe.** If the PR context is missing (e.g. a manual
   `workflow_dispatch` run), if the diff can't be computed, or if even one
   changed file falls outside the safe set, the full gate runs exactly as
   it did before this policy existed. The default is always "run the
   expensive check" — skipping requires every single changed file to
   positively match a safe pattern, not merely the absence of a risky
   one.
5. **Says so out loud in its own logs.** The skipped run still prints
   why it skipped, so nothing about this is silent or hidden — consistent
   with this project's broader "do not confabulate, do not hide" standard.

## Why `AOS/**` specifically is safe to include

`AOS/` contains no Python source, no test files, and is not imported by
anything under `src/`, `tests/`, or any other executable path in this
repository — it is pure documentation and production-office material for
a separate documentary-production effort (see `AOS/README.md`). Changes
inside it are categorically incapable of affecting
`src/core/inflation.py` or the tests `mutation-hard-gate.yml` runs against
it. This was true before this policy existed; this policy only makes CI
behave as if that fact is already known, instead of re-discovering it via
a 1–2.5 hour mutation run every time.

## What this policy does NOT do

- It does not skip `tests/`, `recycling/`, or `5-GOVERNANCE/Unitary
  Pentad/` test suites — those remain fully run on every PR regardless of
  path, per `STATUS.md` and this repository's standing 0-failures
  requirement.
- It does not skip fast, correctness-focused gates (link-checking, map
  freshness, honesty/staleness gates) — those are cheap enough that
  skipping them would save negligible time while adding risk, so they are
  intentionally left out of scope for this policy.
- It is not yet applied to every long-running CI job in this repository
  (for example, `ci.yml`'s "Frozen full-core collection" step, which
  regularly runs ~25–30 minutes). Extending this same pattern to other
  gates is a reasonable, documented future candidate — but each gate
  needs its own safe-path analysis before this pattern is copied onto it,
  rather than being applied uniformly on the assumption that all gates
  share the same risk profile.

## Adding a new safe path to an existing scoped gate

1. Confirm the path is categorically incapable of affecting the code that
   gate tests (no imports, no shared fixtures, no generated-artifact
   dependency in the other direction).
2. Add it to that gate's `case` pattern list in its "Determine whether
   this change can affect ..." step, with an inline comment explaining
   why it is safe.
3. Update this document's safe-set list for that gate.
4. Do not widen the pattern to something broad like `*` or a whole
   top-level folder that *does* contain executable code "just to save
   time" — the entire value of this policy depends on the safe set
   staying genuinely, verifiably safe.

---
AxiomZero Technologies & Consulting, SPC — UBI 606 239 876 — cpo@axiomzerospc.org
