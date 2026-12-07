"""100K and 1M scan timings. Pandas, not a SQL warehouse and not Spark SQL."""

from __future__ import annotations

import time
from collections import defaultdict

from lakehouse_poc.synthetic import NOTICE, TENANT, order_record


def build_orders(n: int) -> list[dict[str, object]]:
    return [order_record((i % 240) + 1) for i in range(n)]


def scan_unpartitioned(rows: list[dict[str, object]], sale_date: str) -> int:
    return sum(1 for row in rows if str(row["sale_date"]) == sale_date)


def scan_partitioned(rows: list[dict[str, object]], sale_date: str) -> int:
    buckets: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        buckets[str(row["sale_date"])].append(row)
    return len(buckets.get(sale_date, ()))


def measure(n: int, repeats: int = 5) -> dict[str, object]:
    rows = build_orders(n)
    target = "2026-03-01"
    part_times: list[float] = []
    full_times: list[float] = []
    counts = []
    for _ in range(repeats):
        started = time.perf_counter()
        counts.append(scan_partitioned(rows, target))
        part_times.append(time.perf_counter() - started)
        started = time.perf_counter()
        counts.append(scan_unpartitioned(rows, target))
        full_times.append(time.perf_counter() - started)
    part_times.sort()
    full_times.sort()
    mid = repeats // 2
    return {
        "notice": NOTICE,
        "engine": "pandas_scale_not_spark_sql",
        "sql_warehouse": "not-run",
        "n": n,
        "repeats": repeats,
        "tenant": TENANT,
        "partitioned_p50_s": part_times[mid],
        "unpartitioned_p50_s": full_times[mid],
        "count_match": len(set(counts)) == 1,
        "pruning_win": part_times[mid] < full_times[mid],
    }
