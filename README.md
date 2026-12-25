# deteksi-situs-judi-online

Deteksi situs judi online: fitur leksikal domain, sinyal HTML (istilah judi, CTA deposit, link WhatsApp/Telegram), classifier Random Forest, dan pemindai domain.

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
