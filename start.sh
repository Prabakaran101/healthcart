#!/bin/bash
# ─────────────────────────────────────────────
# HealthCart Quick Start
# Usage: chmod +x start.sh && ./start.sh
# ─────────────────────────────────────────────
set -e
GREEN='\033[0;32m'; BLUE='\033[0;34m'; YELLOW='\033[1;33m'; NC='\033[0m'
ok()   { echo -e "${GREEN}  ✓ $1${NC}"; }
info() { echo -e "${BLUE}  → $1${NC}"; }
warn() { echo -e "${YELLOW}  ! $1${NC}"; }

echo -e "${BLUE}══════════════════════════════════════════${NC}"
echo -e "${BLUE}  HealthCart — Starting up                ${NC}"
echo -e "${BLUE}══════════════════════════════════════════${NC}"

# Create .env if missing
if [ ! -f .env ]; then
  cp .env.example .env
  warn ".env created from .env.example — defaults are fine for local dev"
fi

info "Building and starting all containers..."
docker-compose up --build -d

info "Waiting for MySQL to be healthy (up to 60s)..."
for i in $(seq 1 12); do
  STATUS=$(docker inspect healthcart_db --format='{{.State.Health.Status}}' 2>/dev/null || echo "")
  if [ "$STATUS" = "healthy" ]; then
    ok "MySQL is healthy"
    break
  fi
  echo "    Waiting... ($((i*5))s)"
  sleep 5
done

info "Seeding database with healthcare products..."
docker exec healthcart_backend python ../scripts/seed.py 2>/dev/null || \
  docker exec healthcart_backend python scripts/seed.py 2>/dev/null || \
  warn "Seed may have already run, or run manually: docker exec healthcart_backend python scripts/seed.py"

echo ""
echo -e "${GREEN}══════════════════════════════════════════${NC}"
echo -e "${GREEN}  HealthCart is running!                  ${NC}"
echo -e "${GREEN}══════════════════════════════════════════${NC}"
echo ""
echo "  🌐 App:       http://localhost"
echo "  📡 API docs:  http://localhost/docs"
echo "  🗄️  API direct: http://localhost:8000"
echo ""
echo "  Demo accounts:"
echo "  Admin:    admin@healthcart.com  / Admin@123"
echo "  Customer: ravi@example.com      / User@1234"
echo ""
echo "  Useful commands:"
echo "  docker-compose logs -f backend    # backend logs"
echo "  docker-compose logs -f frontend   # frontend logs"
echo "  docker-compose down               # stop everything"
