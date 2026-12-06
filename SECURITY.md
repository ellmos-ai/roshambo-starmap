# Security Policy

## Scope & Architecture

`ellmos-ai/roshambo-starmap` is a **static, offline-capable archived evidence repository**.

- Both interactive views (`replay/index.html` and `planetarium.html`) enforce a strict offline Content Security Policy (`connect-src 'none'`, `form-action 'none'`) and contain no live network requests or backend database connections.
- No active API keys, cloud credentials, or runtime services are hosted or executed by this repository.

## Reporting a Vulnerability

If you discover a security issue (for example, an unintended network call, XSS vector in static HTML views, or leaked sensitive data), please report it privately rather than opening a public issue:

- **Contact:** `security@ellmos.ai` or `security@open-bricks.org`
- **Response SLA:** Initial acknowledgement within **48 hours**.

Please include a minimal reproduction or file reference so we can verify and resolve the issue quickly.
