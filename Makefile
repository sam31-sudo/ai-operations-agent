.PHONY: help install lint fmt test check up down logs web-install web-lint web-typecheck

help:
	@echo "Common targets:"
	@echo "  install         install Python dev dependencies"
	@echo "  lint            run ruff check"
	@echo "  fmt             run ruff format"
	@echo "  test            run pytest suite"
	@echo "  check           lint + test (mirrors CI Python job)"
	@echo "  up              docker compose up (postgres + api + web)"
	@echo "  down            docker compose down"
	@echo "  logs            tail docker compose logs"
	@echo "  web-install     npm install in nextjs/"
	@echo "  web-lint        next lint"
	@echo "  web-typecheck   tsc --noEmit"

install:
	pip install -r requirements-dev.txt

lint:
	ruff check .

fmt:
	ruff format .

test:
	pytest

check: lint test

up:
	docker compose up --build

down:
	docker compose down

logs:
	docker compose logs -f

web-install:
	cd nextjs && npm install

web-lint:
	cd nextjs && npm run lint

web-typecheck:
	cd nextjs && npm run typecheck
