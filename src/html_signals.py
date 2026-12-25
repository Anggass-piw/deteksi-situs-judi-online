"""Sinyal HTML halaman untuk mengenali situs judi: istilah, CTA deposit, link WhatsApp/Telegram."""
import re

PAGE_TERMS = ["slot online", "judi online", "situs resmi", "deposit", "withdraw", "minimal deposit", "bonus new member",
              "rtp slot", "gacor", "maxwin", "jackpot", "daftar sekarang", "login", "link alternatif", "scatter hitam"]


def analyze_html(html):
    low = str(html).lower()
    text_only = re.sub(r"<[^>]+>", " ", low)
    terms_found = [t for t in PAGE_TERMS if t in text_only]
    words = re.findall(r"[a-z]+", text_only)
    return {"page_gambling_terms": len(terms_found), "terms_found": terms_found[:8],
            "has_deposit_cta": int(bool(re.search(r"(deposit|daftar|join)\s*(sekarang|disini|di sini)", text_only)) or any(t in text_only for t in ["minimal deposit", "bonus new member"])),
            "has_whatsapp_link": int("wa.me" in low or "api.whatsapp.com" in low or "t.me" in low),
            "keyword_density_pct": round(sum(low.count(t) for t in PAGE_TERMS) / max(len(words), 1) * 100, 2),
            "has_login_register": int("login" in text_only and ("daftar" in text_only or "register" in text_only))}


if __name__ == "__main__":
    html = "<html><body><h1>SLOT GACOR MAXWIN</h1><p>Deposit sekarang, bonus new member 100%!</p><a href='https://wa.me/6281234'>Hubungi kami</a></body></html>"
    print(analyze_html(html))
