from __future__ import annotations

from typing import Iterable, List, Any, Mapping, Optional
import time
import hashlib

from .exporters import to_json, to_csv


def now() -> float:
    return time.time()


def rrkey(name: str, rtype: str) -> str:
    return f"{name.lower()} {rtype.upper()}"


def canon_answers(ans: Iterable[str]) -> List[str]:
    return sorted(set([a.strip() for a in ans]))


def hash_snapshot(snapshot: dict) -> str:
    m = hashlib.sha256()
    for k in sorted(snapshot.keys()):
        m.update(k.encode())
        for v in snapshot[k]:
            m.update(v.encode())
    return m.hexdigest()


def prompt_export(
    data: Any,
    rows: Optional[Iterable[Mapping[str, Any]]] = None,
) -> Optional[str]:
    """
    Prompt the user for how to export data and return the serialized text.

    No files are written. Returns JSON/CSV text or None if skipped.
    """
    while True:
        choice = input("\nExport format? [j]son / [c]sv / [n]one  : ").strip().lower()

        if choice in ("j", "json"):
            text = to_json(data)
            print("\n=== JSON EXPORT ===\n")
            print(text)
            return text

        if choice in ("c", "csv"):
            if rows is None:
                if isinstance(data, dict):
                    rows_local = [data]
                else:
                    rows_local = list(data)
            else:
                rows_local = rows
            text = to_csv(rows_local)
            print("\n=== CSV EXPORT ===\n")
            print(text)
            return text

        if choice in ("n", "no", ""):
            print("Skipping export.")
            return None

        print("Please choose j / c / n.")
