.PHONY: dev-backend dev-frontend dev install-backend install-frontend lint test

# Development
dev-backend:
	cd backend && uvicorn app.main:app --reload --port 8000

dev-frontend:
	cd frontend && npm run dev

dev:
	make -j2 dev-backend dev-frontend

# Install
install-backend:
	cd backend && pip install -r requirements.txt

install-frontend:
	cd frontend && npm install

install: install-backend install-frontend

# Docker
docker-up:
	docker compose up -d

docker-down:
	docker compose down

# Quality
lint:
	cd backend && ruff check . && mypy app/

test:
	cd backend && pytest -v
