# HealthCart — Healthcare E-Commerce Application

> React 18 · FastAPI (Python) · MySQL/AWS RDS · Docker · 3-Tier Architecture

A production-grade healthcare e-commerce platform with medicines, supplements, medical devices and more. Built for DevOps portfolio and interview demonstration.

---

## Architecture

```
Browser
  │
  ▼
Nginx (reverse proxy — port 80)
  ├── /api/*   → FastAPI backend (port 8000)
  └── /*       → React frontend (nginx:alpine, port 80)
                         │
                    AWS RDS MySQL 8.0
                    (or local MySQL container)
```

---

## Features

| Feature | Customer | Admin |
|---|---|---|
| Browse products by category | ✓ | ✓ |
| Search medicines, vitamins | ✓ | ✓ |
| Product detail with dosage info | ✓ | ✓ |
| Add to cart, update quantity | ✓ | ✓ |
| Checkout with address + payment | ✓ | ✓ |
| View order history | ✓ | ✓ |
| Edit profile | ✓ | ✓ |
| Admin dashboard (revenue, stats) | — | ✓ |
| Manage all orders + update status | — | ✓ |
| Low stock alerts | — | ✓ |
| Add products (POST /api/products) | — | ✓ |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, React Router 6, TanStack Query, Axios, react-hot-toast |
| Backend | Python 3.12, FastAPI, SQLAlchemy 2.0, Pydantic v2, Uvicorn |
| Auth | JWT (access + refresh tokens), bcrypt password hashing |
| Database | MySQL 8.0 (local Docker) / AWS RDS MySQL 8.0 (production) |
| Proxy | Nginx (reverse proxy + SPA routing) |
| Containers | Docker, Docker Compose |

---

## Quick Start — Local Docker

```bash
# 1. Clone
git clone https://github.com/YOUR_USERNAME/healthcart.git
cd healthcart

# 2. Start everything (one command)
chmod +x start.sh && ./start.sh

# OR manually:
cp .env.example .env
docker-compose up --build -d

# 3. Seed the database
docker exec healthcart_backend python scripts/seed.py

# 4. Open browser
open http://localhost
```

### Demo accounts

| Role | Email | Password |
|---|---|---|
| Admin | admin@healthcart.com | Admin@123 |
| Customer | ravi@example.com | User@1234 |
| Customer | priya@example.com | User@1234 |

---

## AWS RDS Setup

```bash
# 1. Copy env file and fill in your RDS details
cp .env.rds.example .env.rds
# Edit .env.rds — set RDS_ENDPOINT, RDS_USER, RDS_PASSWORD

# 2. Apply schema to RDS (first time only)
mysql -h YOUR_RDS_ENDPOINT -u admin -p healthcartdb < scripts/schema.sql
# OR let FastAPI auto-create tables on first startup (SQLAlchemy create_all)

# 3. Start with RDS
docker-compose -f docker-compose.rds.yml --env-file .env.rds up --build

# 4. Seed products
docker exec healthcart_backend_prod python scripts/seed.py
```

---

## Project Structure

