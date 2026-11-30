# 🛡️ CyberPulse AI

[![Offline dashboard checks](https://github.com/nlmehmet/cyperpulse/actions/workflows/offline-validation.yml/badge.svg?branch=main)](https://github.com/nlmehmet/cyperpulse/actions/workflows/offline-validation.yml)

[Verified development CI](https://github.com/nlmehmet/cyperpulse/actions/runs/46382932861) · Current main status is shown by the badge.

> Educational defensive threat-intelligence dashboard with ML anomaly scoring. Offline validation passed; live feeds and external AI calls remain unverified.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![ML](https://img.shields.io/badge/ML-Isolation%20Forest-orange)


## 🎯 Proje Hakkında

CyberPulse AI, gerçek zamanlı siber tehdit verilerini toplayıp makine öğrenmesi ile analiz eden ve sonuçları web dashboard üzerinden sunan bir tehdit istihbarat sistemidir.

## ⚡ Özellikler

- 🔍 **Gerçek Zamanlı Tehdit Tarama** — Feodo Tracker ve URLhaus'dan canlı botnet/malware verisi
- 🧠 **ML Anomali Tespiti** — Isolation Forest ile olağandışı kayıtları işaretleme (tek başına tehdit doğrulaması değildir)
- 📊 **Risk Skorlama** — Her IP için 0-100 arası dinamik risk skoru
- 🤖 **AI Asistan** — Gemini 2.0 ile tehditler hakkında doğal dil sorgusu
- 📄 **Otomatik Rapor** — Tek tıkla profesyonel tehdit raporu üretimi
- 📈 **Analitik Dashboard** — Tehdit trendi ve dağılım grafikleri

## 🏗️ Mimari
Ham Veri (API)
↓
EDA & Temizleme (Pandas)
↓
Isolation Forest (Scikit-learn)
↓
Risk Skorlama
↓
Web Dashboard (Flask + Chart.js)
↓
AI Analizi (Gemini 2.0)

## 🛠️ Teknolojiler

| Katman | Teknoloji |
|--------|-----------|
| Backend | Python, Flask |
| Veri Analizi | Pandas, NumPy |
| Makine Öğrenmesi | Scikit-learn (Isolation Forest) |
| AI | Google Gemini 2.0 |
| Frontend | HTML, CSS, Chart.js |
| Veritabanı | SQLite |
| Veri Kaynakları | Feodo Tracker, URLhaus |

## 🚀 Kurulum

```bash
# Repoyu klonla
git clone https://github.com/nlmehmet/cyperpulse.git
cd cyperpulse

# Bağımlılıkları yükle
pip install -r requirements.txt

# .env dosyası oluştur
echo "GEMINI_API_KEY=your_key_here" > .env

# Çalıştır
python app.py
```

Tarayıcıda `http://localhost:5000` adresini aç.

## 📊 Model Yapılandırması

- **Algoritma:** Isolation Forest
- **Contamination:** %10
- **Özellikler:** is_active, is_botnet, is_url_threat, source_score, ip_first_octet
- **Sliding Window:** Son 1000 kayıt

## Çevrimdışı doğrulama

`python -m unittest discover -s tests -v` — [6 offline checks](https://github.com/nlmehmet/cyperpulse/actions/runs/46382932861) covered incomplete records, invalid requests and unavailable AI. Gemini is optional and configured via environment variables; do not commit credentials.

## 📸 Ekran Görüntüsü

> ![Dashboard](Screenshot%202026-04-22%20150250.jpg)

## 👤 Geliştirici

**Mehmet Onal** — Bursa Uludağ Üniversitesi

## Doğrulama sınırları

Contamination oranı bir model ayarıdır; doğruluk, precision veya recall ölçümü değildir. `test.py` canlı veri kullanan bir deneme betiğidir; bağımsız otomatik test paketi değildir. API anahtarlarını Git'e eklemeyin. Üretim güvenliği ve bağımsız model değerlendirmesi henüz bu belgeyle doğrulanmış değildir.
