# Video Games Data Cleaning Pipeline (Dual Testing Setup)

This repository provides an automated, reusable data cleaning pipeline for Video Games dataset processing that can be executed **both outside Airflow (Standalone Python)** and **inside Airflow (Docker Cluster)**.

---

## 1. Testing Outside Airflow (Standalone Python)

Run directly in any Python 3.8+ environment without requiring Airflow:

```bash
python3 test_standalone.py
```

This reads `data/vgsales.csv` and outputs `data/cleaned_vgsales_standalone.csv`.

---

## 2. Testing Inside Airflow (Docker Container)

Spin up a local containerized Airflow 2.8 instance:

```bash
docker-compose -f docker-compose.airflow.yml up -d
```

1. Open **http://localhost:8080** in your browser (Login: `admin` / `admin`).
2. Unpause the `video_games_cleaning_pipeline` DAG.
3. Click **Trigger DAG**.
4. Check output in `./data/cleaned_vgsales_airflow.csv`.
