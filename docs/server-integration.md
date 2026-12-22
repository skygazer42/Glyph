# Server integration

The web image supports a build argument `GLYPH_PUBLIC_BASE` (default `/`).
For the shared desktop deployment, build `web/Dockerfile` with
`--build-arg GLYPH_PUBLIC_BASE=/glyph/`. The included Nginx configuration
serves `/glyph/` and proxies `/glyph/api/` to `api:8000/api/`, including
streamed replies, uploads, and authentication cookie paths. It also retains
the root deployment routes. Put the image behind the host's HTTPS proxy and
bind any published container ports to loopback.

Set chat credentials only through private environment variables:
`LLM_API_KEY`, `LLM_BASE_URL`, and `LLM_MODEL_NAME`. A missing chat key leaves
the model client unconfigured; the consultation dependency responds with
503 instead of constructing an unauthenticated client.

Vector search uses a separately provisioned embedding model. Set
`EMBEDDING_OPENAI_API_KEY`, `EMBEDDING_OPENAI_BASE_URL`, and
`EMBEDDING_OPENAI_MODEL` for the OpenAI-compatible embedding backend. Chat
credentials are never reused for embeddings. Without a dedicated embedding
key, searches return no vector evidence; document embedding still requires
an embedding key.

The server's `.deploy/` directory contains private deployment state and is
excluded from Git and Docker build contexts. Do not commit its compose files,
passwords, patches, logs, database volumes, or uploads. Production credentials
and Data Ops project tokens must remain outside the repository.
