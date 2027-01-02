# AxiomZero Hugging Face integrations

`hf-spaces/` contains repository-owned source for Hugging Face applications,
shared runtime code and data components. It is not an account-wide inventory
and does not prove that a Space is deployed, running, or owned by a particular
Hugging Face account.

## Repository connection

The PsiCat Navigator and AxiomZero Portal read the repository's public GitHub
commit API, then fetch `9-INFRASTRUCTURE/um_live_status.json` and
`12-AZ-IP/IP_REGISTRY.json` at that same immutable commit. Their status and
portfolio views link to that revision and report unavailable data instead of
substituting a stale success-shaped snapshot. Registry entries are a repository
inventory, not a list of live Hugging Face deployments.
The shared response contract is `axiomzero.repository-source/v1`.

This is a read-only data link. It does not grant write access, make the chat
model a repository-grounded agent, prove Base44 parity, or certify the
scientific claims summarized by a status artifact. The chat explicitly says it
does not receive the status panel or repository documents as prompt context.
Scientific standing remains in the monorepo's truth layer, fallibility record
and claim board.

## Source and deployment boundaries

- Gradio app directories containing `app.py` are candidates for the
  `.github/workflows/deploy-hf-spaces.yml` upload. The workflow's authenticated
  Hugging Face identity determines the destination owner.
- `az-portal/` is a static-site source directory and is not uploaded by that
  workflow, which currently selects directories containing `app.py`.
- A successful local build or repository status fetch is not evidence that a
  Hugging Face deployment succeeded. Check each Space and its commit
  independently before describing it as live.
- Base44 keeps its own backend and implementation. It may evolve separately;
  shared contracts and source revisions provide traceable comparison, not
  runtime identity.

## Design system

- Deep charcoal (#0B0F13), amber (#FF9F00), teal (#4DD0E1)
- JetBrains Mono headings, Inter body
- Hard-angled containers and glass panels

## Runtime

Gradio applications use Hugging Face Inference API only where configured.
Model availability, credentials, quotas and provider behavior are runtime
conditions, not guaranteed capabilities. The repository-source reader uses
Python's standard library and public, read-only GitHub endpoints.

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*

*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
