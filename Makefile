.PHONY: help up down build logs seed test clean rds-up

help:
	@echo ""
	@echo "  HealthCart — commands"
	@echo "  ─────────────────────────────────"
	@echo "  make up        Build and start all containers"
	@echo "  make down      Stop containers"
	@echo "  make build     Rebuild images (no cache)"
	@echo "  make logs      Tail all logs"
	@echo "  make seed      Seed DB with healthcare products"
	@echo "  make test      Run backend unit tests"
	@echo "  make clean     Remove containers + volumes"
	@echo "  make rds-up    Start with AWS RDS (.env.rds required)"
	@echo ""

up:
	cp -n .env.example .env 2>/dev/null || true
	docker-compose up --build -d
	@echo ""
	@echo "  HealthCart running at http://localhost"
	@echo "  API docs:  http://localhost/docs"
	@echo "  Admin:     admin@healthcart.com / Admin@123"
	@echo "  Customer:  ravi@example.com     / User@1234"
	@echo ""

down:
	docker-compose down

build:
	docker-compose build --no-cache

logs:
	docker-compose logs -f

seed:
	docker exec healthcart_backend python scripts/seed.py

test:
	docker exec healthcart_backend pytest tests/ -v

clean:
	docker-compose down -v --rmi local

rds-up:
	@test -f .env.rds || (echo "ERROR: .env.rds not found. Copy .env.rds.example and fill it in."; exit 1)
	docker-compose -f docker-compose.rds.yml --env-file .env.rds up --build -d
