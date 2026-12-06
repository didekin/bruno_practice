# Local database

The project uses a local PostgreSQL database named `osplus_simulation`.
PostgreSQL must be running, and the database must already exist.

## Connection settings

The database connection is configured with `OSPLUS_DATABASE_URL`. See
[Environment configuration](env_file.md) for the setting and how to load it.

## Initialize the database

From the project root, run:

```bash
uv run --env-file .env python src/userstory_tools/create_db.py
```

The script currently creates the customer table using
`sql/customer.sql`. It leaves an existing table and its data unchanged;
it does not update an existing table’s structure.

## Database access

The functions in `src/userstory_tools/customer_db.py` provide access to
customer data. The customer API and MCP server use these functions to
access the database.

For test instructions, see [Testing](testing.md). For the MCP server setup,
see [MCP server](mcp-server.md).
