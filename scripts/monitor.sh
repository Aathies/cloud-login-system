
#!/bin/bash

echo "======================================"
echo " CLOUD LOGIN SYSTEM - HEALTH MONITOR"
echo "======================================"

echo
echo "[1] DOCKER SERVICES"
docker compose ps

echo
echo "[2] MYSQL STATUS"
if docker inspect cloud-mysql --format '{{.State.Health.Status}}' 2>/dev/null | grep -q healthy; then
    echo "MYSQL: HEALTHY"
else
    echo "MYSQL: NOT HEALTHY"
fi

echo
echo "[3] FLASK APPLICATION"
FLASK_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/login)
echo "FLASK HTTP STATUS: $FLASK_STATUS"

echo
echo "[4] NGINX REVERSE PROXY"
NGINX_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost/login)
echo "NGINX HTTP STATUS: $NGINX_STATUS"

echo
echo "[5] JENKINS"
JENKINS_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8080/)
echo "JENKINS HTTP STATUS: $JENKINS_STATUS"

echo
echo "[6] NGINX SERVICE"
sudo service nginx status

echo
echo "======================================"
echo " MONITORING CHECK FINISHED"
echo "======================================"
