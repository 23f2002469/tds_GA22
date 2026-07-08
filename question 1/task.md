Build and deploy a **FastAPI** service that computes descriptive statistics and enforces a strict per-origin CORS policy. The grader probes your live service with a fresh batch of random integers on every check, so you must compute results rather than return hard-coded values.

Your assigned values

Allowed CORS origin
`https://dash-4vuuso.example.com`

**Endpoint: `GET /stats?values=1,2,3,…`**

-   Parse the comma-separated integers from the `values` query parameter.
-   Return JSON: `{"email": "<your-email>", "count": N, "sum": S, "min": M, "max": X, "mean": F}` — mean must be within ±0.01 of the true value.
-   Include `email` exactly as your logged-in address.

**CORS policy**

-   Only your _assigned_ allowed origin (shown above) must receive the `Access-Control-Allow-Origin` header — no wildcards (`*`).
-   Preflight `OPTIONS /stats` from the allowed origin must succeed (return ACAO header); preflights from any other origin must be rejected (no ACAO header).

**Required middleware headers** — every response must carry:

-   `X-Request-ID`: a unique identifier for this request (e.g. a UUID).
-   `X-Process-Time`: the handler duration in seconds as a non-negative decimal number (e.g. `0.001234`).

**What the grader checks**

1.  Preflight from the allowed origin — expects ACAO header.
2.  Preflight from a random evil origin — must receive no ACAO header.
3.  `GET /stats?values=…` with a fresh random batch — checks all five stat fields plus `email`, `X-Request-ID`, and `X-Process-Time`.

Deploy to any public host (Vercel, Render, Fly.io, Cloudflare Workers, HF Spaces, etc.) and paste your base URL below.

**Your deployed service base URL**
