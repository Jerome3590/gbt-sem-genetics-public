# GBT (TreeSHAP ∩ FFA) + Genetic SEM Framework — Public

> **Boundary notice:** This repository is a **sanitized public repository** built with zero shared Git history from its private core repository. Standard published methods (**Gradient-Boosted Trees** and **Genetic Structural Equation Modeling**) and architectural contracts are documented openly; proprietary temporal scaling, trajectory alignment heuristics, custom consensus weighting, production `OpenMx` scripts, and raw data loaders remain encapsulated in the private core repository. See [`PATENT_DISCLOSURE_GATE.md`](PATENT_DISCLOSURE_GATE.md) for ongoing disclosure guardrails.

---

## 1. Problem & Impact Summary

Nonlinear **Gradient-Boosted Trees (GBT)** (`CatBoost` + `XGBoost-RF`) detect complex gene × environment × time interactions with strong predictive power, but cannot partition additive genetic ($A$), shared environmental ($C$), and unique environmental ($E$) variance or establish causal direction. Conversely, **Genetic Structural Equation Modeling (`OpenMx`)** confirms biometric heritability ($h^2$), $G \times E$ moderation, and causal directionality (`MR-DoC`), but struggles to screen high-dimensional nonlinear exposure spaces.

This staged framework bridges both worlds: **family-clustered GBT screening (`TreeSHAP ∩ FFA`)** nominates leakage-free candidate moderators $\widehat{M}(E,t)$ and interaction sets before handing them to **confirmatory Genetic SEM** evaluated on an unwarped calendar clock.

**Key outcomes:**
- Family-clustered cross-validation (no co-twin leakage) with pre-index censoring and leakage gates
- Dual-architecture GBT consensus (`CatBoost` + `XGBoost-RF`) pairing `TreeSHAP` attributions with bounded symbolic rule extraction (`FFA`)
- Confirmatory `OpenMx` biometric and causal SEM suite covering ACE, $G \times E$, `mxGREML`, Dual Change Score, `MR-DoC`, and multigroup invariance
- 100% synthetic contract fixtures allowing safe public testing without restricted phenotype datasets

---

## 2. High-Level Architecture (GBT → Genetic SEM)

```mermaid
flowchart TD
  subgraph P1["1 · Cohort, Leakage Gate & Splits"]
    A1["Synthetic Longitudinal Twin /<br/>SNP-GRM Panel"] --> A2["Pre-Index Leakage &<br/>Censoring Gate"]
    A2 --> A3["Family-Clustered CV Folds<br/>(No Co-Twin Split)"]
  end

  subgraph P2["2 · Gradient-Boosted Trees Screening"]
    A3 --> B1["GPU CatBoost + XGBoost-RF<br/>Cross-Fitted Ensemble"]
    B1 --> B2["Dual-Model TreeSHAP<br/>Core Driver Ranking"]
    B1 --> B3["Bounded Symbolic FFA<br/>Synergy Candidates"]
    B2 --> B4["TreeSHAP ∩ FFA Candidate Set<br/>+ OOF Moderator M_hat(E, t)"]
    B3 --> B4
  end

  subgraph P3["3 · Black-Box Bridge (Private Core)"]
    B4 --> C1["Proprietary Temporal Scaling,<br/>Trajectory Alignment &<br/>Custom Consensus Weighting"]
  end

  subgraph P4["4 · Confirmatory Genetic SEM (OpenMx · Unwarped Clock)"]
    A3 --> D1["Cholesky ACE<br/>(Multivariate Decomposition)"]
    C1 --> D2["Purcell / van der Sluis G×E<br/>(rGE Means Control)"]
    C1 --> D3["mxGREML SNP-GRM<br/>Moderation"]
    A3 --> D4["Dual Change Score<br/>(Unwarped Calendar Waves)"]
    C1 --> D5["RAM Mediation & MR-DoC<br/>(PRS + Time Directionality)"]
    A3 --> D6["Multigroup Invariance &<br/>WLS Liability-Threshold ACE"]
  end

  subgraph P5["5 · Synthesis & Contract QA"]
    D1 --> E1["Causal Synthesis &<br/>What-If G×E Decision Matrix"]
    D2 --> E1
    D3 --> E1
    D4 --> E1
    D5 --> E1
    D6 --> E1
    E1 --> E2["OpenAPI Contract Validation<br/>+ Hygiene Gate (pytest)"]
  end

  style P1 fill:#eef4ff,stroke:#3b5b92
  style P2 fill:#fff6ea,stroke:#c27803
  style P3 fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 5 5
  style P4 fill:#f5efff,stroke:#6b3fa0
  style P5 fill:#eefaf4,stroke:#2e7d5b
```

