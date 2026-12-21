# Fireworks Domain Health Check

A tiny, dependency-free health checker for the Fireworks domains.

## What it checks

For each domain it reports:

- **STATUS** – whether the site responds without a 5xx error
- **HTTP** – the HTTP status code
- **LATENCY** – response time in milliseconds
- **TLS** – whether the certificate is valid and has more than 14 days left
- **DAYS_LEFT** – days until the TLS certificate expires

Domains checked:

`fireworks.ai`, `api.fireworks.ai`, `app.fireworks.ai`, `docs.fireworks.ai`, `nexus.fireworks.ai`, `status.fireworks.ai`, `trust.fireworks.ai`

## Usage

Requires Python 3.8+ and stdlib only.

```bash
python3 fireworks_health_check.py
```

Example output:

```
DOMAIN                STATUS  HTTP   LATENCY   TLS   DAYS_LEFT
fireworks.ai          UP      200    354ms     OK    80
api.fireworks.ai      UP      404    112ms     OK    70
app.fireworks.ai      UP      307    133ms     OK    67
docs.fireworks.ai     UP      200    175ms     OK    31
nexus.fireworks.ai    UP      200    249ms     OK    37
status.fireworks.ai   UP      200    666ms     OK    72
trust.fireworks.ai    UP      200    203ms     OK    56

Checked at 2026-12-21T01:30:00+00:00
```

Notes:

- `api.fireworks.ai` returns `404` on `/` and `401` on authenticated endpoints; that is expected and counts as **UP**.
- `app.fireworks.ai` redirects (`307` → `/account/home`, then `200`); redirects are expected and count as **UP**.
- Exit code is `0` when every domain is up, `1` otherwise — suitable for cron or CI.

## Verification

Checked against the live domains on 2026-12-21: all 7 domains UP, exit code `0`.

---

Built with [EntryAgents.dev](https://entryagents.dev).
