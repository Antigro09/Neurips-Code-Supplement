# Phase-2 results and final interpretation

The result files store the candidate-dependent quantity under `R_cand`. The
paper calls it \(D_{\mathrm{cand}}\) because the registered construct-validity
battery failed. This document uses the paper's terminology while preserving
the archived field names in commands and tables.

## Supplied records

- Runner: `scripts/ws8_rerun.py`
- Records: `results/benchmark_v2/`
- Locked outcome: `results/benchmark_v2/PREREG_V2_OUTCOME.json`
- Candidate records: 3,360
- Included model-layer-task cells: 56 of 90
- Architecture medians: 168

All six models contribute SVA or SST-2 cells. Pythia and GPT-2 contribute
WinoGender cells.

## Candidate dependence

No included cell assigns one value to every candidate. Fifty-one of 56 cells
assign all 60 candidates distinct values. The other distinct-value counts are
59, 49, 44, 41, and 18.

This check establishes candidate dependence. It does not establish that the
diagnostic measures reliability, information erasure, or minimal collateral
damage.

## Synthetic checks

The supplied synthetic conditions compare the archived `R_cand` field with
planted direction recovery. Pooled Kendall \(\tau_b\) is 0.799 over 2,880
linear-family candidates and 0.750 over 540 nonlinear candidates.

Conditioning pair comparisons on generator replicate and shortcut strength
gives \(\tau_b=0.720\) for the linear family and 0.710 for the nonlinear
family. Conditioning on architecture as well gives 0.521 and 0.240.

These rank checks do not validate the diagnostic. The registered driver omitted
SP1's permutation test; the archive reconstruction labels its permutation test
post hoc. The nonlinear top-recovery band places 93.3% of diagnostic values
within 0.02 of one, above the registered 20% saturation limit. The linear
family also misses the registered range threshold. SP3 requires every check,
so the locked battery rejects the diagnostic. The delivered synthetic records
also omit the registered correlated target-shortcut condition.

## Descriptive real-data re-test

The locked rubric does not license a real-data geometry claim after SP3 fails.
The completed re-test remains useful as a record of the registered analysis.

| comparison | estimate | status |
|---|---:|---|
| \(A\) vs. \(D_{\mathrm{cand}}\) | \(-0.042\) | registered point |
| within-cell architecture ranks | \(-0.143\) | post hoc |
| architecture hit rate | \(0.375\) | registered point |
| candidate accuracy vs. \(D_{\mathrm{cand}}\) | \(-0.190\) | baseline |

The archived permutation value for the first row is \(p=0.59\). The registered
cell bootstrap gives a 95% interval of \([-0.228,0.153]\). Post-hoc
model-task, model, and hierarchical bootstraps remain wide and include zero.
These estimates describe the tested cells rather than a population of models.

## Attacker/evaluator control

The matched-versus-split control isolates evaluator coupling. AlterRep's mean
fixed-evaluator target-damage quantity falls from 0.983 under the matched probe
to 0.640 under a separately trained evaluator. The mean cell gap is 0.343,
with a 95% cell-bootstrap interval of \([0.164,0.527]\) and an exact two-sided
cell sign-flip value of \(p=.0156\).

FGSM and PGD remain at 1.000 under both conditions. Their saturation reflects
the audited attack magnitude and does not measure evaluator coupling.

## Limits of the saved archive

The Phase-2 records omit per-example predictions, edited representations,
failed layer-level evaluator accuracies, and Hessian eigenvectors. The archive
therefore cannot compute:

- orientation-corrected accuracy, AUC, or log loss;
- fresh post-edit linear or nonlinear decoders;
- basis-invariant Hessian subspace alignment;
- complete layer-level threshold sensitivity.

Direction estimation and edit scoring also share the intervention fold.
WinoGender exposes its target pronoun and supplies only 52 direction/scoring
examples per included cell.

## Reproduce

From `reported_code/`:

```bash
pytest -q
python -m scripts.prereg_v2_eval --input-dir results/benchmark_v2
```

From the supplement root:

```bash
python audit/analyze_archives.py
```

The archive-level script reproduces the reported point estimates and writes the
dependence-aware summaries and inclusion matrix. Monte Carlo intervals can
vary across reruns; the point estimates are deterministic.
