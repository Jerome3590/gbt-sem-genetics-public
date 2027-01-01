#!/usr/bin/env python3
"""Zero-dependency synthetic sandbox demo validating the GBT -> Genetic SEM contract."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from examples.resilient_client import validate_required_fields  # noqa: E402

FIXTURE_PATH = ROOT / "fixtures" / "synthetic_sample.json"
REQUIRED_TOP_KEYS = ("schema_version", "synthetic", "scenario", "records")
REQUIRED_RECORD_KEYS = ("record_id", "factor_label", "env_label", "gbt_screening", "sem_confirmation")
REQUIRED_GBT_KEYS = ("models", "consensus_method", "consensus_rank", "oof_moderator_score", "family_clustered_cv")
REQUIRED_SEM_KEYS = (
    "sem_model",
    "engine",
    "unwarped_calendar_clock",
    "h2_estimate",
    "gxe_moderation_detected",
    "causal_direction_status",
)


def load_synthetic_response(path: Path = FIXTURE_PATH) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    validate_required_fields(data, REQUIRED_TOP_KEYS)
    if data.get("synthetic") is not True:
        raise ValueError("Fixture must be explicitly marked synthetic=true")
    sem_models: list[str] = []
    for rec in data["records"]:
        validate_required_fields(rec, REQUIRED_RECORD_KEYS)
        validate_required_fields(rec["gbt_screening"], REQUIRED_GBT_KEYS)
        validate_required_fields(rec["sem_confirmation"], REQUIRED_SEM_KEYS)
        sem_models.append(rec["sem_confirmation"]["sem_model"])
    return {
        "status": "ok",
        "schema_version": data["schema_version"],
        "synthetic": True,
        "scenario": data["scenario"],
        "record_count": len(data["records"]),
        "sem_models_covered": sem_models,
        "sample_records": data["records"],
    }


def main() -> int:
    response = load_synthetic_response()
    print(json.dumps(response, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
