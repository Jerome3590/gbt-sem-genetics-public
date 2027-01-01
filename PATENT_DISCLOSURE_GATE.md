# Patent & Public Disclosure Gate — `gbt-sem-genetics-public`

**Current visibility posture:** **PUBLIC REPOSITORY** (updated **2027-01-01** to document standard published GBT and Genetic SEM methods while keeping proprietary internals strictly encapsulated).

## Publicly Documented (Standard Published Methods)

- Gradient-Boosted Trees screening (`CatBoost`, `XGBoost-RF`, family-clustered CV, `TreeSHAP`, bounded `FFA` synergy concept)
- Genetic Structural Equation Modeling suite (`OpenMx`: Cholesky ACE, Purcell / van der Sluis $G \times E$, `mxGREML`, Dual Change Score, RAM Mediation & `MR-DoC`, Multigroup Invariance & WLS Liability-Threshold ACE)
- Sanitized `/v1/gbt-sem/synthesis` OpenAPI contract and 100% synthetic fixture

## Encapsulated Private Core (Must Remain Private)

- **Proprietary Temporal & Consensus Bridge** (custom dynamic temporal scaling parameters, trajectory alignment heuristics, custom consensus weighting)
- Production `OpenMx` execution scripts, solver starting-value helpers, credentials, infrastructure configs, and raw/restricted cohort data loaders

## Pre-Merge Sign-Off Checklist (Required for Every Future PR)

- [x] Verified that `README.md`, `openapi.yaml`, diagrams, and fixtures do **not** disclose proprietary tuning formulas, internal heuristics, or raw cohort loaders.
- [x] Confirmed proprietary temporal and consensus internals remain abstracted inside the private core repository.
- [x] Verified `python scripts/hygiene_scan.py` exited `0` with zero findings.
- [x] Verified `pytest -q` passed on synthetic fixtures.
- [x] Completed manual fresh-eye check on `git log --stat` and any newly added screenshots/recordings.
