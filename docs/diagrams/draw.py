"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Paperlane lakehouse POC: medallion data on one workstation",
        "subtitle": "SYN-ORG-PAPERLANE · SYNTHETIC_POC_NOT_A_DEPLOYMENT. Dataset "
        "paperlane-v1-fixed-18. Deployment decision NO-GO.",
        "rows": [
            {
                "label": "Inputs",
                "color": "gray",
                "boxes": [
                    ("ord", "Order files", None, "white"),
                    ("evt", "Event files", None, "white"),
                    ("eng", "Engineer", "loads bronze", "white"),
                ],
            },
            {
                "label": "Medallion (measured)",
                "color": "green",
                "chain": True,
                "boxes": [
                    ("br", "Bronze", "raw files", "orange"),
                    ("dq", "Quality rules", "10 failures held back", "yellow"),
                    ("sv", "Silver", "240 orders · 382 events", "blue"),
                    ("gd", "Gold", "16 rows", "green"),
                ],
            },
            {
                "label": "Uses of silver and gold",
                "color": "blue",
                "boxes": [
                    ("mg", "In-process MERGE", "Delta incremental analog", "blue"),
                    ("mask", "PII mask + tenant RLS", "what the analyst sees", "purple"),
                    ("mdl", "Refund model", "logistic vs majority\nkept: majority", "red"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("an", "Analyst", None, "white"),
                ],
            },
            {
                "label": "Databricks workspace counterparts (need a workspace)",
                "color": "gray",
                "fill": "white",
                "dash": "6 5",
                "boxes": [
                    ("uc", "Unity Catalog", None),
                    ("al", "Auto Loader", None),
                    ("lf", "Lakeflow", None),
                    ("wh", "SQL warehouse", None),
                    ("ms", "Model Serving", None),
                ],
            },
        ],
        "edges": [
            ("ord", "br", None),
            ("evt", "br", None),
            ("eng", "br", None),
            ("sv", "mg", None),
            ("gd", "mask", None),
            ("gd", "mdl", None),
            ("mask", "an", None),
        ],
        "notes": [
            "Spark SQL 3.5.6 on 40,000 rows: partitioned p50 0.44 s vs unpartitioned 0.40 s, "
            "so no pruning win at this size.",
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
