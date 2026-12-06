# Environment configuration

The `.env` file is a plain text file in the project root. It stores local
settings as `NAME=value` pairs, one per line. The file is ignored by Git.

## Variables

- **`OSPLUS_DATABASE_URL`**: The PostgreSQL connection URL used by the
  customer database functions. If absent, `settings.py` uses
  `postgresql://localhost:5432/osplus_simulation`.

- **`CUSTOMER_API_URL`**: The address the MCP server uses to call the
  customer API. It is optional; if absent, it defaults to
  `http://127.0.0.1:8000`.

## Example: PostgreSQL connection

For a local PostgreSQL user named `test_user` with the password
`example_password`, add this line to `.env`:

```text
OSPLUS_DATABASE_URL=postgresql://test_user:example_password@localhost:5432/osplus_simulation
```

Replace the example username and password with your own connection details.
`localhost` is the server address, `5432` is the port, and
`osplus_simulation` is the database name.

## Using the file

Pass the file when starting a process with `uv`. For example:

```bash
uv run --env-file .env pytest
```

The API and MCP server are separate processes, so each needs its settings
when it starts. See [Testing](testing.md) and [MCP server](mcp-server.md)
for their startup instructions.
