"""Extra refund experiment. Frozen production rule still lives in decision.choose."""

from __future__ import annotations

from sklearn.linear_model import LogisticRegression

from lakehouse_poc.decision import MODEL_C, THRESHOLD, choose
from lakehouse_poc.model import _matrix, refund_f1, refund_fpr
from lakehouse_poc.spec import feature_rows
from lakehouse_poc.values import as_int


def evaluate_balanced(rows: list[dict[str, object]] | None = None) -> dict[str, object]:
    source = feature_rows() if rows is None else rows
    train = [row for row in source if not bool(row["holdout"])]
    holdout = [row for row in source if bool(row["holdout"])]
    train_y = [as_int(row["refund"]) for row in train]
    holdout_y = [as_int(row["refund"]) for row in holdout]
    majority = 1 if sum(train_y) * 2 >= len(train_y) else 0
    baseline_pred = [majority] * len(holdout_y)
    estimator = LogisticRegression(
        C=MODEL_C,
        solver="lbfgs",
        max_iter=500,
        random_state=0,
        class_weight="balanced",
    )
    estimator.fit(_matrix(train), train_y)
    probabilities = estimator.predict_proba(_matrix(holdout))[:, 1]
    model_pred = [1 if float(score) >= THRESHOLD else 0 for score in probabilities]
    baseline_f1 = refund_f1(holdout_y, baseline_pred)
    model_f1 = refund_f1(holdout_y, model_pred)
    model_fpr = refund_fpr(holdout_y, model_pred)
    return {
        "variant": "logistic_balanced",
        "majority_f1": baseline_f1,
        "logistic_balanced_f1": model_f1,
        "logistic_balanced_fpr": model_fpr,
        "recommendation": choose(model_f1, baseline_f1, model_fpr),
        "class_weight": "balanced",
        "note": "Challenger only. Production still uses the frozen unweighted rule.",
    }
