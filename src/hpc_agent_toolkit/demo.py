"""Bounded offline example: deterministic shards, interruption, validated reuse.

Not a scheduler, optimizer checkpoint engine, or general cache implementation.
Only writes into a fresh private temporary directory.
"""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path
from typing import Any

VERSION = 1
SHARDS = 4
ROWS = 120
SPEC = {"algorithm": "ols-sufficient-statistics-v1", "rows": ROWS,
        "shards": SHARDS, "data": "y=3*x+7+(x%5-2), x=0..119"}


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     allow_nan=False).encode()).hexdigest()


def write_json(path: Path, data: Any) -> None:
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as handle:
        temp = Path(handle.name)
        try:
            json.dump(data, handle, sort_keys=True, indent=2, allow_nan=False)
            handle.write("\n")
        except Exception:
            temp.unlink(missing_ok=True)
            raise
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def points(start: int, end: int) -> list[tuple[int, int]]:
    return [(x, 3*x+7+(x % 5-2)) for x in range(start, end)]


def statistics(data: list[tuple[int, int]]) -> dict[str, int]:
    return {"n": len(data), "x": sum(x for x, _ in data),
            "y": sum(y for _, y in data), "xx": sum(x*x for x, _ in data),
            "xy": sum(x*y for x, y in data)}


def fit(stats: dict[str, int]) -> dict[str, float]:
    n, x, y, xx, xy = (stats[k] for k in ("n", "x", "y", "xx", "xy"))
    denominator = n*xx-x*x
    if n < 2 or denominator <= 0:
        raise ValueError("Degenerate design")
    slope = (n*xy-x*y)/denominator
    return {"slope": slope, "intercept": (y-slope*x)/n}


def plan() -> dict[str, Any]:
    tasks = []
    for i in range(SHARDS):
        start, end = i*ROWS//SHARDS, (i+1)*ROWS//SHARDS
        task = {"task_id": f"shard-{i:02}", "start": start, "end": end}
        task["input_digest"] = digest(points(start, end))
        task["cache_key"] = digest({"spec": SPEC, "task": task})
        tasks.append(task)
    return {"schema_version": VERSION, "mode": "local-synthetic",
            "spec": dict(SPEC), "launch_fingerprint": digest(SPEC),
            "tasks": tasks, "stages": ["map", "validate_merge", "fit", "reference_check"],
            "simulated_interruption_after": 2, "live_hpc": False}


def valid_stats(record: Any, task: dict[str, Any]) -> bool:
    if not isinstance(record, dict):
        return False
    stats = record.get("statistics")
    return (record.get("schema_version") == VERSION
            and record.get("task_id") == task["task_id"]
            and record.get("cache_key") == task["cache_key"]
            and isinstance(stats, dict)
            and set(stats) == {"n", "x", "y", "xx", "xy"}
            and all(type(value) is int for value in stats.values())
            and stats["n"] == task["end"]-task["start"]
            and record.get("output_digest") == digest(stats))


def read_cache(path: Path, task: dict[str, Any]) -> dict[str, int] | None:
    try:
        record = json.loads(path.read_text())
        if valid_stats(record, task):
            return record["statistics"]
    except (OSError, ValueError, TypeError):
        pass
    return None


def run() -> dict[str, Any]:
    workspace = Path(tempfile.mkdtemp(prefix="hpc-agent-demo-"))
    manifest = plan()
    write_json(workspace/"manifest.json", manifest)
    attempts = []
    for attempt in (1, 2):
        hits, computed = [], []
        for task in manifest["tasks"]:
            task_id = task["task_id"]
            path = workspace/f"{task_id}.json"
            if read_cache(path, task) is not None:
                hits.append(task_id)
                continue
            stats = statistics(points(task["start"], task["end"]))
            record = {"schema_version": VERSION, "task_id": task_id,
                      "cache_key": task["cache_key"], "statistics": stats,
                      "output_digest": digest(stats)}
            write_json(path, record)
            computed.append(task_id)
            if attempt == 1 and len(computed) == manifest["simulated_interruption_after"]:
                break
        event = {"attempt": attempt, "computed": computed, "reused": hits,
                 "state": "simulated_interruption" if attempt == 1 else "finished"}
        write_json(workspace/f"attempt-{attempt}.json", event)
        attempts.append(event)

    # Exact expected task identities, not merely a count of arbitrary files.
    records = [read_cache(workspace/f"{t['task_id']}.json", t) for t in manifest["tasks"]]
    if any(record is None for record in records):
        raise RuntimeError("Missing or invalid expected shard")
    merged = {key: sum(record[key] for record in records if record is not None)
              for key in ("n", "x", "y", "xx", "xy")}
    reference = statistics(points(0, ROWS))
    if merged != reference:
        raise RuntimeError("Merged statistics differ from serial reference")
    # Independent reference fit using centered observations, not the same fit routine.
    data = points(0, ROWS)
    mean_x = sum(x for x, _ in data)/ROWS
    mean_y = sum(y for _, y in data)/ROWS
    slope = sum((x-mean_x)*(y-mean_y) for x, y in data)/sum((x-mean_x)**2 for x, _ in data)
    expected = {"slope": slope, "intercept": mean_y-slope*mean_x}
    result = fit(merged)
    if any(abs(result[k]-expected[k]) > 1e-10 for k in result):
        raise RuntimeError("Partitioned fit differs from centered serial reference")
    summary = {"mode": "local-synthetic", "live_hpc": False,
               "launch_fingerprint": manifest["launch_fingerprint"],
               "workspace": str(workspace), "attempts": attempts,
               "total_rows": merged["n"], "fit": result,
               "validation": {"expected_shards": SHARDS, "valid_shards": len(records),
                              "serial_reference": "matched",
                              "scientific_scope": "synthetic regression only",
                              "scheduler": "not_used"}}
    write_json(workspace/"result.json", summary)
    return summary
