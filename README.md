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

---

## Production Deployment (Coolify on Arvan Cloud / Iran-restricted VPS)

### Server Facts

| Item            | Value                        |
| --------------- | ---------------------------- |
| IP              | `185.231.182.61`             |
| SSH port        | `2222`                       |
| SSH user        | `ubuntu`                     |
| Coolify panel   | `http://185.231.182.61:8000` |
| Coolify account | `admin@example.com`          |

### Why Offline Deployment

Docker Hub, GitHub, and `cdn.coollabs.io` are blocked from this server.
All images must be pre-pulled locally, archived, and uploaded via SCP.

### One-Time Setup (already done)

1. **Fix SSH throttling** — Arvan's default `MaxStartups 10:30:100` drops connections under load.
   Edit `/etc/ssh/sshd_config` on the server:

   ```
   MaxStartups 100:30:200
   ```

   Then `sudo systemctl restart ssh` (must be done from the Arvan web console if SSH is already blocked).

2. **Load Coolify images** — Images were archived locally and uploaded:

   ```powershell
   docker save ghcr.io/coollabs/coolify:latest ... | gzip > coolify-core-images.tar
   scp -P 2222 coolify-core-images.tar ubuntu@185.231.182.61:~
   ```

   On the server: `docker load < ~/coolify-core-images.tar`

3. **Install Coolify** — Uploaded compose/env files and ran:

   ```bash
   docker compose --env-file coolify.env.production -f docker-compose.yml -f docker-compose.prod.yml up -d
   ```

4. **Fix Coolify storage permissions** — Run once after install:
   ```bash
   sudo chown -R 999:999 /data/coolify/ssh /data/coolify/applications \
     /data/coolify/databases /data/coolify/services /data/coolify/backups
   sudo chmod -R 775 /data/coolify/ssh /data/coolify/applications \
     /data/coolify/databases /data/coolify/services /data/coolify/backups
   sudo mkdir -p /data/coolify/ssh/keys
   sudo chown 999:999 /data/coolify/ssh/keys
   sudo chmod 775 /data/coolify/ssh/keys
   ```

### TODO: Complete Coolify Onboarding

> SSH is currently broken again (MaxStartups hit). Fix via Arvan web console first.

1. From **Arvan console**: `sudo systemctl restart ssh`
2. Open `http://185.231.182.61:8000` in browser (do not automate — flooding SSH triggers the MaxStartups ban again).
3. Log in: `admin@example.com` / `CoolifyAdmin!2026`
4. Complete onboarding:
   - Server type: **Remote Server**
   - SSH key: **Generate New Key**
   - Copy the generated public key and append it to `/home/ubuntu/.ssh/authorized_keys` on the server
   - Verify connectivity → finish onboarding

### TODO: Deploy the Bale App Stack in Coolify

After onboarding completes:

1. **Load app images onto server** (images already saved locally):

   ```powershell
   docker save bale-bulk-message-bot-backend:coolify ... | gzip > bale-app-images.tar
   scp -P 2222 bale-app-images.tar ubuntu@185.231.182.61:~
   ```

   On server: `docker load < ~/bale-app-images.tar`

2. **Create a new stack** in Coolify → Docker Compose → paste `docker-compose.yml`.

3. **Set environment variables** in Coolify UI:

   ```
   SECRET_KEY=1OKxowMKHhhKb1lwNwBJ5irk2VqxrbMridcOyIkmEzZJ79eFgftI64NNjLQu0zZNEtmoVRmkvFQQmW3BCfYXpg
   ENCRYPTION_KEY=hJxV-IBxEOZqn8KRzlu7E_SlJ6SWccsrwANiQcx1kN8=
   POSTGRES_PASSWORD=<strong-password>
   ```

4. **Configure Arvan firewall** to allow inbound TCP on ports `80`, `443`, `8000`.

5. Deploy → verify `http://185.231.182.61/healthz` returns `OK`.

### Known Recurring Issues

| Issue                  | Cause                       | Fix                                              |
| ---------------------- | --------------------------- | ------------------------------------------------ |
| SSH `Connection reset` | MaxStartups limit hit       | Arvan console → `sudo systemctl restart ssh`     |
| Coolify panel 504      | sshd restart mid-automation | Avoid automated SSH floods; use browser manually |
| Images unavailable     | docker.io/GitHub blocked    | Pre-pull locally, SCP tar, `docker load`         |
