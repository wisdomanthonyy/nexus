#!/usr/bin/env python3
"""Lightweight health checker for Fireworks domains (no dependencies)."""
import ssl, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone

DOMAINS = ["fireworks.ai", "api.fireworks.ai", "app.fireworks.ai", "docs.fireworks.ai", "nexus.fireworks.ai", "status.fireworks.ai", "trust.fireworks.ai"]

def check(domain):
    url, start = "https://" + domain + "/", time.monotonic()
    req = urllib.request.Request(url, headers={"User-Agent": "fireworks-health-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            code, ok = r.status, True
    except urllib.error.HTTPError as e:
        code, ok = e.code, e.code < 500
    except Exception as e:
        code, ok = None, False
    latency = (time.monotonic() - start) * 1000
    try:
        with ssl.create_default_context().wrap_socket(__import__("socket").create_connection((domain, 443), timeout=5), server_hostname=domain) as s:
            days = (ssl.cert_time_to_seconds(s.getpeercert()["notAfter"]) - time.time()) / 86400
    except Exception:
        days = None
    return domain, ok, code, round(latency), days is not None and days > 14, None if days is None else round(days)

def main():
    rows = [check(d) for d in DOMAINS]
    print(f"{'DOMAIN':<22}{'STATUS':<8}{'HTTP':<7}{'LATENCY':<10}{'TLS':<6}DAYS_LEFT")
    for d, ok, code, ms, tls_ok, days in rows:
        print(f"{d:<22}{'UP' if ok else 'DOWN':<8}{str(code or '-'):<7}{str(ms) + 'ms':<10}{'OK' if tls_ok else 'WARN':<6}{'-' if days is None else days}")
    print(f"\nChecked at {datetime.now(timezone.utc).isoformat(timespec='seconds')}")
    sys.exit(0 if all(ok for _, ok, *_ in rows) else 1)

if __name__ == "__main__":
    main()
