# Flask Backend – Jenkins CI/CD

Python Flask REST API deployed using Jenkins and Docker.

## Application Details

- Repository: Flask-CICD-DishaKumawat
- Host Port: 5001
- Container Port: 5000
- Docker Image: dishakumawat/flask-backend
- Docker Container: ci-flask-backend
- Docker Network: jenkins-cicd-net

## Endpoints

| Method | Route | Description |
|---|---|---|
| GET | `/` | Returns backend application status |
| GET | `/health` | Returns application health status |
| GET | `/api/message` | Returns welcome message for Express frontend |

## Run Locally

```bash
python -m venv venv
pip install -r requirements.txt
python app.py
```

## Run Automated Tests

```bash
pytest -v test_app.py
```

Automated test result: 3 passed, 0 failed.

## Docker Deployment

The Jenkins pipeline builds the Flask Docker image and deploys the container.

- Docker image: `dishakumawat/flask-backend:latest`
- Container name: `ci-flask-backend`
- Container port: `5000`
- Host port: `5001`

## Jenkins CI/CD Stages

1. Checkout source code from GitHub
2. Install Python dependencies
3. Run automated tests
4. Build Docker image
5. Prepare Docker network
6. Deploy Flask container
7. Verify application health

## Verification

Application: http://localhost:5001/

Health check: http://localhost:5001/health

API message: http://localhost:5001/api/message

## Deployment Environment

The application was deployed locally using Jenkins, Docker Desktop and Windows. AWS EC2 deployment is not included in the completed setup.