"""Latih klasifikasi situs judi online (Random Forest) dari fitur domain + HTML."""
import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score, confusion_matrix
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["domain_length", "num_digits", "num_hyphens", "num_subdomains", "gambling_kw_count", "kw_in_name",
            "risky_tld", "has_digit_suffix", "keyword_ratio", "page_gambling_terms", "has_deposit_cta",
            "has_whatsapp_link", "keyword_density_pct", "has_login_register"]


def train(seed=42, test_size=0.2):
    df = pd.read_csv(ROOT / "data/domain_features.csv")
    Xtr, Xte, ytr, yte = train_test_split(df[FEATURES], df["label"], test_size=test_size, random_state=seed, stratify=df["label"])
    clf = RandomForestClassifier(n_estimators=300, max_depth=12, random_state=seed, class_weight="balanced", n_jobs=-1)
    clf.fit(Xtr, ytr)
    pred = clf.predict(Xte); proba = clf.predict_proba(Xte)[:, 1]
    metrics = {"accuracy": round(float(accuracy_score(yte, pred)), 4),
               "precision": round(float(precision_score(yte, pred)), 4), "recall": round(float(recall_score(yte, pred)), 4),
               "f1": round(float(f1_score(yte, pred)), 4), "roc_auc": round(float(roc_auc_score(yte, proba)), 4),
               "confusion_matrix": confusion_matrix(yte, pred).tolist(),
               "feature_importance": dict(sorted(zip(FEATURES, clf.feature_importances_.round(4).tolist()), key=lambda t: -t[1])),
               "n": int(len(df))}
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump({"model": clf, "features": FEATURES}, ROOT / "models/judi_classifier.joblib")
    (ROOT / "models/metrics.json").write_text(json.dumps(metrics, indent=2))
    return clf, metrics


if __name__ == "__main__":
    clf, metrics = train()
    print("metrik:", {k: v for k, v in metrics.items() if k != "feature_importance"})
    print("fitur terpenting:", list(metrics["feature_importance"].items())[:5])
