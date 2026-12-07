pipeline {
    agent any

    environment {
        APP_DIR      = '/var/www/flask-backend'
        VENV_DIR     = '/var/www/flask-backend/venv'
        SERVICE_NAME = 'flask-backend'
        HEALTH_URL   = 'http://127.0.0.1:5000/health'
    }

    stages {
        stage('Checkout Source Code') {
            steps {
                echo 'Checking out Flask backend source code from GitHub...'
                checkout scm
            }
        }

        stage('Install Python Dependencies') {
            steps {
                echo 'Setting up Python virtual environment and installing dependencies...'
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Automated Tests') {
            steps {
                echo 'Running pytest automated test suite...'
                sh '''
                    .venv/bin/pytest -v test_app.py
                '''
            }
        }

        stage('Deploy Application') {
            steps {
                echo "Deploying Flask application to ${APP_DIR}..."
                sh '''
                    mkdir -p ${APP_DIR}
                    cp app.py requirements.txt test_app.py ${APP_DIR}/
                    if [ ! -d "${VENV_DIR}" ]; then
                        python3 -m venv ${VENV_DIR}
                    fi
                    ${VENV_DIR}/bin/pip install --upgrade pip
                    ${VENV_DIR}/bin/pip install -r ${APP_DIR}/requirements.txt
                '''
            }
        }

        stage('Restart Flask Service') {
            steps {
                echo "Restarting systemd service: ${SERVICE_NAME}..."
                sh '''
                    sudo /bin/systemctl restart ${SERVICE_NAME}
                    sudo /bin/systemctl is-active --quiet ${SERVICE_NAME}
                '''
            }
        }

        stage('Verify Health') {
            steps {
                echo "Verifying Flask health endpoint at ${HEALTH_URL}..."
                sh '''
                    for i in 1 2 3 4 5; do
                        if curl -fsS ${HEALTH_URL} | grep -q '"healthy"'; then
                            echo "Health check passed on attempt $i!"
                            curl -s ${HEALTH_URL}
                            exit 0
                        fi
                        echo "Waiting for Flask service to become ready (attempt $i)..."
                        sleep 2
                    done
                    echo "ERROR: Flask health check failed after 5 attempts."
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Flask Backend pipeline completed and deployed cleanly!'
        }
        failure {
            echo 'FAILURE: Flask Backend pipeline failed. Check console output above for details.'
        }
        always {
            echo 'Cleaning up workspace temporary virtual environment...'
            sh 'rm -rf .venv'
        }
    }
}
