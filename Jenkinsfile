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
                    test -f Dockerfile
                    test -f docker-compose.yml
                    echo "Project files verified."
                '''
            }
        }

        stage('Check Docker') {
            steps {
                sh '''
                    docker --version
                    docker compose version
                    docker ps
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
