# A negative answer to Gilman's question on arborescence ratios

**Authors:** Haobo Ma, Wenlin Zhang

A ring of triangles, with one edge subdivided at odd orders, answers Pico Gilman’s Question 4.5 (Ratios of Bounds on Arborescences, arXiv:2612.00800v1, §4, p. 17) in the negative for every order N ≥ 7. Its ratio of maximum to minimum arborescence counts over Eulerian orientations has exponential base √2. For the six-neighbour circulant, a bound on random directed cycles and a determinant estimate give a strictly smaller ratio and an upper exponential rate of 33/25.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25558874](https://doi.org/10.5281/zenodo.25558874)
- Concept DOI: [https://doi.org/10.5281/zenodo.25558873](https://doi.org/10.5281/zenodo.25558873)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [gilman-circulant-arborescence-ratio](https://mathesis-omega-research.apps.chrono-ai.fun/papers/gilman-circulant-arborescence-ratio?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A negative answer to Gilman's question on arborescence ratios. Mathesis, version 1. https://doi.org/10.5281/zenodo.25558874

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Eulerian/CirculantArborescenceRatioRefutation.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Eulerian/CirculantArborescenceRatioRefutation.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Eulerian/CirculantArborescenceRatioRefutation.lean) | No public receipt |
| Lemma (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Eulerian/CirculantArborescenceRatioRefutation.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Eulerian/CirculantArborescenceRatioRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
