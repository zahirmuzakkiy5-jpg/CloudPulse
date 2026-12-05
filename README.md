# CloudPulse

> Infrastructure monitoring and analytics platform untuk memantau kesehatan server secara otomatis.

[![Status](https://img.shields.io/badge/status-in%20development-0ea5e9)](https://github.com/)
[![License](https://img.shields.io/badge/license-MIT-22c55e)](LICENSE)
[![Stack](https://img.shields.io/badge/stack-Python%20%7C%20Prometheus%20%7C%20Grafana-f97316)](https://prometheus.io/)

CloudPulse adalah proyek portfolio open-source untuk mendemonstrasikan workflow observability end-to-end: mengambil metrik dari server Debian, mengeksposnya untuk Prometheus, menyimpan time-series metrics, lalu memvisualisasikannya di Grafana.

## Nilai portfolio

Proyek ini dirancang sebagai laboratorium infrastruktur berbiaya **Rp0** menggunakan perangkat dan software open-source yang sudah tersedia. Fokusnya bukan sekadar memasang tools, tetapi memahami alur data dan alasan di balik setiap komponen:

- **Target server (Debian):** mesin yang dipantau dan menjalankan monitoring agent.
- **Monitoring agent (Python + psutil):** membaca CPU, RAM, disk, uptime, dan jaringan.
- **Prometheus:** melakukan scraping berkala dan menyimpan metrik time series.
- **Grafana:** menyajikan dashboard untuk analisis kondisi server.
- **FastAPI:** extension point untuk API konfigurasi dan automation pada fase berikutnya.

## Arsitektur

```mermaid
flowchart LR
    A[Debian Monitoring Target\nPython Agent + psutil] -->|/metrics| B[Prometheus\nScrape & store]
    B --> C[Grafana\nDashboard & alerts]
    C --> D[Administrator\nAnalyze & decide]
    E[FastAPI API\nplanned] -.-> B
```

## Quick start

> Quick start ini menjalankan seluruh stack monitoring di satu laptop untuk demo. Dalam topologi nyata, agent dapat dijalankan di Debian target melalui jaringan lokal.

```bash
git clone https://github.com/<username>/CloudPulse.git
cd CloudPulse
docker compose up -d --build
```

Endpoint lokal:

| Service | URL | Keterangan |
|---|---|---|
| Agent metrics | http://localhost:8000/metrics | Metrik Prometheus dari host/container agent |
| Prometheus | http://localhost:9090 | Query dan status scraping |
| Grafana | http://localhost:3000 | Dashboard observability, login `admin` / `admin` |

Hentikan layanan dengan `docker compose down`. Data Prometheus/Grafana disimpan di Docker volumes.

## Struktur repository

```text
CloudPulse/
├── agent/                 # Python exporter untuk metrik host
├── backend/               # API FastAPI (fase berikutnya)
├── prometheus/            # Konfigurasi scraping
├── grafana/dashboards/    # Dashboard provisioning
├── docs/                  # Arsitektur dan panduan instalasi
├── docker-compose.yml
└── README.md
```

## Roadmap

- [x] Menentukan arsitektur dan pembagian komponen
- [x] Membuat agent metrics exporter
- [x] Menyiapkan Prometheus dan Grafana dengan Docker Compose
- [ ] Menambahkan dashboard CPU, RAM, disk, network, dan uptime
- [ ] Menambahkan FastAPI untuk konfigurasi target
- [ ] Menambahkan alert rules dan notifikasi
- [ ] Menambahkan test, CI, backup, dan dokumentasi deployment Debian
- [ ] Eksplorasi integrasi cloud menggunakan free usage/sandbox

## Skill yang didemonstrasikan

Linux administration, SSH, Python, system metrics, Prometheus, Grafana, Docker, REST API design, observability, troubleshooting, dokumentasi teknis, dan Git workflow.

## Catatan keamanan

Jangan commit password, token, private key, atau alamat IP publik yang sensitif. Gunakan `.env` lokal dan secret management untuk deployment nyata. Kredensial Grafana default hanya untuk demo lokal dan wajib diganti.

## License

MIT — lihat [LICENSE](LICENSE).
