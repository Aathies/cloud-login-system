cat > Jenkinsfile <<'EOF'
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

        stage('Docker Version') {
            steps {
                sh 'docker --version'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t cloud-login-system:${BUILD_NUMBER} .'
                sh 'docker tag cloud-login-system:${BUILD_NUMBER} cloud-login-system:latest'
            }
        }
    }
}
EOF
