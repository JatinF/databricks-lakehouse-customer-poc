from lakehouse_poc.catalog import LETA, OMAR, visible_rows
from lakehouse_poc.challenger import evaluate_balanced
from lakehouse_poc.gates import report
from lakehouse_poc.merge import merge_orders
from lakehouse_poc.scale import measure
from lakehouse_poc.synthetic import order_record


def test_analyst_email_is_masked() -> None:
    rows = [order_record(1)]
    status, visible = visible_rows(LETA, "paperlane.gold.order_features", rows)
    assert status == "ok"
    assert str(visible[0]["email"]).startswith("cu")
    assert "***" in str(visible[0]["email"])
    _, eng = visible_rows(OMAR, "paperlane.bronze.orders", rows)
    assert "@synthetic.example" in str(eng[0]["email"])


def test_merge_updates_and_inserts() -> None:
    current = [order_record(1)]
    incoming = [order_record(1), order_record(2)]
    incoming[0]["amount_cents"] = 1
    out = merge_orders(current, incoming)
    assert out["inserted"] == 1
    assert out["updated"] == 1
    assert out["delta_merge"] == "not-run"


def test_scale_counts_match() -> None:
    result = measure(240, repeats=1)
    assert result["count_match"] is True
    assert result["engine"] == "pandas_scale_not_spark_sql"


def test_gates_include_new_not_run() -> None:
    table = report(
        {
            "DATABRICKS_HOST": "",
            "KAFKA_BOOTSTRAP": "",
            "CLOUD_URI": "",
            "MLFLOW_TRACKING_URI": "",
        }
    )
    assert table["auto_loader"] == "not-run"
    assert table["model_serving"] == "not-run"
    assert table["terraform_apply"] == "not-run"


def test_challenger_keeps_frozen_chooser() -> None:
    metrics = evaluate_balanced()
    assert metrics["class_weight"] == "balanced"
    assert metrics["recommendation"] in {"majority", "logistic"}
