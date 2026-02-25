# Airflow Starter Project

This repo is now structured as a small, production-friendly Airflow starter (still suitable for local learning).

## What changed

- `dags/` contains DAG code only
- `.gitignore` excludes local virtualenvs, caches, logs, and secrets
- `requirements.txt` contains DAG runtime libraries only (Airflow installed separately with constraints)
- `requirements-dev.txt` adds test/lint tooling
- `docker-compose.yml` provides a reproducible local Airflow + Postgres setup
- `tests/test_dag_imports.py` validates DAG parsing/imports
- `.env.example` documents local environment variables

## Recommended local setup (Python 3.12)

Install Airflow with constraints first:

```bash
pip install "apache-airflow==3.1.6" --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.1.6/constraints-3.12.txt"
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Local Docker run

1. Copy `.env.example` to `.env` and adjust values if needed.
2. Start services:

```bash
docker compose up airflow-init
docker compose up airflow-standalone
```

3. Open `http://localhost:8080`

## Basic validation

```bash
pytest tests/test_dag_imports.py
```

## Notes

- Your existing local virtualenv folders (`wsl_env`, `venv_wsl`) are not deleted automatically, but they are now ignored by Git.
- The included Compose setup is for local development, not a full production deployment.
- For production, use Kubernetes/Helm or a managed Airflow platform with separate scheduler/webserver/workers and externalized secrets.