```
healthcart/
├── backend/                     FastAPI application
│   ├── app/
│   │   ├── main.py              FastAPI entry point, CORS, lifespan
│   │   ├── config.py            Settings (pydantic-settings, env vars)
│   │   ├── database.py          SQLAlchemy engine + session + verify
│   │   ├── api/routes.py        All API endpoints
│   │   ├── models/models.py     SQLAlchemy ORM models
│   │   ├── schemas/schemas.py   Pydantic request/response schemas
│   │   ├── services/            Business logic layer
│   │   │   ├── auth_service.py  JWT, bcrypt, register, login
│   │   │   ├── product_service.py  List, search, create products
│   │   │   ├── cart_service.py  Add, update, remove cart items
│   │   │   └── order_service.py Place orders, admin stats
│   │   └── middleware/auth.py   JWT dependency injection
│   ├── tests/                   Unit tests (pytest)
│   ├── requirements.txt
│   └── Dockerfile               Multi-stage Python build
│
├── frontend/                    React application
│   ├── public/                  index.html, manifest, icons
│   ├── src/
│   │   ├── App.jsx              Routes + auth/cart providers
│   │   ├── index.js             React root
│   │   ├── index.css            Global design system (CSS vars)
│   │   ├── context/             AuthContext, CartContext
│   │   ├── utils/api.js         Axios client + auto JWT refresh
│   │   ├── utils/format.js      Currency, date formatters
│   │   ├── components/
│   │   │   ├── layout/Layout.jsx  Navbar + footer
│   │   │   └── ui/ProductCard.jsx Reusable product card
│   │   └── pages/
│   │       ├── Home.jsx         Landing page
│   │       ├── Products.jsx     Listing with sidebar filters
│   │       ├── ProductDetail.jsx  Single product + add to cart
│   │       ├── Cart.jsx         Cart with quantity controls
│   │       ├── Checkout.jsx     Address + payment + place order
│   │       ├── Orders.jsx       Customer order history
│   │       ├── Profile.jsx      Edit profile
│   │       ├── Login.jsx        Sign in
│   │       ├── Register.jsx     Create account
│   │       ├── AdminDashboard.jsx  Revenue, stats, low stock
│   │       └── AdminOrders.jsx  Manage all orders
│   ├── Dockerfile               Multi-stage: build → nginx:alpine
│   └── nginx-spa.conf           SPA routing for React Router
│
├── nginx/nginx.conf             Reverse proxy config
├── scripts/seed.py              35 healthcare products across 8 categories
├── docker-compose.yml           Local MySQL stack
├── docker-compose.rds.yml       AWS RDS stack
├── start.sh                     One-command startup
└── .env.example                 Environment variable template
```

---

## API Reference

```
POST   /api/auth/register          Create account
POST   /api/auth/login             Login → JWT tokens
POST   /api/auth/refresh           Refresh access token
GET    /api/auth/me                Current user profile
PUT    /api/auth/me                Update profile

GET    /api/products               List products (filter/search/paginate)
GET    /api/products/{slug}        Single product detail
POST   /api/products               Create product (admin only)

GET    /api/cart                   Get cart with totals
POST   /api/cart                   Add item to cart
PATCH  /api/cart/{id}              Update item quantity
DELETE /api/cart/{id}              Remove item
DELETE /api/cart                   Clear cart

POST   /api/orders                 Place order from cart
GET    /api/orders                 My order history
GET    /api/orders/{id}            Single order detail

GET    /api/admin/dashboard        Stats + revenue + low stock
GET    /api/admin/orders           All orders (admin)
PATCH  /api/admin/orders/{id}/status  Update order status
GET    /api/admin/users            All users (admin)

GET    /health                     Health check
GET    /docs                       Swagger UI
```

---

## Docker Commands

```bash
# Build images only (without starting)
docker-compose build

# Build and start
docker-compose up --build -d

# Watch logs
docker-compose logs -f
docker-compose logs -f backend
docker-compose logs -f frontend

# Shell into containers
docker exec -it healthcart_backend bash
docker exec -it healthcart_db mysql -u healthuser -phealthpassword healthcartdb

# Rebuild single service
docker-compose up --build -d backend

# Stop and remove containers
docker-compose down

# Stop and remove containers + volumes (full reset)
docker-compose down -v

# Check container health
docker ps
docker inspect healthcart_db --format='{{.State.Health.Status}}'
```

---

## Run Tests

```bash
# Inside the backend container
docker exec healthcart_backend pytest tests/ -v

# Or locally (needs venv)
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
```

---

## Push to GitHub

```bash
git init
git add .
git commit -m "feat: HealthCart 3-tier healthcare e-commerce app

- FastAPI backend with JWT auth, cart, orders
- React 18 frontend with 8 pages + admin dashboard
- MySQL/AWS RDS support
- Docker Compose for local + RDS deployments
- 35 genuine healthcare products seeded"

git remote add origin https://github.com/YOUR_USERNAME/healthcart.git
git push -u origin main
```
