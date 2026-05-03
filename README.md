# Bale-Bulk-Message-Bot

Internal admin platform scaffold for managing multiple Bale bots, importing recipients, creating campaigns, and orchestrating compliant message delivery.

## Current Status

This repository now contains the first implementation slice:

- FastAPI backend scaffold with versioned API routing
- SQLAlchemy domain models for tenants, bots, contacts, imports, campaigns, logs, and audit trails
- Celery worker wiring for imports, campaigns, messaging, webhooks, and metrics
- Bale provider boundaries for Bot API and Safir
- Next.js admin shell for operators
- Docker Compose setup with PostgreSQL, Redis, backend, worker, frontend, and Nginx

The code is intentionally scaffold-first. Core workflows are shaped and routed, but most business logic is still pending implementation.

## Bale Constraints Built Into The Scaffold

- Bale Bot API messaging is modeled as chat-id-first, not phone-number-first.
- Contacts store both `bale_chat_id` and `phone_number` because they serve different provider paths.
- `bale_bot_api` and `bale_safir` are treated as separate send providers.
- Safir is included as a provider boundary, but it should not be enabled for production use until business access, consent requirements, and allowed use cases are validated.

## Repository Layout

```text
backend/
	app/
		api/v1/
		core/
		db/
		models/
		providers/bale/
		schemas/
		services/
		tasks/
		workers/
	tests/
frontend/
	src/app/
	src/components/
	src/features/
infra/nginx/
docker-compose.yml
```

## Quick Start

1. Copy `.env.example` to `.env` and replace secrets.
2. Start the stack:

	 ```bash
	 docker compose up --build
	 ```

3. Access services:

- Admin UI: `http://localhost`
- Backend API: `http://localhost/api/v1`
- FastAPI docs: `http://localhost/docs`
- Health check: `http://localhost/healthz`

## Implemented API Surface

The current backend includes initial route stubs for:

- `GET /api/v1/health`
- `GET/POST /api/v1/bots`
- `POST /api/v1/bots/{bot_id}/verify-token`
- `POST /api/v1/bots/{bot_id}/set-webhook`
- `POST /api/v1/imports`
- `GET /api/v1/imports/{import_id}`
- `GET /api/v1/imports/{import_id}/preview`
- `GET/POST /api/v1/campaigns`
- `POST /api/v1/campaigns/{campaign_id}/launch`
- `POST /api/v1/webhooks/bale/{bot_id}/{webhook_secret}`

## Next Implementation Steps

1. Add Alembic migrations and persistence services for the existing models.
2. Implement bot credential encryption and Bale token verification flows.
3. Build the import pipeline: upload storage, column mapping, row validation, and dedupe.
4. Implement campaign recipient generation, idempotency keys, and rate-limited Celery dispatch.
5. Persist webhook events and build per-bot update processing.
6. Add admin authentication and RBAC.

## Validation Performed

- Python backend package compiles successfully with `python -m compileall app tests`
- VS Code diagnostics report no backend or frontend errors
- `docker compose config` renders successfully

## Important Production Notes

- Bale webhooks should be exposed on supported Bale ports, typically `443` or `88`, through TLS termination on the VPS or reverse proxy.
- Replace placeholder secrets before running outside local development.
- Validate Bale Safir access and policy constraints before using phone-number-based sends.
