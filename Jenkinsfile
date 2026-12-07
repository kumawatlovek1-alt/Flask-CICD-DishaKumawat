
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'dishakumawat/flask-backend'
        CONTAINER_NAME = 'ci-flask-backend'
        NETWORK_NAME = 'jenkins-cicd-net'
    }

    stages {
        stage('Checkout Source Code') {
            steps {
                echo 'Checking out Flask backend from GitHub...'
                checkout scm
            }
        }

        stage('Install Python Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Automated Tests') {
            steps {
                echo 'Running Flask tests...'
                sh '''
                    .venv/bin/pytest -v test_app.py
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Flask Docker image...'
                sh '''
                    docker build \
                      -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                      -t ${IMAGE_NAME}:latest .
                '''
            }
        }

        stage('Prepare Docker Network') {
            steps {
                sh '''
                    docker network inspect ${NETWORK_NAME} >/dev/null 2>&1 || \
                    docker network create ${NETWORK_NAME}
                '''
            }
        }

        stage('Deploy Flask Container') {
            steps {
                echo 'Deploying Flask application using Docker...'
                sh '''
                    docker rm -f ${CONTAINER_NAME} || true

                    docker run -d \
                      --name ${CONTAINER_NAME} \
                      --network ${NETWORK_NAME} \
                      --network-alias flask-backend \
                      -p 5001:5000 \
                      -e PORT=5000 \
                      -e APP_NAME=flask-backend \
                      -e APP_VERSION=${BUILD_NUMBER} \
                      ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Verify Application Health') {
            steps {
                echo 'Checking Flask health endpoint...'
                sh '''
                    for i in 1 2 3 4 5 6 7 8 9 10; do
                        if docker exec ${CONTAINER_NAME} python -c "import urllib.request; r=urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3); print(r.read().decode())"; then
                            echo "Flask health check passed!"
                            exit 0
                        fi

                        echo "Waiting for Flask application... Attempt $i"
                        sleep 2
                    done

                    echo "ERROR: Flask health check failed!"
                    docker logs ${CONTAINER_NAME}
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Flask CI/CD pipeline completed!'
            echo 'Application URL: http://localhost:5001'
        }

        failure {
            echo 'FAILURE: Flask CI/CD pipeline failed. Check console output.'
        }

        always {
            sh 'rm -rf .venv || true'
            echo 'Pipeline cleanup completed.'
        }
    }
}
