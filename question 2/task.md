A mock identity provider (IdP) issues **RS256 JWTs**. Deploy a **FastAPI** `POST /verify` endpoint that validates an incoming token and returns a structured result. The grader mints a fresh set of valid, expired, wrong-audience, and tampered tokens on every check.

Your assigned values

Issuer (iss)
`https://idp.exam.local`

Audience (aud)
`tds-9k3uriwv.apps.exam.local`

IdP public key (RS256)

\-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA2okOHspNjgA+2rTLbeuY
cxiP/hG8C6Sb9iwg3yiLAA4HCnpITcbWCSelbvbYGuc3EbNy4xFyf5Cbj5DHJMID
EkryOgyd2giIIIBOUBj8S63uGcnRpOBh9NFatfNwheKuzsPuVNldu6A9cNteNpXc
WyJjG2axVfmq7i6SuKr1JoWYG7xTTAvKPujSl4OtsQfO3h5NepzdfXpr28oNnzfW
ed+zclR6BcmNNo/WVfJ4xyCLSf0BCOgdTgW6PdaChd1l9VDetJZVEgC5tkyvXsfI
SI6iyrYbKR0NEBSqq4XkadEjsCs4F1RncsS4LlgniT7GlkL9Mce3b0wGLs9/7ZIX
dQIDAQAB
-----END PUBLIC KEY-----

**Endpoint: `POST /verify`**

-   Request body: `{"token": "<JWT string>"}`
-   On a **valid token**: respond `200` with `{"valid": true, "email": "…", "sub": "…", "aud": "…"}` — echo the claims from inside the token.
-   On **any invalid token**: respond with a non-200 status (401 recommended) and `{"valid": false}`.

**Verification rules — reject the token if any of these fail:**

1.  **Signature** — must verify against the RS256 public key shown above.
2.  **Issuer (`iss`)** — must equal `https://idp.exam.local`.
3.  **Audience (`aud`)** — must equal `tds-9k3uriwv.apps.exam.local`.
4.  **Expiry (`exp`)** — must be in the future.

**What the grader checks (four probe tokens per verify call):**

1.  A freshly minted valid token → must return 200 + `valid: true` with correct claims.
2.  An expired token (exp in the past) → must be rejected.
3.  A token with the wrong audience → must be rejected.
4.  A token with a tampered payload and invalid signature → must be rejected.

Deploy to any public host and paste your `/verify` endpoint URL below (include the full path, e.g. `https://my-app.example.com/verify`).
