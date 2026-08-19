# Reproducibility audit

Audit date: 2026-07-21.

This audit covers the supplied `code.zip`, the Phase-1 `paper_data_package.zip`, the separately supplied Phase-2 JSONL files, the archived preregistrations, and the revised analysis code in this bundle. It distinguishes results reproduced from saved records from experiments that require a new model run.

## Results reproduced from the archives

| Check | Archived result | Independent recomputation | Status |
|---|---:|---:|---|
| Phase-1 probe rows | 5,400 | 5,400 | exact |
| Phase-1 architecture medians | 270 | 270 | exact |
| Phase-1 registered Spearman correlation | -0.170141 | -0.170141 | exact |
| Phase-1 registered asymptotic p-value | 0.005060 | 0.005060 | exact |
| Phase-1 architecture hit rate | 69/90 | 69/90 | exact, but invalidated by ties |
| Phase-1 cells with one distinct reliability value | not separately tabulated | 90/90 | structural failure confirmed |
| Phase-1 records at exactly `R=1` | 48.9% | 48.9% | exact |
| Phase-2 probe rows | 3,360 | 3,360 | exact |
| Phase-2 surviving outer cells | 56 | 56 | exact |
| Phase-2 architecture medians | 168 | 168 | exact |
| Phase-2 registered Spearman correlation | -0.041800 | -0.041800 | exact |
| Phase-2 architecture hit rate | 21/56 | 21/56 | exact |
| Synthetic linear Kendall tau, archived `R_cand` (`D_cand` in paper) vs. recovery | 0.798589 | 0.798589 | exact |
| Synthetic nonlinear Kendall tau, archived `R_cand` (`D_cand` in paper) vs. recovery | 0.749808 | 0.749808 | exact |
| Synthetic SP1 permutation p-value | omitted by driver | 0.0001 / 0.0001 | post-hoc reconstruction, 10,000 shuffles |
| Conditioned linear/nonlinear `D_cand` tau | not archived | 0.719988 / 0.710254 | post-hoc within replicate and shortcut strength |
| Held-out nonlinear saturation fraction | 0.9333 | 0.9333 | exact; registered limit was 0.20 |
| AlterRep matched/split completeness | 0.982906 / 0.639718 | 0.982906 / 0.639718 | exact |
| AlterRep cell-mean gap and 95% CI | not archived | 0.343188, [0.163846, 0.527485] | post-hoc cell bootstrap |

Phase 1 contains one target value for all 60 candidate probes in every model-layer-task cell. The apparent 69/90 architecture hit rate therefore comes from list-order tie breaking, not successful ranking. The full Phase-1 score lies in `[0.8800, 1.0000]`, with median `0.9999`.

After removing the known broken gender task, all Gemma records, and the duplicate MKA architecture, 2,000 Phase-1 records remain. The maximum-over-method score is still saturated: 26% of 100 architecture cells equal 1.0. Replacing the maximum by a mean widens usable variation and changes the descriptive correlation from `rho=-0.247` to `rho=+0.082`; neither analysis repairs candidate independence.

The synthetic effect-size thresholds pass, but the registered driver never executed SP1's required permutation test. A post-hoc reconstruction gives a plus-one-corrected two-sided `p=0.0001` for both families under 10,000 shuffles. The result documents the omitted test; it does not retroactively change the preregistration record. The registered validity battery still fails because the held-out nonlinear family puts 93.3% of top-recovery cases within 0.02 of the ceiling, above the 20% limit. The locked rubric withholds validation of `D_cand` and the associated real-data claim.

The pooled synthetic association is not solely a shortcut-strength artifact. Restricting pair comparisons to the same replicate and `alpha_train` gives `tau_b=0.719988` for the linear family (95% replicate-bootstrap interval `[0.700906, 0.736957]`) and `0.710254` for the nonlinear family (`[0.676397, 0.746867]`). Candidate accuracy gives `-0.172910` and `0.314528`; the Phase-1 target is constant inside every stratum. Adding architecture to the strata reduces `D_cand` to `0.521032/0.239526`, versus `0.113228/0.010667` for accuracy. This sensitivity shows that architecture explains part of the nonlinear pooled result.

For the 12 matched-versus-split cells, AlterRep's mean gap is `0.343188`. A cell bootstrap gives `[0.163846, 0.527485]`; resampling cells and the five within-cell pairs gives `[0.163948, 0.529175]`. All seven nonzero cell gaps are positive, and an exact two-sided cell sign-flip test gives `p=0.015625`. FGSM and PGD have a gap of zero in every cell.

## Phase-2 integrity and dependence

The delivered Phase-2 records have schema version 2, no duplicate candidate keys, no null architecture medians, and no degenerate candidate-score cells. Their manifests identify three generating commits rather than one immutable run snapshot:

- `0000000000000000000000000000000000000001`: 2,820 rows
- `0000000000000000000000000000000000000002`: 300 rows
- `0000000000000000000000000000000000000003`: 240 rows

