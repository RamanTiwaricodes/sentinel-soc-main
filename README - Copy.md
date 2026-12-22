# Sentinel SOC V2 — AI-Powered Security Operations Center

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Version](https://img.shields.io/badge/version-2.0.0-0ea5e9)
![License](https://img.shields.io/badge/license-MIT-green)

**Sentinel SOC V2** upgrades the original [Sentinel SOC](https://github.com/baabaalyb/sentinel-soc) detection and correlation pipeline (originally created by Baaba Aly Ba) into a full-stack, role-secured, AI-powered Security Operations Center platform. Every KPI, alert, incident, chart, report, and AI assessment traces back to real SQLite-stored log lines, YAML detection rules, and MITRE ATT&CK techniques.

![Sentinel SOC overview](docs/screenshot-overview.png)

## What's New in V2

- **Enterprise Dark SOC Dashboard:** Responsive navy/black UI with persistent sidebar navigation across 12 modules, SVG timeline & donut charts, slide-over drawers, and confirmation modals — built with zero `innerHTML` and strict CSP.
- **Live Security Monitoring (SSE):** Real-time Server-Sent Events stream with live alert banners, pause/resume controls, filters, and clear `SIM` vs `REAL` origin badges.
- **AI Security Assistant:** Optional Google Gemini integration via `GEMINI_API_KEY` (never exposed to frontend) with an automatic evidence-grounded rule-based fallback. Explains alerts, summarizes incidents, inspects raw events, explains MITRE techniques, and recommends hardening actions.
- **Authentication, RBAC & Hardening:** Scrypt password hashing, session security, per-session CSRF tokens, server-side RBAC (`admin`, `analyst`, `viewer`), rate limiting, audit logging, and CSV formula-injection protection.
- **Threat Intelligence & Response Center:** SQLite IOC database, dynamic IP risk scoring, optional AbuseIPDB/VirusTotal hooks, CSV import/export, lookup history, and guarded simulated IP containment.
- **Incident Management:** Manual incident creation, status workflow (`open`, `acknowledged`, `investigating`, `resolved`, `false_positive`), assignment, investigation/evidence/resolution notes, and timelines.
- **Interactive MITRE ATT&CK Matrix:** Accurate technique descriptions, mitigations, rule counts, alert heatmaps, and related incidents.
- **Enhanced Detection Engine:** All 17 original YAML rules + 1 anomaly detector preserved, plus `SEN-019` (Web Command Injection) and `SEN-020` (Interactive Root Shell via `sudo`) — 20 detections total, with a built-in YAML validator and dry-run tester.
- **Reports & Analytics:** Daily, Weekly, Monthly, Incident, Threat Analysis, Detection Performance, and MITRE Coverage reports with **PDF** (ReportLab) and **CSV** exports.
- **Database V2 & Migrations:** Schema versioning, automatic V1→V2 migration, new indexes, retention cleanup, and `is_simulated` tracking.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env             # Optional: add GEMINI_API_KEY etc.
python run.py demo
```

Open `http://127.0.0.1:5050`.

Default demo credentials (printed to terminal when `SENTINEL_DEMO_MODE=1` — change in production):
- **Admin:** `admin` / `Admin@Sentinel2026!`
- **Analyst:** `analyst` / `Analyst@Sentinel2026!`
- **Viewer:** `viewer` / `Viewer@Sentinel2026!`

## CLI Commands

| Command | Purpose |
|---|---|
| `python run.py demo` | Generate simulated logs (~10k lines + 5 attacks), analyze, run live dashboard |
| `python run.py serve` | Start dashboard on existing SQLite database |
| `python run.py ingest FILES --reset` | Parse and analyze log files |
| `python run.py evaluate` | Evaluate detection recall & precision against ground truth |
| `python run.py bench` | Benchmark single-process throughput |
| `pytest -v` | Run full unit, integration, security & V2 test suite (92 tests) |

## Docker

```bash
docker compose up --build -d
# or
docker build -t sentinel-soc-v2 . && docker run -p 127.0.0.1:5050:5050 --env-file .env sentinel-soc-v2
```

Health check: `GET /healthz`

## Measured Results

`python run.py evaluate` across ~9,975 synthetic lines (including 5 benign look-alikes):

```
Expected detections : 19
Detected            : 19   (recall 1.0)
Unexpected alerts   : 0    (precision 1.0)
```

*(Synthetic evaluation verifies pipeline behavior and guards against regressions; it is not a claim about real-world attack detection rates.)*

## Documentation

- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Architecture & Diagrams](docs/ARCHITECTURE.md)
- [Installation & Deployment](docs/INSTALLATION.md)
- [User Guide](docs/USER_GUIDE.md)
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Security Policy & Hardening](docs/SECURITY.md)
- [Detection Catalog](docs/DETECTIONS.md)
- [Testing](docs/TESTING.md)
- [License & Attribution](docs/LICENSE_AND_ATTRIBUTION.md)

## License & Attribution

MIT License. See [LICENSE](LICENSE).
Original project and copyright: **Copyright (c) 2026 Baaba Aly Ba**.
See [docs/LICENSE_AND_ATTRIBUTION.md](docs/LICENSE_AND_ATTRIBUTION.md) for a full record of V2 enhancements.
