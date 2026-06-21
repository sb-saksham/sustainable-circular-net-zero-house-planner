# core/run_store.py
"""Persistence for planner runs — writes input, output, and debug logs to a per-run folder."""
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from pydantic import BaseModel

RUNS_DIR = Path("runs")


def generate_run_id() -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    short_uuid = uuid4().hex[:8]
    return f"{timestamp}_{short_uuid}"


def _to_jsonable(obj):
    """Recursively convert Pydantic models / nested structures into JSON-serializable data."""
    if isinstance(obj, BaseModel):
        return obj.model_dump(mode="json")
    if isinstance(obj, dict):
        return {k: _to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_to_jsonable(v) for v in obj]
    return obj


def save_run(run_id: str, planner_input: BaseModel, result: dict) -> Path:
    """Write input.json, output.json, debug.json for a completed planner run."""
    run_dir = RUNS_DIR / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    debug_logs = result.pop("debug_logs", [])
    retry_count = result.get("retry_count", 0)

    input_path = run_dir / "input.json"
    output_path = run_dir / "output.json"
    debug_path = run_dir / "debug.json"

    input_path.write_text(
        json.dumps(_to_jsonable(planner_input), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    output_path.write_text(
        json.dumps(_to_jsonable(result), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    debug_path.write_text(
        json.dumps(
            {"run_id": run_id, "retry_count": retry_count, "logs": debug_logs},
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    return run_dir