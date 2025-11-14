from __future__ import annotations

from typing import Dict, Any, Optional, List

_RUN_CACHE: Dict[str, dict] = {}
_CSV_CACHE: Dict[str, str] = {}


def save_run_json(run_id: str, payload: dict) -> str:
    """Persist run payload in memory."""
    _RUN_CACHE[run_id] = payload
    return run_id


def save_run_csv(run_id: str, csv_text: str) -> str:
    """Persist CSV export text in memory."""
    _CSV_CACHE[run_id] = csv_text
    return run_id


def load_run(run_id: str) -> Optional[dict]:
    return _RUN_CACHE.get(run_id)


def load_run_csv(run_id: str) -> Optional[str]:
    return _CSV_CACHE.get(run_id)


def list_runs(domain: Optional[str] = None) -> List[dict]:
    items: List[dict] = []
    for run_id in reversed(list(_RUN_CACHE.keys())):
        payload = _RUN_CACHE[run_id]
        run_domain = payload.get("options", {}).get("domain")
        if domain is not None and run_domain != domain:
            continue
        summary = payload.get("summary") or {}
        meta = payload.get("meta") or {}
        items.append(
            {
                "run_id": run_id,
                "domain": run_domain,
                "phase": payload.get("phase"),
                "progress": payload.get("progress"),
                "started_at": summary.get("started_at") or meta.get("started_at"),
                "duration_sec": summary.get("duration_sec"),
            }
        )
    return items
