# Python Vercel Serverless Functions

This project contains Python serverless functions deployed on Vercel using the Python runtime.

## Current Function

### `/api`
Basic JSON response using `http.server.BaseHTTPRequestHandler`.

**Endpoint:** `GET /api`

**Response:**
```json
{"message": "Hello, World!"}
```

## Setup

1. Ensure Node.js 20.x or 22.x is set for the project (required by Vercel when using Python 3.12).

2. Python version is declared in `pyproject.toml` via `requires-python`.

3. (Optional) Install dependencies locally if added later:
```bash
pip install -r requirements.txt
```

4. Deploy to Vercel:
```bash
vercel --prod
```

## Local Development

You can test the functions locally using Vercel CLI:
```bash
vercel dev
```

## Notes

- Python runtime entrypoint supports either a `handler` subclassing `BaseHTTPRequestHandler` or an `app` that is WSGI/ASGI.
- We configured `vercel.json` `functions.excludeFiles` to keep bundles small.
- Python version constraint is defined in `pyproject.toml`.

## Reference

- Vercel Docs: Python Runtime: `https://vercel.com/docs/functions/runtimes/python`
