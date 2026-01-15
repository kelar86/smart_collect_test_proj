
up:
	docker compose up -d --build

migrate:
	docker compose up -d web
	docker compose exec web python manage.py migrate

test:
	docker compose up -d web
	docker compose exec web uv run pytest