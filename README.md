# Cloud Login System

A secure, containerized Flask authentication application demonstrating Linux, Docker, MySQL, Nginx, HTTPS, Jenkins CI/CD, automated testing, monitoring and container security scanning.

This project is developed and tested locally using Windows 10, WSL2 Ubuntu and Docker Desktop. It demonstrates cloud deployment concepts without requiring a paid cloud account.

## 1. Architecture

- Frontend: HTML, CSS, Flask templates
- Backend: Python Flask
- Application server: Gunicorn
- Database: MySQL 8.0
- Containerization: Docker and Docker Compose
- Reverse proxy: Nginx
- HTTPS: TLS 1.2 and TLS 1.3
- CI/CD: Jenkins
- Security scanning: Trivy
- Automated testing: Pytest
- Version control: Git and GitHub
- Monitoring: Custom Bash monitoring script

## 2. Project Structure

```text
cloud-login-system/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
├── requirements-dev.txt
├── tests/
│   └── test_app.py
├── templates/
├── static/
├── scripts/
│   └── monitor.sh
├── .dockerignore
├── .gitignore
└── README.md
```

## 3. Prerequisites

- Windows 10 Pro
- WSL2
- Ubuntu 22.04
- Docker Desktop
- Docker Compose
- Git
- Python 3
- Nginx
- Jenkins

## 4. Environment Configuration

Create a `.env` file in the project root.

Required variable names:

- FLASK_SECRET_KEY
- DB_HOST
- DB_PORT
- DB_USER
- DB_PASSWORD
- DB_NAME
- DB_ROOT_PASSWORD

Never commit `.env` or publish its values.

## 5. Start the Application

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps
```

## 6. Access the Application

- Nginx HTTPS: https://localhost/
- Direct Flask: http://localhost:5000/
- Jenkins: http://localhost:8080/

The local HTTPS certificate is self-signed. Browsers may display a certificate warning because it is not issued by a publicly trusted certificate authority.

HTTP requests are redirected to HTTPS.

## 7. Docker Operations

Stop the application:

```bash
docker compose stop
```

Start it again:

```bash
docker compose start
```

View application logs:

```bash
docker compose logs --tail=100 web
```

View database logs:

```bash
docker compose logs --tail=100 db
```

Monitor resource usage:

```bash
docker stats
```

## 8. Automated Testing

Install development dependencies in a separate virtual environment:

```bash
python3 -m venv /tmp/cloud-login-test-manual
```

```bash
/tmp/cloud-login-test-manual/bin/pip install -r requirements-dev.txt
```

Run tests:

```bash
/tmp/cloud-login-test-manual/bin/python -m pytest -v
```

The application test suite contains seven automated tests.

## 9. Monitoring and Health Checks

Run the monitoring script:

```bash
./scripts/monitor.sh
```

The script checks:

- Docker Compose service status
- MySQL health
- Flask HTTP response
- Nginx HTTP response
- Jenkins HTTP response
- Nginx service status

## 10. Database Backup

Create a logical MySQL backup:

```bash
docker exec cloud-mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysqldump --user=root --single-transaction --routines --triggers "$MYSQL_DATABASE"' > database-backup.sql
```

Store backups securely outside the Git repository.

## 11. Database Recovery

Restore a backup only after verifying its integrity and confirming the target database.

```bash
docker exec -i cloud-mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysql --user=root "$MYSQL_DATABASE"' < database-backup.sql
```

Do not restore over a live database without a verified backup and recovery plan.

## 12. CI/CD Pipeline

The Jenkins pipeline includes:

1. Checkout
2. Verify Project Files
3. Check Docker
4. Automated Tests
5. Build Image
6. Trivy Security Scan
7. Critical Vulnerability Gate
8. Deploy Application

The latest verified Jenkins build completed successfully.

## 13. Security Practices

- Flask runs as a non-root container user.
- Credentials are stored in `.env`.
- `.env` is excluded from Git.
- Session cookies use Secure, HttpOnly and SameSite=Lax settings.
- Security response
