"""Illustrative warehouse cost. Not a Databricks bill."""

from __future__ import annotations

from lakehouse_poc.synthetic import NOTICE


def estimate(
    hours: float = 2.0,
    dbus_per_hour: float = 12.0,
    usd_per_dbu: float = 0.55,
) -> dict[str, object]:
    compute = hours * dbus_per_hour * usd_per_dbu
    return {
        "notice": NOTICE,
        "kind": "illustrative_assumption_not_invoice",
        "hours": hours,
        "dbus_per_hour": dbus_per_hour,
        "usd_per_dbu": usd_per_dbu,
        "compute_usd": round(compute, 4),
        "measured_dbus": None,
        "sql_warehouse": "not-run",
    }
