# deteksi-situs-judi-online

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Digital%2C%20NLP%20%26%20Keamanan-A855F7?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Deteksi situs judi online: fitur leksikal domain, sinyal HTML (istilah judi, CTA deposit, link WhatsApp/Telegram), classifier Random Forest, dan pemindai domain.

![Preview deteksi-situs-judi-online](assets/preview.png)

## Struktur Proyek

```
deteksi-situs-judi-online/
├── .gitignore
├── requirements.txt
├── data/
│   ├── domain_features.csv
├── src/
│   ├── html_signals.py
│   ├── scanner.py
│   ├── train_classifier.py
│   ├── url_lexical.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/train_classifier.py
python src/scanner.py
```

Model tersimpan di `models/judi_classifier.joblib`, metrik di `models/metrics.json`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
