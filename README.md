        # Longitudinal GxE Modeling Framework — Public Showcase

        > **Boundary notice:** This repository is a **sanitized public-ready showcase** built with zero shared Git history from its private core repository. All fixtures are 100% synthetic, and proprietary algorithms are abstracted as a labeled black box. See [`PATENT_DISCLOSURE_GATE.md`](PATENT_DISCLOSURE_GATE.md) before flipping visibility to Public.

        ---

        ## 1. Problem & Impact Summary

        Identifying robust gene-by-environment interactions over repeated clinical waves is vulnerable to data leakage, family-cluster splitting bias, and poor interpretability between predictive tree models and confirmatory statistical frameworks. This numbered pipeline enforces pre-index leakage checks and cluster-safe validation before handing candidate factors to structural confirmation.

        **Key outcomes:**
        - Leakage-gated, family-clustered cross-validation pipeline ensuring strict separation of training and holdout splits
- Unified orchestration bridging GPU-accelerated tree screening and confirmatory longitudinal structural modeling
- 100% synthetic cohort generator enabling safe public contract testing without restricted phenotype files

        ---

        ## 2. High-Level Architecture (Black-Box View)

        ```mermaid
        flowchart LR
  SYN["Synthetic Longitudinal Panel<br/>(Family-Clustered Splits)"] --> GATE["Leakage & Censoring Gate"]
  GATE --> ENG["Black-Box:<br/>Predictive & Structural Modeling Engine"]
  ENG --> OUT["Consensus Factor Summary<br/>& Fit Metrics JSON"]
        ```

        *Encapsulated private component:* **Predictive & Structural Modeling Engine (custom dynamic temporal scaling, multi-zone trajectory alignment, and consensus weighting)**.

        ---

        ## 3. 60–90 Second Demo Walkthrough (Synthetic Data)

        1. Run the zero-dependency sandbox demo against the synthetic longitudinal fixture.
2. Inspect the consensus output schema with redacted placeholder factor labels.
3. Review general pipeline trade-offs without exposing proprietary feature-engineering steps.

        *(Screen recordings and screenshots added here must use synthetic data only, skipping IDE views, config files, and raw payload/header tabs.)*

        ---

        ## 4. General Engineering Trade-offs

        - **Cluster-safe validation vs. naive random splits:** Prevents optimistic bias when correlated individuals appear in repeated longitudinal waves.
- **Numbered staged pipeline vs. monolithic notebook:** Enables independent caching, unit testing, and reproducible execution across CPU and GPU hosts.
- **Synthetic-by-default test fixtures:** Protects restricted research datasets while keeping interface tests runnable anywhere.

        ---

        ## 5. Sandbox Contract & Quickstart

        - **API Contract (I/O only):** [`openapi.yaml`](openapi.yaml)
        - **Synthetic Fixture:** [`fixtures/synthetic_sample.json`](fixtures/synthetic_sample.json)
        - **Runnable Sandbox Demo:** [`examples/sandbox_demo.py`](examples/sandbox_demo.py)
        - **Domain-Agnostic Engineering Sample:** [`examples/resilient_client.py`](examples/resilient_client.py)
        - **Automated Hygiene Gate:** [`scripts/hygiene_scan.py`](scripts/hygiene_scan.py) + [`.github/workflows/hygiene-gate.yml`](.github/workflows/hygiene-gate.yml)

        ```bash
        # Run synthetic sandbox contract demo
        python examples/sandbox_demo.py

        # Run hygiene leak scanner (must exit 0)
        python scripts/hygiene_scan.py

        # Run unit & contract tests
        pytest -q
        ```
