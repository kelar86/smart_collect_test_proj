# Smart Collect Project

Django + Celery project with RabbitMQ and PostgreSQL.

---

## Requirements

- Docker & Docker Compose  
- Python 3.12+  
- uv (package manager)

---

## Setup

```bash
make up
```

Creates all the stuff

You can check all with

```bash
docker compose ps

NAME            IMAGE                       COMMAND                  SERVICE    CREATED          STATUS          PORTS
celery_worker   smart_collect_proj-worker   "uv run python -m ce…"   worker     24 minutes ago   Up 24 minutes   8000/tcp
django_web      smart_collect_proj-web      "sh -c 'uv run pytho…"   web        24 minutes ago   Up 24 minutes   0.0.0.0:8000->8000/tcp
postgres        postgres:16                 "docker-entrypoint.s…"   postgres   26 minutes ago   Up 24 minutes   0.0.0.0:5432->5432/tcp
rabbitmq        rabbitmq:3.13-management    "docker-entrypoint.s…"   rabbitmq   26 minutes ago   Up 24 minutes   4369/tcp, 5671/tcp, 0.0.0.0:5672->5672/tcp, 15671/tcp, 15691-15692/tcp, 25672/tcp, 0.0.0.0:15672->15672/tcp
```

## Migrations

```bash
make migrate
```

## Run tests

```bash
make tests
```

---


## Notes if you run locally

- All local commands use `uv` package manager.  
- Docker Compose is used for containerized services (web, worker, RabbitMQ, PostgreSQL).  
- Management commands (like `create_dlx_dlq`) should be run manually before starting services if needed.



## Design decisions:

In real production, I prefer to send events directly to RabbitMQ or Kafka.
I use separate worker consumers instead of Celery to get better control over retries and scaling.
That's why `create_dlx_dlq` command needed, because Celery ack immediately and loosing messages on crush.

I decide to realize 'soft delete' solution, to hide entities without real deleting.



## Production setup (conceptual)

In a production environment the application would typically be deployed as:

- Django served via Gunicorn (WSGI application server)

- Nginx as a reverse proxy:

    - handles HTTP/HTTPS

    - serves static files

    - proxies requests to Gunicorn

- Celery workers running as separate processes

- RabbitMQ as a message broker

- PostgreSQL as the main database

All components are containerized and can be orchestrated via:

- Docker Compose (simple environments),

- or Kubernetes / cloud container platforms (production).

Provided sample of CI file (example-ci.yml). Env variables should be provided with bash scripts + helm with kubectl commands.