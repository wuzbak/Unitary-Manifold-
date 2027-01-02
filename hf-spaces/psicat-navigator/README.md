# PsiCat Navigator — HuggingFace Space

**AxiomZero Technologies & Consulting, SPC**

An AI navigator for AxiomZero Technologies & Consulting, SPC. This Space
provides:

- **Chat** — Talk to PsiCat (powered by Llama-3.1-8B-Instruct via HF Inference API)
- **Repo Status** — Commit-pinned status and product registry from the
  repository (wuzbak/Unitary-Manifold-)
- **About** — Framework overview, three layers, products
- **Products** — Portal linking to all AxiomZero product Spaces

The repository views read the GitHub branch revision once and fetch both JSON
artifacts at that immutable commit. They identify repository records, not
Hugging Face deployment health. The chat has no automatic repository retrieval;
it discloses that boundary and directs users to the canonical truth layer and
claim board. Base44's backend and this Space remain distinct implementations.

## Configuration

Set the following secret in the Space settings:
- `HUGGINGFACE_API_KEY` — Your HuggingFace API token

## Design

AxiomZero Design System:
- Deep charcoal base (#0B0F13)
- Amber (#FF9F00) for telemetry
- Ice Blue/Teal (#4DD0E1) for framework
- JetBrains Mono for headings, Inter for body
- Hard-angled containers, no rounded corners

## Deployment

1. Create a new Space on HuggingFace: https://huggingface.co/new-space
2. Name: `psicat-navigator`
3. SDK: Gradio
4. Set secret: `HUGGINGFACE_API_KEY`
5. Upload files from this folder together with `hf-spaces/space_core/`.

The repository deployment workflow also uploads `space_core/` to each Gradio
Space. Its authenticated account controls the deployment destination; local
source and README links do not establish which account currently hosts a
Space.

---

*Theory: ThomasCory Walker-Pearson*  
*Code: PsiCat Navigator (AI)*