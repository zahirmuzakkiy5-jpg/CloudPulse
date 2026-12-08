
# CloudPulse

Platform monitoring server Debian menggunakan Python, Prometheus, Grafana, dan Docker.

## Arsitektur

Debian Server -> Python Agent -> Prometheus -> Grafana

## Metrics

Agent mengumpulkan:

- CPU usage
- Memory usage
- Disk usage
- Server uptime
- Network traffic

## Menjalankan proyek

docker-compose up -d --build

Cek container:

docker-compose ps

Hentikan service:

docker-compose down

## Endpoint

- Agent metrics: port 8000
- Prometheus: port 9090
- Grafana: port 3000

## Dashboard

Dashboard Grafana berisi:

- CPU Usage
- Memory Usage
- Disk Usage
- Server Uptime
- Network Traffic

## Status

- [x] Debian dan SSH
- [x] Python virtual environment
- [x] Monitoring agent
- [x] CPU, RAM, disk, uptime, dan network metrics
- [x] Docker
- [x] Prometheus
- [x] Grafana
- [x] Dashboard monitoring
- [ ] Alert rules
- [ ] FastAPI backend
- [ ] Automated tests
- [ ] CI/CD

## Keamanan

Jangan commit password, token, private key, atau alamat IP sensitif.

File environment asli disimpan di docs/environment.txt dan tidak dimasukkan ke repository public.

EOF

