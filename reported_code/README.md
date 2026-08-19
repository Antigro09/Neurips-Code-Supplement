# When Intervention Scores Do Not Rank Probes

This directory contains the code, configurations, data, and saved outputs used
for the paper's Phase-1 audit, Phase-2 candidate-dependent diagnostic,
attacker/evaluator control, synthetic checks, and figure generation.

## Terminology

The archived JSON field `R_cand` corresponds to \(D_{\mathrm{cand}}\) in the
paper. The paper changed the symbol because the registered validity battery
rejected this quantity as a general reliability measure. It remains a
candidate-dependent fixed-evaluator diagnostic.

The Phase-1 field `R` stores the maximum over five intervention scores. Phase 1
assigns the same value to every candidate inside a model-layer-task cell, so it
cannot rank those candidates.

Files under `PREREGISTRATION_v2.md` and `docs/WS5_DESIGN.md` preserve the
registered design and its prospective terminology. Use the paper and
`docs/RESULTS_v2.md` for the final interpretation.

## Layout

- `configs/`: model and benchmark configurations.
- `data/`: SVA and WinoGender inputs used by the supplied pipeline.
- `src/`: probe, intervention, scoring, Hessian, and task implementations.
- `scripts/`: benchmark runners, registered evaluators, controls, and analysis.
- `results/benchmark_v2/`: 3,360 Phase-2 records, manifests, and locked outcome.
- `results/ws4/`: matched-versus-split attacker/evaluator output.
- `results/ws5/`: synthetic records and registered battery summaries.
- `tests/`: unit and regression tests.

The archive root also contains the Phase-1 records, a flat Phase-2 copy,
dependence-aware audit outputs, and the inclusion matrix.

## Setup

Create an isolated Python environment, then install the pinned package list:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

Gemma and Llama require access to their public Hugging Face model pages:

- https://huggingface.co/google/gemma-2-2b
- https://huggingface.co/meta-llama/Llama-3.2-3B

The URLs above point to pre-existing third-party resources. This supplement
does not link to an author-controlled repository.

## Verification

Run the test suite from this directory:

```bash
pytest -q
```

Run a small end-to-end check:

```bash
python -m scripts.smoke_test
python -m scripts.run_model --config configs/tiny.yaml
```

## Reported analyses

The original Phase-1 benchmark:

```bash
python -m scripts.run_model --config configs/pythia.yaml
python -m scripts.aggregate
```

The Phase-2 locked evaluator:

```bash
python -m scripts.prereg_v2_eval --input-dir results/benchmark_v2
```

The attacker/evaluator control and synthetic driver:

```bash
python -m scripts.ws4_attacker_evaluator --help
python -m scripts.ws5_run --help
```

Run the archive-level reconstruction from the supplement root:

```bash
python audit/analyze_archives.py
```

The generic scored-object audit accepts a JSONL or CSV export from another
pipeline. The paper does not report an external-pipeline application:

```bash
python -m scripts.audit_external_results --help
```

## Interpretation limits

The saved Phase-2 records do not include per-example predictions, edited
representations, or Hessian eigenvectors. They cannot support post-edit decoder
retraining, orientation-aware metrics, or basis-invariant Hessian analyses.
The synthetic records omit the registered correlated target-shortcut
condition. The supplied code and results make no claim that
\(D_{\mathrm{cand}}\) proves concept erasure.
