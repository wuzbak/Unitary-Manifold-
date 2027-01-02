# Ecosystem Integration Work Ledger

**Purpose:** preserve the decisions, evidence, CI state, and follow-up work for the
monorepo/Base44/Hugging Face integration and the promotion to `main`. Entries are
dated, point-in-time receipts. Append later outcomes; do not rewrite an earlier
test result or treat a pending check as a pass.

**Authority boundary:** the monorepo is the canonical source for this work.
Base44 and Hugging Face are linked product surfaces that may use different
backends and diverge in implementation. Repository snapshots, agent agreement,
and successful tests do not prove a live deployment, external ownership, or
scientific claim.

## Checkpoint — 2027-01-02T00:50:38Z

### Promotion receipt

- Pull request: [#1401](https://github.com/wuzbak/Unitary-Manifold-/pull/1401),
  `integration/annual-report-main-promotion` → `main`.
- Observed base: `5405d61652a67ce2dad258716aa41055dbb02fdc`.
- Observed head: `a0d598a7bf44ce6b181d6388fac00ac50ff3eb02`.
- PR was open and mergeable, but `mergeStateStatus` was `UNSTABLE`; no merge was
  performed. At this snapshot, checks were 104 successful, 7 in progress,
  6 queued, 6 skipped, and 0 failed. This is not a final CI receipt. The ledger
  is being added after this snapshot, so the resulting commit will create a new
  head and require fresh checks before landing.
- The repository rules endpoint for `main` returned no rules; legacy branch
  protection could not be inspected with this session's permissions. Confirm
  effective required checks before merge; do not bypass them.

### Work and decisions recorded

- Promoted the integrated monorepo work in a 192-file change set, including
  [Book 60](../7-OUTREACH/A%20Z%20PsiCat%20Literature/Books/book-60-the-year-we-kept-the-light-on.md),
  the repository-side Hugging Face portal, research-audit provenance, canonical
  ledger corrections, and generated divergence inventory. Book 60 contains
  thirteen chapters and is explicitly an editorial work written by GitHub
  Copilot in PsiCat's voice, not a live PsiCat runtime output.
- Kept Base44/Hugging Face parity claims bounded. The earlier inspection in
  this workstream did not verify a live Base44 deployment or Hugging Face Space
  ownership/deployment; do not infer either from repository mirrors. The portal
  reads an immutable repository snapshot and must report unavailable data rather
  than imply a live deployment.
- Corrected the Windows PC Suite workflow to disable llama.cpp's independent
  prebuilt-UI download. The subsequent Windows run completed CMake and installer
  packaging, then exposed a PowerShell 5.1 ZIP extraction overload mismatch.
  Commit `a0d598a` replaces `Expand-Archive` with the two-argument
  .NET Framework `ZipFile.ExtractToDirectory` API, checks the archive exists,
  and refuses a pre-existing extraction destination. The Windows smoke is being
  rerun on that head.
- Earlier corrective commits include `c827af5` (canonical status/changelog
  ledger), `5a4ebf4` (historical-source audit provenance), `271e732` (test-only
  Git-signing isolation), `b75b3dc` (disable upstream prebuilt UI assets), and
  `2868a5f` (refresh generated divergence inventory and changelog version
  parsing).

### Validation receipts

- At parent head `2868a5f`, the documented combined scope
  `python -m pytest tests/ recycling/ "5-GOVERNANCE/Unitary Pentad/" -q`
  completed with **65,992 passed, 72 skipped, 66 deselected, 0 failed** and
  135 warnings in 13m41s. This is that combined scope only, not a whole-repository
  clearance.
- On the Windows extractor change at `a0d598a`, `npm test` in
  `12-AZ-IP/45-axiomzero-pc-suite/` completed with **310 passed, 5 skipped,
  0 failed** (315 total). The focused Node bootstrap file also passed all
  4 tests.
- `python3 TOOLS/checks/codeql_slices.py check` reported **4,467/4,467 tracked
  files assigned**, with 0 policy exclusions and 0 files in no slice. The
  CodeQL check later reported success after its matrix jobs ran.
- Earlier focused receipts on the promotion branch include 11 audit-provenance
  tests, 667 AZ ML program tests plus 42 passing subtests, 31 canonical-ledger
  and divergence tests, 6 map tests, 5 workflow-contract tests, and a 2,279-file
  internal Markdown-link audit with all links resolved.
- The local dependency restore used the existing lockfile and did not change
  manifests. `npm ci --ignore-scripts` reported 10 dependency audit findings
  (7 moderate, 2 high, 1 critical); these were not triaged in this integration
  task and remain a separate follow-up.

### Open follow-ups

1. Let all checks on the ledger-inclusive PR head finish. Resolve every failure;
   skipped checks are not passes. Recheck the head SHA and `main` SHA before
   merging.
2. Merge only after the effective required checks and repository merge policy
   are confirmed. Then verify PR #1401 is merged and record its merge commit SHA
   in a new dated entry.
3. When authorized live access is available, separately verify the Base44
   webspace and Wuzbak/AxiomZero Hugging Face Spaces: capture source revision,
   deployment/build receipt, backend boundary, and observed capability. Do not
   claim parity or ownership without those records.
4. Triage the 10 package audit findings in a separate dependency review; do not
   run broad automatic upgrades as part of this promotion.
5. Keep scientific scope separate from product integration. The current
   `STATUS.md`, [`TIER_1_FORMAL.md`](../proof/TIER_1_FORMAL.md), and
   [`foundation reassessment`](../docs/TRUTH_LAYER.md#foundation-reassessment)
   retain open foundation obligations. This PR and its software checks do not
   certify framework-level physical closure or external empirical confirmation.

## Checkpoint — post-merge verification, 2027-01-02T01:42:52Z

- PR #1401 was merged by `wuzbak` at `2027-01-02T00:54:43Z`. Its head was
  `a0d598a7bf44ce6b181d6388fac00ac50ff3eb02`; merge commit
  `df6ea3b52e57b5939d3d209570fd4ce111989be4` is the current `main` tip.
- The original PR's checks currently show 118 successful, 7 skipped, 1 in
  progress, and 0 failed. The remaining check is `mutation-gate`; CodeQL,
  full-core checkpoint execution, and the Windows package/smoke check are
  successful. The mutation result is still pending and must not be reported as
  passed.
- The first ledger commit, `5f8757e17271a2135e557b132d766ee214950395`, was
  pushed after PR #1401 merged. The `main` contents endpoint returned 404 for
  this file, confirming that this commit is not part of that merge. A clean
  branch, `integration/ecosystem-integration-ledger`, now starts at merge
  commit `df6ea3b` and differs from `main` only by this ledger; it is the
  follow-up needed to preserve the record on `main`.

### Open follow-ups

1. Confirm the remaining `mutation-gate` for PR #1401 concludes; if it fails,
   assess the reported mutation before treating the merged source as clear.
2. Run checks on the ledger-only follow-up PR. Merge it only after the effective
   required checks and repository merge policy are confirmed; skipped checks
   are not passes. Recheck the follow-up head SHA and current `main` SHA before
   landing.

## Checkpoint — CI follow-up, 2027-01-02T01:56:09Z

### Findings and actions

- The initial PR #1402 checks exposed that adding this tracked ledger also
  changed Git-index-derived inventories. Ubuntu and macOS platform smoke plus
  compactified preflight reported `Stale maps: monorepo_map.json`; the fast
  batch had one divergence-ledger inventory mismatch (`tracked_files`).
- Regenerated `COMPACTIFICATION/monorepo_map.json` and
  `9-INFRASTRUCTURE/divergence_ledger.json` from the current Git index.
- The initial `ledger-gate` rejected PR #1402's description because it omitted
  the required honesty-gate fields. The description was amended to state the
  score delta, open problems, verifiability limits, and residual unknowns.
- PR #1401's previously pending `mutation-gate` subsequently passed in workflow
  run `53223218063`, job `164818611778` (1h23m41s). This supersedes the pending
  status in the earlier checkpoint; that earlier point-in-time receipt remains
  unchanged.

### Validation receipts

- `python -m pytest tests/test_divergence_ledger.py COMPACTIFICATION/test_maps.py -q`
  — **8 passed**.
- `python COMPACTIFICATION/build_maps.py --check` — passed.
- `python 9-INFRASTRUCTURE/generate_divergence_ledger.py --check` — passed.
- `python TOOLS/audit/check_internal_links.py` — passed; 2,280 Markdown files
  checked and all internal file links resolved.
- `git diff --check` — passed.
- The new generated inventory changes and PR-description correction have not yet
  completed hosted CI on an updated PR head.

### Remaining work

1. Commit and push the refreshed inventories and this checkpoint to PR #1402;
   then wait for its latest-head checks and address any independent failures.
2. Confirm the effective merge policy and current `main`/PR head immediately
   before landing; merge only after all required checks succeed.
3. The 10 npm audit findings (7 moderate, 2 high, 1 critical) and live
   Base44/Hugging Face parity remain separate, unresolved follow-ups. No
   dependency manifests or external deployments were changed here.

## Continuation protocol

For each subsequent session, append a timestamped checkpoint with the PR head
and base SHAs, exact test commands and actual outcomes, CI states including
skips/deselections, decisions made, and unresolved items. Record merge SHAs for
the work being integrated and verify the resulting `main` state. The PR and
commit containing this ledger are themselves the receipt for the ledger's
revision; avoid a recursive update solely to record that final ledger merge.
Preserve earlier receipts as history rather than replacing them.

## Checkpoint — merged ledger PR and Pages follow-up, 2027-01-02T03:56:26Z

### Merge and mainline verification

- PR #1402 merged at `3255ee7f5e81879491902fbe3f54ecb2094a4e22`, with PR head
  `76c167cba9d548e5cf35298ad6e92fd2baa0ad16`; `main` points to the merge commit.
- On that `main` SHA, CI, Tests, CodeQL Language Matrix, Status Drift Gate,
  UM-SOS Registry Integrity, Lean 4 Formal Proofs, UM-ARTS Full Core Evidence,
  and HF Spaces Canary completed successfully (latest relevant run IDs include
  `53237914496`, `53237914389`, `53237914467`, `53237914444`,
  `53237914384`, `53237914507`, `53237914378`, and `53241418151`).
- GitHub Pages failed in run `53237914361` with
  `Invalid Date: '"YYYY-MM-DD"' is not a valid datetime.` The same failure is
  present on earlier `main` commits `df6ea3b` (run `53225917052`) and `a277033`
  (run `53234182081`), so it predates PR #1402. At this checkpoint, the
  merged PR's `mutation-gate` is still in progress; overall workflows are not
  all green.

### Pages diagnosis and scoped change

- `7-OUTREACH/A Z PsiCat Literature/Whitepapers/WHITEPAPER_TEMPLATE.md:6`
  contains the intentional front-matter placeholder `date: YYYY-MM-DD`. A
  repository search found this as the only Markdown front-matter date matching
  that placeholder.
- The template was introduced in PR #1389. It is not a publishable page, so
  `_config.yml` now excludes only this template; the template source remains
  unchanged.
- `ruby -e 'require "yaml"; c=YAML.load_file("_config.yml"); abort "template not excluded" unless c.fetch("exclude").include?("7-OUTREACH/A Z PsiCat Literature/Whitepapers/WHITEPAPER_TEMPLATE.md"); puts "Jekyll YAML parses and excludes the template"'`
  — passed. `git diff --check` — passed.
- `python COMPACTIFICATION/build_maps.py --check` and
  `python 9-INFRASTRUCTURE/generate_divergence_ledger.py --check` — passed.
- `python -m pytest tests/test_divergence_ledger.py COMPACTIFICATION/test_maps.py -q`
  — **8 passed**. `python TOOLS/audit/check_internal_links.py` — **2,280
  Markdown files checked; all internal file links resolved**.
- A local diff scan for common credential patterns found no matches; no
  dedicated path-based secret-scanning tool was available.
- The official `ghcr.io/actions/jekyll-build-pages:v1.0.13` image's
  `Jekyll::EntryFilter` confirmed the exact template path is excluded:

  ```sh
  docker run --rm -v '/workspaces/Unitary-Manifold-/wuzbak/pages-jekyll-fix:/github/workspace:ro' -w /github/workspace --entrypoint ruby ghcr.io/actions/jekyll-build-pages:v1.0.13 -rjekyll -e 'site = Jekyll::Site.new(Jekyll.configuration("source" => "/github/workspace")); filter = Jekyll::EntryFilter.new(site, site.source); path = "7-OUTREACH/A Z PsiCat Literature/Whitepapers/WHITEPAPER_TEMPLATE.md"; abort "not excluded" unless filter.excluded?(path); puts "Jekyll EntryFilter excludes the exact template path"'
  ```

  — passed. The full local build uses the same image and this command:

  ```sh
  docker run --rm -v '/workspaces/Unitary-Manifold-/wuzbak/pages-jekyll-fix:/github/workspace' -w /github/workspace -e GITHUB_PAGES=true -e GITHUB_WORKSPACE=/github/workspace -e GITHUB_REPOSITORY=wuzbak/Unitary-Manifold- -e GITHUB_REF=refs/heads/integration/pages-jekyll-template-fix -e GITHUB_SHA=3255ee7f5e81879491902fbe3f54ecb2094a4e22 -e INPUT_SOURCE=./ -e INPUT_DESTINATION=./_site -e INPUT_FUTURE=false -e INPUT_BUILD_REVISION=3255ee7f5e81879491902fbe3f54ecb2094a4e22 -e INPUT_VERBOSE=false ghcr.io/actions/jekyll-build-pages:v1.0.13
  ```

  It is still running at this checkpoint; this is not yet a successful
  full-build receipt. No Pages deployment was triggered.

### Remaining work

1. Finish the full Pages build, record its result, and validate the PR before
   merging the Jekyll exclusion.
2. Wait for the merged ledger PR's `mutation-gate` to conclude and record its
   terminal result; do not treat the in-progress check as a pass.
3. Live Base44 and Hugging Face deployment/source parity remains unverified;
   the HF Spaces Canary pass does not establish live-space parity. The 10 npm
   audit findings (7 moderate, 2 high, 1 critical) remain untriaged.

## Checkpoint — PR #1404 honesty-gate correction, 2027-01-02T04:02:21Z

- PR #1404 is open from `integration/pages-jekyll-template-fix` at
  `4bb8493b3a88f62de060d13028e54077fb80a320`, based on main
  `3255ee7f5e81879491902fbe3f54ecb2094a4e22`.
- Its first `ledger-gate` run (`53245125082`) failed because the PR body did
  not contain the exact required phrases `No score inflation`, `No hidden open
  problems`, `No unverifiable claims`, and `TOE score delta`. The PR description
  was corrected to include those phrases; a new `ledger-gate` run was in
  progress at this checkpoint. Do not treat the first failed run as a pass.
- The full local Pages build using the official Jekyll builder remains in
  progress. The focused `Jekyll::EntryFilter` check passed, but there is still
  no full-build or post-merge deployment receipt.

## Checkpoint — merge and local Pages build status, 2027-01-02T04:57:12Z

- PR #1402's terminal check rollup is **100 successful, 3 skipped, 0 failed**.
  Its `mutation-gate` passed in run `53236740302` (1h27m55s), and frozen
  full-core collection/checkpoint execution passed in 47m1s. The main push at
  `3255ee7` has successful CI, Tests, CodeQL, drift, registry, Lean, UM-ARTS,
  and HF Spaces Canary runs; its GitHub Pages build remains the known failure
  recorded above.
- The full local Pages action was stopped after about 90 minutes at sustained
  CPU use, before `_site` was produced. The command exited 137 because the
  container was explicitly stopped; this is **unavailable**, not a build pass
  or an observed Jekyll failure. The focused `Jekyll::EntryFilter` check did
  pass. The post-merge GitHub Pages workflow is the authoritative full-build
  validation and still needs to run.
- PR #1404 merged at `2027-01-02T04:45:50Z` as
  `7fe499bc386f49384207c9db60fc9ea9d635cc92`, from head
  `c5aa98d0be1d8008c232f5d2ceff97685a937e76` and base
  `3255ee7f5e81879491902fbe3f54ecb2094a4e22`. At this checkpoint it had 99
  successful, 3 skipped, 0 failed checks; `mutation-gate`, frozen full-core,
  and the ledger-gate rerun after the body edit were in progress. A later
  check snapshot showed the ledger gate passing, with the two long-running
  checks still pending. Its body was aligned to the repository template and
  the exact honesty-gate phrases. The initial gate failure and correction are
  recorded in the preceding checkpoint.
- The post-merge Pages run `53249990222` was in progress; main `Tests` run
  `53249990261` was in progress and UM-ARTS run `53249990208` was queued at
  the contemporaneous snapshot. These workflows require terminal receipts.

## Checkpoint — main test workflows complete, Pages pending, 2027-01-02T05:18:00Z

- Post-merge `Tests` run `53249990261` and UM-ARTS run `53249990208` completed
  successfully. The Tests run included the coverage gate and frozen full-core
  collection/checkpoint execution; UM-ARTS completed its isolated product
  suites and frozen full-core job.
- GitHub Pages run `53249990222` remains in progress in `Build with Jekyll`;
  the artifact upload has not started. The workflow has not yet supplied a
  terminal build or deployment receipt.
- Live Base44/Hugging Face deployment parity remains unverified. The
  repository source contract does not establish runtime health or parity; npm
  audit findings remain separately untriaged.

## Checkpoint — PR checks terminal, Pages still building, 2027-01-02T05:30:00Z

- PR #1404 now has 100 successful checks, 3 skipped, and 0 failed. Its
  `mutation-gate` is terminal; the full check rollup no longer has pending
  checks.
- Post-merge `Tests` and UM-ARTS remain successful. GitHub Pages run
  `53249990222` is still in progress in the Jekyll build step, which started
  at `2027-01-02T04:46:26Z`; upload and deployment have not started.

## Checkpoint — Pages build still active after 89 minutes, 2027-01-02T06:15:30Z

- The merge-triggered Pages run `53249990222` remains in progress in its
  Jekyll build step, approximately 89 minutes after the step began. The GitHub
  Actions CLI reports logs are unavailable until the run completes; no
  terminal build, artifact upload, or deployment result is available yet.
- Do not infer success or failure from duration alone. The local build had
  separately been stopped after about 90 minutes without producing `_site`;
  that local interruption is not evidence about the still-running GitHub job.

## Checkpoint — Pages build bottlenecks reproduced, 2027-01-02

- Pages run `53249990222` was cancelled at the six-hour job limit; run
  `53262362660` subsequently started and remained in its Jekyll step at the
  time of this investigation. Neither run supplied a deployment receipt.
- The official builder buffers its output until Jekyll exits. An unbuffered
  reproduction and Ruby backtrace identified Minima's default header repeatedly
  scanning the entire page collection while rendering each page. Explicit
  header entries bound the navigation work.
- The generated OX context pack also contained 1,546 names in one 64 KB
  paragraph. Rendering that paragraph alone timed out after 20 seconds; the
  same names in groups of 20 rendered in 0.42 seconds. The generator and
  checked-in snapshot now use bounded paragraphs without changing the names
  or their order.
- A complete build with `ghcr.io/actions/jekyll-build-pages:v1.0.13` finished
  locally in 194.559 seconds and produced 4,449 files. This is build evidence,
  not a hosted deployment receipt. The Pages workflow now builds on pull
  requests without deploying, limits build jobs to 30 minutes, and verifies
  the published commit marker and representative pages after deployment.
- PR Pages run `53325042956` built Jekyll successfully but failed to write the
  revision marker into the root-owned output directory. The marker is now
  created in the source before the container build so Jekyll copies it into
  the artifact; this correction still requires a successful new CI run and
  post-merge deployment.

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*

*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
