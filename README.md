
# Cloud Login System

A containerized Flask authentication application with MySQL, Docker Compose, Nginx reverse proxy, Jenkins CI/CD and Trivy security scanning.

## Architecture

- Frontend: HTML, CSS, Flask templates
- Backend: Python Flask
- Application server: Gunicorn
- Database: MySQL 8.0
- Containerization: Docker and Docker Compose
- Reverse proxy: Nginx
- CI/CD: Jenkins
- Security scanning: Trivy
- Automated testing: Pytest

## Project Structure

```text
cloud-login-system/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
├── requirements-dev.txt
├── tests/
├── templates/
├── static/
├── .env
└── README.md
```

## Prerequisites

- Windows 10 with WSL2
- Ubuntu 22.04
- Docker Desktop
- Docker Compose
- Git
- Nginx

## Environment Configuration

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

## Start the Application

```bash
docker compose up -d --build
```

Check services:

```bash
docker compose ps
```

## Access the Application

- Nginx: http://localhost/
- Flask: http://localhost:5000/
- Jenkins: http://localhost:8080/

## Stop the Application

```bash
docker compose stop
```

Start again:

```bash
docker compose start
```

## View Logs

```bash
docker compose logs --tail=100 web
docker compose logs --tail=100 db
```

## Monitor Containers

```bash
docker stats
```

## Run Automated Tests

```bash
pytest -q
```

## Database Backup

Create a logical MySQL backup:

```bash
docker exec cloud-mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysqldump --user=root --single-transaction --routines --triggers "$MYSQL_DATABASE"' > database-backup.sql
```

Store backups securely outside the Git repository.

## Database Recovery

Restore a backup only after verifying its integrity and confirming the target database.

```bash
docker exec -i cloud-mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysql --user=root "$MYSQL_DATABASE"' < database-backup.sql
```

Do not restore over a live database without a verified backup and recovery plan.

## CI/CD Pipeline

Jenkins pipeline stages:

1. Checkout
2. Verify Project Files
3. Check Docker
4. Automated Tests
5. Build Image
6. Trivy Security Scan
7. Critical Vulnerability Gate
8. Deploy Application

## Security Practices

- Flask runs as a non-root container user.
- Credentials are stored in `.env`.
- `.env` is excluded from Git.
- MySQL data uses a persistent Docker volume.
- Docker resource limits are configured.
- Trivy scans container images.
- Critical vulnerabilities block deployment.

## Important Persistent Volumes

- `cloud-mysql-data`
- `jenkins-data`

Do not delete or prune these volumes without a verified migration and backup plan.

## Project Status

Production-readiness learning project with containerization, automated testing, CI/CD, security scanning, persistent storage, backup procedures and operational documentation.
