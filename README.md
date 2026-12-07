# Flask Backend (`Flask-CICD-DishaKumawat`)

Python Flask REST API for the Jenkins CI/CD Pipeline college assignment, running on **Port 5000** and managed in production via `systemd` + `gunicorn`.

## Endpoints

| Method | Route | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Returns backend status, version, port, and available endpoints |
| `GET` | `/health` | Returns JSON health status (`"healthy"`) and uptime |
| `GET` | `/api/message` | Returns welcome message consumed by the Express frontend |

## Run Locally (Ubuntu / macOS)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Run Locally (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Run Automated Tests

```bash
pytest -v test_app.py
```

## Verify Locally

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/health
curl http://127.0.0.1:5000/api/message
```
