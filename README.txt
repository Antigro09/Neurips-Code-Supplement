Interpretability for Discovery workshop code and data supplement
================================================================

This archive accompanies the anonymous submission titled:

When Intervention Scores Do Not Rank Probes: A Validity Audit of a
Causal-Probing Pipeline

Anonymization
-------------

For double-blind review, exact Git commit identifiers have been replaced by
stable 40-character placeholder values, and local absolute paths have been
replaced by relative paths. The placeholders preserve revision groupings and
counts without identifying the source repository. Original revision metadata
can be restored in a non-anonymous release.

Contents
--------

reported_code/
    Code, configurations, data, tests, and saved outputs used for the reported
    Phase-1 audit, Phase-2 candidate-dependent diagnostic, matched-versus-split
    evaluator control, synthetic checks, aggregation, and figure generation.
    Start with reported_code/README.md.

phase1/
    Phase-1 preregistration, 5,400 result rows, locked outcome, and analysis
    scripts.

phase2/
    Phase-2 preregistration, available result rows and manifests, sweep
    summary, and the complete 90-cell inclusion matrix.

controls/
    Matched-versus-split evaluator output and synthetic-check records.

audit/
    Deterministic archive analysis, machine-readable summaries, citation
    audit, and reproducibility audit.

Scope
-----

The archive reproduces the paper's headline point estimates from the saved
records. The registered synthetic driver omitted one permutation test; the
audit labels its reconstruction post hoc. The saved Phase-2 records do not
contain per-example predictions, edited representations, or Hessian
eigenvectors, so post-edit redecoding and basis-invariant subspace analyses
cannot be reconstructed.

The archived field R_cand is named D_cand in the paper. The registered validity
battery rejected it as a general reliability measure, so the supplement treats
it as a candidate-dependent fixed-evaluator diagnostic. Historical
registration and design files retain the terminology fixed before the outcome
was known.

The original result-generation environment was not archived in full; the audit
states this limitation. No file in this supplement links to author-controlled
web material.
