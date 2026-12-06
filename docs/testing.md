# Testing

The project uses pytest. Run the commands below from the project root.

## Prerequisites

PostgreSQL must be running, and the database and tables must exist. See
[Local database](database.md). Configure `.env` as described in
[Environment configuration](env_file.md).

Some MCP tests also require the customer API to be running and the MCP
server to be configured in Codex. See the relevant sections below.

## Start the customer API

Some MCP server tests call the customer API over HTTP. Before running those
tests or the full suite, open a terminal in the project root and run:

```bash
uv run --env-file .env uvicorn userstory_tools.customer_api:app
```

Leave that terminal open and use a second terminal to run the tests. By
default, the API is available at `http://127.0.0.1:8000`.

When you have finished testing, return to the API terminal and press
**Ctrl+C** to stop Uvicorn.

The API tests that use FastAPI's `TestClient` do not require this separate
server.

## Database tests

Database tests check the PostgreSQL connection and customer database
operations. For example:

```bash
uv run --env-file .env pytest tests/test_customer_db.py
```

## API tests

API tests check the customer API endpoints using FastAPI's `TestClient`.
For example:

```bash
uv run --env-file .env pytest tests/test_customer_api.py
```

## MCP server tests

MCP server tests check the registered tools and their behavior. Tests of
tools that call the API require the customer API to be running, as
described above.

For example:

```bash
uv run --env-file .env pytest tests/test_userstory_server.py
```

## MCP client connection tests

MCP client connection tests start the server using its saved Codex
configuration and check communication with it. The server must be
configured as described in [MCP server](mcp-server.md).

For example:

```bash
uv run --env-file .env pytest tests/test_userstory_client.py
```

These tests use a Python MCP client; they do not check whether the Codex
app has loaded the server.

## Run all tests

With the customer API running and the MCP server configured, run:

```bash
uv run --env-file .env pytest
```

## Test data

The tests use the configured local database. Tests that need records create
their own test data and attempt to remove it during cleanup, including when
an assertion fails.

## Manual API testing

With the API running, open `http://127.0.0.1:8000/docs` to inspect and try
the endpoints.

Customers created or changed during manual testing may remain in the
database. Delete any test records you no longer need.

## Manual test with Codex

1. Start the customer API.
2. Open a local conversation in Codex. If you have changed the MCP server
   configuration, restart Codex and start a new conversation.
3. Use `/mcp` to check that the `userstory` server is connected.
4. Ask Codex to use `list_customers_via_api` and confirm which tool it used.
5. Check that the tool returns the customer list, or an empty list.
