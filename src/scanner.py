"""Pemindai risiko situs judi online: gabungan fitur URL dan sinyal HTML."""
import sys
from pathlib import Path
import joblib
from url_lexical import extract_url_features, GAMBLING_KEYWORDS
from html_signals import analyze_html

ROOT = Path(__file__).resolve().parents[1]
_BUNDLE = None


def load_bundle(path=ROOT / "models/judi_classifier.joblib"):
    global _BUNDLE
    if _BUNDLE is None:
        _BUNDLE = joblib.load(path)
    return _BUNDLE


def scan_domain(domain, html=None, bundle=None):
    bundle = bundle or load_bundle()
    feats = extract_url_features(domain)
    if html:
        sig = analyze_html(html)
    else:
        sig = {"page_gambling_terms": 0, "has_deposit_cta": 0, "has_whatsapp_link": 0, "keyword_density_pct": 0.0, "has_login_register": 0}
    row = {**feats, **{k: sig[k] for k in ["page_gambling_terms", "has_deposit_cta", "has_whatsapp_link", "keyword_density_pct", "has_login_register"]}}
    X = [[row[f] for f in bundle["features"]]]
    proba = float(bundle["model"].predict_proba(X)[0][1])
    # skor heuristik transparan sebagai pembanding
    heuristic = 0.0
    heuristic += 20 * min(feats["gambling_kw_count"], 3)
    heuristic += 10 * feats["risky_tld"] + 6 * feats["has_digit_suffix"] + 3 * min(feats["num_hyphens"], 3)
    heuristic += 9 * min(sig["page_gambling_terms"], 4) + 8 * sig["has_deposit_cta"] + 5 * sig["has_whatsapp_link"] + 5 * sig["has_login_register"]
    heuristic = min(heuristic, 100.0)
    label = "JUDI" if proba >= 0.5 else "BUKAN JUDI"
    return {"domain": feats["domain"], "label": label, "prob_judi": round(proba, 4), "skor_heuristik": round(heuristic, 1),
            "rekomendasi": "blokir" if proba >= 0.5 or heuristic >= 50 else "perlu tinjauan" if heuristic >= 25 else "aman",
            "tld": feats["tld"], "fitur_url": feats, "sinyal_html": sig}


if __name__ == "__main__":
    samples = [("slot-gacor-maxwin88.xyz", "<html><body>SLOT GACOR! Minimal deposit Rp10.000, bonus new member 100%. Daftar sekarang! <a href='https://wa.me/62812'>WA</a></body></html>"),
               ("kemdikbud.go.id", "<html><body>Portal resmi Kementerian Pendidikan. Berita, layanan, dan data pendidikan.</body></html>"),
               ("togel-online-terpercaya.vip", None),
               ("tokopedia.com", "<html><body>Belanja online kebutuhan harian, elektronik, dan fashion.</body></html>"),
               ("rtp-slot-jackpot77.icu", None)]
    for domain, html in samples:
        r = scan_domain(domain, html)
        print(f"{r['domain']:32s} -> {r['label']:10s} p={r['prob_judi']:.3f} heuristik={r['skor_heuristik']:5.1f} ({r['rekomendasi']})")
