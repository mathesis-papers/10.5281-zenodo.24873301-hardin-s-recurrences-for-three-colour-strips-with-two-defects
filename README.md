# Hardin's recurrences for three-colour strips with two defects

**Authors:** Haobo Ma, Wenlin Zhang

We prove R. H. Hardin's empirical recurrence in OEIS A229691, revision 2, name and first formula, 27 September 2013, for every height n ≥ 8 in the five-column strip with exactly two monochromatic horizontal or antidiagonal bonds. The recurrence fails at height seven, gives Mathar's generating function, and has minimal eventual order six over the rationals. The same boundary transfer proves the neighbouring recurrences at widths three, four, six and seven, and a path count corrects the sequence index for the two-column strip.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24873302](https://doi.org/10.5281/zenodo.24873302)
- Concept DOI: [https://doi.org/10.5281/zenodo.24873301](https://doi.org/10.5281/zenodo.24873301)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin229691](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin229691?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin's recurrences for three-colour strips with two defects. Mathesis, version 2. https://doi.org/10.5281/zenodo.24873302

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229691Strip.lean#L108) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229691Strip.lean#L108) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229691Strip.lean#L108) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229691Strip.lean#L108) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229691Strip.lean#L108) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