The archived registered permutation and cell-bootstrap results are `p=0.591641` and 95% CI `[-0.228101, 0.153013]`. The supplied current evaluator reproduces the point estimate but yields `p=0.596540` and CI `[-0.230375, 0.143420]` from the same records. This is a small Monte Carlo/version mismatch, not an exact reproduction of the archived random draws. Both results support the same conclusion.

The revised analysis adds coarser, dependency-aware uncertainty without replacing the registered analysis:

- model-task block bootstrap: `[-0.296, 0.268]` across 14 observed blocks;
- model block bootstrap: `[-0.245, 0.109]` across six models;
- hierarchical model-task-layer bootstrap: `[-0.346, 0.278]`;
- within-cell rank association: `rho=-0.143`, model-task interval `[-0.320, 0.041]`;
- architecture hit rate: 0.375, model-task interval `[0.241, 0.509]`.

These intervals use 10,000 fixed-seed bootstrap draws in `scripts/analyze_archives.py`. They are sensitivity analyses, not substitutes for the preregistered test.

Saved-field baselines are also reproducible: candidate accuracy versus archived `R_cand` is `rho=-0.190`, `lambda_max` versus `R_cand` is `rho=-0.146`, and dimension-null-normalized `A` versus `R_cand` is `rho=+0.092`. The manuscript labels this diagnostic `D_cand` to avoid an unsupported reliability claim.

## Exclusions

The complete design contains 90 model-layer-task cells. The delivered Phase-2 records include 56:

- 15 cells are absent because three model-task runs failed the middle-layer learnability gate: BERT-gender, Qwen-gender, and Gemma-gender;
- 19 cells are absent because layer-specific evaluator checks returned no score;
- the exact failed evaluator accuracy and subreason were not persisted for those 19 cells.

The attached `analysis/phase2_inclusion_matrix.csv` gives one row per planned cell. Exclusions are concentrated in early layers: 8 at layer position 1, 6 at position 2, 3 at position 3, and one each at positions 4 and 5. A symmetric 0.55 middle-layer gate retains 16 model-task runs; a 0.60 gate retains 13. A complete layer-level threshold sensitivity cannot be reconstructed because the failed layer scores were not saved.

## Data flow verified in code

- Candidate/evaluator/intervention/test fractions are 0.40/0.20/0.30/0.10 after sentence deduplication and four-cell balancing.
- WinoGender has only 188 records. Its realized split is 72 candidate, 36 evaluator, 52 intervention/reference, and 24 test examples; the registered 4,000-direction reference size is capped at 52 with no resampling.
- The candidate probe and Hessian use the candidate fold. Five evaluator pairs use bagged evaluator-fold data. Candidate accuracy uses the test fold.
- The nonlinear candidate Jacobian direction is estimated on the intervention fold, and the edit is scored on that same fold. Thus the four top-level folds are disjoint, but direction estimation and scoring are not cross-fitted.
- SVA extraction occurs before the target verb, so the inflected verb is not visible. WinoGender uses the complete sentence and therefore exposes the pronoun by design. Group-held-out template or occupation splits were not run.
- The Hessian includes all trainable weights and biases and uses PyHessian power iteration with `max_iter=100` and `tol=1e-3`. The saved outputs contain `A` and `lambda_max`, not eigenvectors or convergence residuals. The Hessian loss also omits AdamW weight decay and the MKA training penalty.

## Code checks

The supplied current snapshot contains benchmark, gate, metric, intervention, synthetic, preregistered analysis, and plotting code; model/task configurations; SVA and WinoGender data; manifests; and saved Phase-2/synthetic/control outputs. In a clean CPU test environment, all 109 supplied unit tests passed. This verifies the delivered snapshot's tested invariants, not byte identity with all three commits that generated the records.

## Missing evidence that requires new runs

The saved aggregates cannot support the following requested analyses:

- post-edit retrained linear and nonlinear decoders;
- orientation-corrected accuracy, AUC, and log loss from per-example predictions;
- oracle, random/norm-matched, LEACE, INLP/RLACE candidate-specific, higher-rank, and direction-stability baselines on the real representations;
- cross-fitted Jacobian directions;
- pre-target WinoGender extraction and group-held-out splits;
- basis-invariant Hessian subspace alignment and sensitivity over `k`;
- complete 0.55/0.60 layer-evaluator threshold sensitivity.
- the registered correlated target-shortcut synthetic condition.

Those analyses need cached representations, per-example predictions, saved Hessian eigenvectors, or new transformer/probe runs. They are identified as future work or limitations in the manuscript rather than presented as completed experiments.

## Included audit artifacts

- `scripts/analyze_archives.py`: deterministic archive audit and sensitivity analysis;
- `analysis/archive_analysis.json`: machine-readable results;
- `analysis/phase2_inclusion_matrix.csv`: all 90 planned Phase-2 cells and status;
- `CITATION_AUDIT.md`: primary-source bibliography and claim audit;
- `REVIEW_RESPONSE.md`: reviewer-comment disposition;
- `reproducibility_checklist_draft.tex` and its rendered PDF.
