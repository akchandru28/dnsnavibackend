from __future__ import annotations

import json
import csv
from io import StringIO
from typing import Iterable, Mapping, Any


def to_json(data: Any, *, indent: int = 2) -> str:
    """Convert arbitrary in-memory data to a JSON string."""
    return json.dumps(data, indent=indent, default=str)


def to_csv(rows: Iterable[Mapping[str, Any]]) -> str:
    """Convert iterable rows (list of dict-like objects) into CSV text."""
    rows = list(rows)
    if not rows:
        return ""

    fieldnames = list(rows[0].keys())
    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    for row in rows:
        writer.writerow(row)

    return buf.getvalue()
