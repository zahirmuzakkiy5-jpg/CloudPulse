# Installation guide

## Prasyarat

- Debian 12/13 sebagai monitoring target
- Laptop pada jaringan lokal yang sama
- SSH aktif dan akun dengan akses sudo
- Python 3 dan Git
- Docker Engine + Docker Compose plugin di laptop

## Fase 1: verifikasi konektivitas

Dari laptop, pastikan target dapat diakses:

```bash
ssh <user>@<ip-debian>
ping <ip-debian>
```

Jangan masukkan alamat IP internal atau credential ke repository publik.

## Fase 2: menjalankan demo lokal

```bash
git clone https://github.com/<username>/CloudPulse.git
cd CloudPulse
docker compose up -d --build
docker compose ps
```

Uji endpoint metrics:

```bash
curl http://localhost:8000/metrics
```

Buka Prometheus di `http://localhost:9090/targets` dan pastikan job `cloudpulse-agent` berstatus **UP**. Grafana tersedia di `http://localhost:3000`.

## Troubleshooting singkat

- **Target DOWN:** periksa nama service `agent`, port `8000`, dan `docker compose logs agent`.
- **Tidak ada metrik:** tunggu satu interval scraping, lalu cek `curl` dan log Prometheus.
- **Port bentrok:** ubah mapping port di `docker-compose.yml`, bukan port internal container.
- **Kredensial demo:** ganti password Grafana sebelum deployment di luar laptop.
