"""Ekstraksi fitur leksikal URL/domain untuk deteksi situs judi online."""
import re
from urllib.parse import urlparse

GAMBLING_KEYWORDS = ["slot", "gacor", "togel", "judi", "casino", "poker", "jackpot", "maxwin", "scatter", "rtp",
                     "bandar", "taruhan", "toto", "sbobet", "deposit", "withdraw", "spin", "freebet", "parlay", "betting"]
RISKY_TLDS = {"xyz", "top", "vip", "club", "online", "site", "bet", "win", "bid", "click", "shop", "live", "pro", "pw", "cc", "icu", "buzz"}
SAFE_TLDS = {"go.id", "ac.id", "co.id", "or.id", "id", "com", "net", "org", "edu", "gov"}


def registrable_parts(domain):
    host = re.sub(r"^https?://", "", str(domain).strip().lower()).split("/")[0].split(":")[0]
    parts = host.split(".")
    if len(parts) >= 3 and ".".join(parts[-2:]) in {"co.id", "go.id", "ac.id", "or.id", "web.id", "my.id", "biz.id", "sch.id"}:
        tld, name, sub = ".".join(parts[-2:]), parts[-3], parts[:-3]
    else:
        tld, name, sub = parts[-1], parts[-2], parts[:-2]
    return host, name, tld, sub


def extract_url_features(domain):
    host, name, tld, sub = registrable_parts(domain)
    tokens = re.findall(r"[a-z]+", name)
    kw = sum(1 for k in GAMBLING_KEYWORDS if k in host)
    digits = sum(c.isdigit() for c in host)
    hyphens = host.count("-")
    return {"domain": host, "tld": tld, "domain_length": len(host), "num_digits": digits, "num_hyphens": hyphens,
            "num_subdomains": len(sub), "gambling_kw_count": kw, "kw_in_name": int(any(k in name for k in GAMBLING_KEYWORDS)),
            "risky_tld": int(tld in RISKY_TLDS), "has_digit_suffix": int(bool(re.search(r"\d{2,}$", name))),
            "keyword_ratio": round(kw / max(len(tokens), 1), 2)}


if __name__ == "__main__":
    for d in ["slot-gacor88.xyz", "kemdikbud.go.id", "maxwin77-jackpot.vip", "kompas.com"]:
        print(extract_url_features(d))