*Encapsulated private component:* **Proprietary Temporal & Consensus Bridge** (custom dynamic temporal scaling, trajectory alignment heuristics, consensus weighting, production `OpenMx` execution scripts, and raw study data loaders).

---

## 3. Analytical Methods Covered (Public Stack vs. Private Core Boundary)

| Layer | Standard Published Methods (Documented Publicly) | Private Core Boundary |
| :--- | :--- | :--- |
| **Gradient-Boosted Trees (Predictive Screening)** | `CatBoost` + `XGBoost-RF` dual-architecture ensemble; family-clustered Monte Carlo CV; out-of-fold moderator $\widehat{M}(E,t)$; dual-model `TreeSHAP` core driver ranking; bounded symbolic `FFA` rule extraction for pairwise interaction lifts | Custom dynamic temporal scaling parameters, trajectory alignment heuristics, internal feature selection cutoffs, and training configs |
| **Genetic SEM Suite (`OpenMx` Confirmation)** | **Cholesky ACE** multivariate variance decomposition; **Purcell / van der Sluis $G \times E$** moderation with $r_{GE}$ means control; **`mxGREML`** SNP-GRM moderation; **Dual Change Score** / growth simplex on unwarped calendar waves; **RAM Mediation & `MR-DoC`** (breaking Markov equivalence with PRS + time); **Multigroup Invariance & WLS Liability-Threshold ACE** | Production `OpenMx` model scripts, solver tuning/starting-value helpers, synthesis scoring formulas, and restricted cohort loaders |

---

## 4. 60–90 Second Demo Walkthrough (Synthetic Data)

1. Run `python examples/sandbox_demo.py` to load the 100% synthetic GBT → SEM handoff fixture (`fixtures/synthetic_sample.json`).
2. Inspect each record's paired `gbt_screening` block (`CatBoost` + `XGBoost-RF`, `TreeSHAP ∩ FFA` rank, out-of-fold moderator score) and `sem_confirmation` block (`Purcell_GxE_ACE`, `mxGREML_SNP_GRM`, `Dual_Change_Score`, `MR_DoC_Mediation`).
3. Confirm all synthetic outputs enforce `family_clustered_cv: true` and `unwarped_calendar_clock: true` without exposing private datasets, solver configs, or raw logs.

---

## 5. General Engineering Trade-offs

- **Family-clustered CV vs. naive random splits:** Prevents optimistic leakage when twins or correlated family members span repeated clinical waves.
- **Unwarped calendar clock for SEM vs. ML time features:** Preserves valid parametric growth/change interpretation in `OpenMx` while letting GBT screening consume rich time-lagged features.
- **GBT screening + SEM confirmation vs. black-box ML alone:** Separates exploratory nonlinear interaction discovery from confirmatory heritability, moderation, and causal testing.
- **Synthetic-by-default contract fixtures:** Protects restricted cohort phenotypes while keeping API and schema tests runnable anywhere.

---

## 6. Sandbox Contract & Quickstart

- **API Contract (I/O only):** [`openapi.yaml`](openapi.yaml) (`POST /v1/gbt-sem/synthesis`)
- **Synthetic Fixture:** [`fixtures/synthetic_sample.json`](fixtures/synthetic_sample.json)
- **Runnable Sandbox Demo:** [`examples/sandbox_demo.py`](examples/sandbox_demo.py)
- **Domain-Agnostic Engineering Sample:** [`examples/resilient_client.py`](examples/resilient_client.py)
- **Automated Hygiene Gate:** [`scripts/hygiene_scan.py`](scripts/hygiene_scan.py) + [`.github/workflows/hygiene-gate.yml`](.github/workflows/hygiene-gate.yml)

```bash
# Run synthetic GBT -> Genetic SEM contract demo
python examples/sandbox_demo.py

# Run hygiene leak scanner (must exit 0)
python scripts/hygiene_scan.py

# Run unit & contract tests
pytest -q
```
