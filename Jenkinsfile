
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'GitHub source code downloaded.'
            }
        }

        stage('Verify Project Files') {
            steps {
                sh '''
                    test -f app.py
                    test -f requirements.txt
                    test -f requirements-dev.txt
                    test -f Dockerfile
                    test -f docker-compose.yml
                    test -f tests/test_app.py

                    echo "Project files verified."
                '''
            }
        }

        stage('Check Docker') {
            steps {
                sh '''
                    python3 --version
                    pip3 --version
                    docker --version
                    docker compose version
                '''
            }
        }

        stage('Automated Tests') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'flask-secret-key',
                        variable: 'FLASK_SECRET_KEY'
                    )
                ]) {
                    sh '''
                        TEST_VENV="/tmp/cloud-login-test-${BUILD_NUMBER}"

                        python3 -m venv "$TEST_VENV"

                        "$TEST_VENV/bin/python" -m pip install --upgrade pip

                        "$TEST_VENV/bin/pip" install --no-cache-dir -r requirements-dev.txt

                        "$TEST_VENV/bin/python" -m pytest -v
                    '''
                }
            }
        }

        stage('Build Image') {
            steps {
                sh '''
                    cd /opt/cloud-login-system

                    docker compose config -q
                    docker compose build web

                    docker image inspect cloud-login-system-web:latest
                '''
            }
        }

        stage('Trivy Security Scan') {
            steps {
                sh '''
                    docker run --rm \
                      -v /var/run/docker.sock:/var/run/docker.sock \
                      -v trivy-cache:/root/.cache/ \
                      aquasec/trivy:latest image \
                      --scanners vuln \
                      --severity HIGH,CRITICAL \
                      --exit-code 0 \
                      cloud-login-system-web:latest
                '''
            }
        }

        stage('Critical Vulnerability Gate') {
            steps {
                sh '''
                    docker run --rm \
                      -v /var/run/docker.sock:/var/run/docker.sock \
                      -v trivy-cache:/root/.cache/ \
                      aquasec/trivy:latest image \
                      --scanners vuln \
                      --severity CRITICAL \
                      --exit-code 1 \
                      cloud-login-system-web:latest
                '''
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    cd /opt/cloud-login-system

                    docker compose up -d web

                    docker compose ps
                '''
            }
        }
    }
}

