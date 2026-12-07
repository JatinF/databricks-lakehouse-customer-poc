"""Local MERGE analog. Delta Lake MERGE INTO on a Databricks cluster is not-run."""

from __future__ import annotations

from lakehouse_poc.synthetic import NOTICE


def merge_orders(
    current: list[dict[str, object]],
    incoming: list[dict[str, object]],
) -> dict[str, object]:
    by_id = {str(row["order_id"]): dict(row) for row in current}
    inserted = 0
    updated = 0
    for row in incoming:
        key = str(row["order_id"])
        if key in by_id:
            by_id[key] = dict(row)
            updated += 1
        else:
            by_id[key] = dict(row)
            inserted += 1
    return {
        "notice": NOTICE,
        "engine": "in_process_merge_not_delta_service",
        "rows": len(by_id),
        "inserted": inserted,
        "updated": updated,
        "delta_merge": "not-run",
    }
