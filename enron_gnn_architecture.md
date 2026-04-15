# Enron GNN Anomaly Detection — Design & Decision Architecture

## Project Goal

Identify unusual communication patterns in the Enron email corpus using Graph Neural Networks, with the intent of surfacing behaviorally anomalous actors without reading email content. Outputs a ranked suspiciousness score per person, evaluated against the indicted executive set held out entirely from training.

The broader thesis: **what does coordinated fraudulent behavior look like in graph structure alone, and can it be detected from seemingly innocuous metadata?**

---

## Article Series Structure

1. **Why graphs at all?** — What classical tabular anomaly detection structurally cannot see, and why graph topology changes the problem
2. **What the graph reveals** — Model outputs tied to known Enron events and named actors
3. **Where it breaks** — Honest critique: sensitivity to construction choices, the evaluation problem, what the model missed and why

---

## Graph Construction Decisions

### Nodes
- **Unit:** People, not email addresses
- **Rationale:** People commit fraud, not email addresses
- **Implication:** Requires entity resolution pre-processing — same person may appear under multiple addresses. Resolved via display name matching and domain heuristics. Ambiguous cases documented explicitly as a modeling assumption.
- **Minimum threshold:** Nodes with fewer than 90 days of correspondence in a given window are excluded from scoring in that window. No imputation.

### Edges
- **Structure:** Multigraph — multiple directed edges between the same pair are preserved, not aggregated
- **Relationship definition:** Bidirectional correspondence required to constitute a relationship. One-directional emails are captured but treated differently from mutual exchanges.
- **Rationale for bidirectionality:** Filters mass distribution emails naturally. A reply-all chain does not constitute a relationship. One-directional volume to a single recipient is itself retained as a signal.
- **Known failure mode:** Reply-all chains can create artificial reciprocity. Hybrid approach: reciprocity is a signal, not a hard filter.
- **Edge features preserved:** Volume, timestamp, response latency, thread depth, CC flag

### Excluded Data
- Mailing lists are not given their own nodes — exploded to individual edges where possible, filtered where not resolvable
- Any feature not represented across a high percentage of corpus instances is excluded. No imputation, no gap-filling.
- Organizational metadata (department, title, geo) excluded — high sparsity (~150 clean records against a much larger node set) and leakage risk (model may learn org structure rather than anomaly)

---

## Feature Design

All features are behavioral and structural. No content reading required.

| Group | Features | Coverage Risk |
|---|---|---|
| Topology | Degree, reciprocity rate, clustering coefficient | Low |
| Temporal | Email frequency, burstiness, time-of-day distribution | Low |
| Behavioral | CC rate, reply latency, thread depth, one-directional ratio | Low-Medium |
| Content-derived | Email length, subject line entropy | Medium — added in later phase |

Features are added in groups sequentially. Marginal contribution to anomaly signal is measured at each addition. This forms the sensitivity analysis.

---

## Temporal Design

### Window
- **Length:** 90 days rolling
- **Rationale:** Aligned to quarterly earnings fraud timelines — domain-informed, not arbitrary
- **Step interval:** Weekly — gives sufficient resolution to observe when anomaly scores begin climbing
- **Corpus focus:** Mid-2000 through late-2001 covers the most signal-rich period

### Baseline Definition
- Each person's baseline is their **own 90-day history**, not the population mean
- Anomaly score = deviation from personal baseline, not deviation from peers
- Rationale: Protects against org-structure effects and seniority-correlated communication volume

### Sparse Data Handling
- No special casing. Nodes without 90 days of meaningful correspondence in a window simply receive no score for that window.
- Consistent with no-imputation principle.

---

## Modeling Approach

### Framework
- **PyTorch Geometric** — primary modeling library
- **PyGOD** — benchmark and reference implementations for graph outlier detection
- **NetworkX** — graph construction and exploratory analysis before model training
- **Weights & Biases or MLflow** — experiment tracking across runs

### Architecture
- Graph Autoencoder (GAE/VGAE) baseline for reconstruction-error-based anomaly scoring
- Anomaly score derived from reconstruction error — high error = structurally unusual node
- Temporal layer: snapshot embeddings passed through GRU to capture behavioral drift over time
- Self-supervised — no labels used in training or inference

### Key Anomaly Signals the Model Should Surface
- **Reciprocity collapse** — mutual relationship goes one-directional
- **Temporal burstiness** — steady communication becomes clustered
- **Network bridging** — person begins connecting previously disconnected groups
- **CC avoidance** — habitual CC behavior suddenly stops
- **Response latency shift** — consistent latency pattern changes materially

---

## Evaluation Design

### Holdout Strategy
- Indicted executive names held out entirely from model training
- No names, roles, or outcomes used as features or labels during training
- Prevents cross-contamination of behavioral signal with known outcomes

### Metrics
- **Primary:** AUPRC (Area Under Precision-Recall Curve) — appropriate for small positive class
- **Secondary:** AUROC — evaluates ranking quality across all thresholds
- **Avoid:** F1 at fixed threshold — arbitrary cutoff, misleading with imbalanced classes

### Validation Layers
1. Quantitative: AUPRC against indicted set
2. Temporal: Do anomaly scores spike around known Enron event dates? (used as validation, never as training signal)
3. Qualitative: Inspect top-ranked non-indicted nodes — may surface genuinely interesting findings or reveal model artifacts

### Known Enron Reference Dates
- These are validation checkpoints only, not training boundaries

| Date | Event |
|---|---|
| 2001-08-14 | Skilling resignation |
| 2001-10-16 | Earnings restatement announced |
| 2001-10-31 | SEC investigation opens |
| 2001-12-02 | Bankruptcy filing |

---

## Sensitivity Analysis Plan

Each of the following is varied independently while holding others fixed:

1. **Reciprocity threshold** — how many exchanges define a real relationship
2. **Window length** — 30 vs. 90 days
3. **Feature groups** — topology only → add temporal → add behavioral → add content-derived
4. **Edge weighting** — binary vs. volume-weighted vs. frequency-weighted
5. **Aggregation function** — mean vs. sum vs. max (especially important given high-degree hub nodes)
6. **GNN depth** — number of message-passing layers (over-smoothing risk)

Results of sensitivity analysis feed directly into Article 3.

---

## Open Questions / Future Decisions

- Exact reciprocity exchange threshold to define a relationship (to be determined empirically)
- Whether multigraph is aggregated at any stage or preserved throughout
- Content-derived features (email length, subject entropy) — added in Phase 2 after baseline is established

---

## Explicit Non-Decisions (and Why)

| Choice | Rationale for Deferring |
|---|---|
| Event-driven temporal boundaries | Would only capture post-event state, not the transition. Rolling window captures the transition. |
| Organizational features | Sparsity and leakage risk outweigh potential signal |
| Supervised training | No clean labels available; self-supervised preserves methodological honesty |
| Population-level anomaly baseline | Masks role/seniority effects; personal baseline is more meaningful |
