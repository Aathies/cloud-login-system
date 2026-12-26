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
                sh '''
                    TEST_VENV="/tmp/cloud-login-test-${BUILD_NUMBER}"

                    python3 -m venv "$TEST_VENV"

                    "$TEST_VENV/bin/python" -m pip install --upgrade pip

                    "$TEST_VENV/bin/pip" install --no-cache-dir -r requirements-dev.txt

                    "$TEST_VENV/bin/python" -m pytest -v
                '''
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    cd /opt/cloud-login-system

                    docker compose config -q

                    docker compose up -d --build web

                    docker compose ps
                '''
            }
        }
    }
}
