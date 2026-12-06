# MCP server

The MCP server gives Codex access to customer operations. It provides two
routes to the database: direct database tools and tools that call the
customer API over HTTP.

![Local deployment of the customer prototype](images/userstory-deployment-diagram.svg)

The server is defined in `src/mcp_integration/userstory_server.py`. Codex
acts as the MCP client: it discovers the available tools and can request
their execution. The server starts when Codex launches it using the configured
command.

Direct database tools use the project's database access functions. API tools
send HTTP requests to the running API, which accesses the same database.

The API must be running when API tools are called. Its address is configured
in `src/settings.py`.

## Why two sets of tools?

The direct database tools provide a simple first layer: Codex can work with
the customer database without going through the API. They also make it easier
to prepare the database state needed for testing.

The API tools add another layer. They let us test the route a future frontend
could use, while working with the same database.

## Connect the server to Codex

The project environment, `.env` file, and PostgreSQL database must be set up
first. See [Environment configuration](env_file.md) and
[Local database](database.md).

Find the full path to `uv`:

```bash
command -v uv
```

Add an entry for the server to `~/.codex/config.toml`, preserving any existing
contents. Replace `/path/to/uv` with the path returned by the command and
`/path/to/userstory_tests` with the absolute path to the project:

```toml
[mcp_servers.userstory]
command = "/path/to/uv"
args = [
    "run",
    "--no-sync",
    "--env-file",
    ".env",
    "python",
    "src/mcp_integration/userstory_server.py",
]
cwd = "/path/to/userstory_tests"
```

The `--env-file` option loads the settings for the MCP server process.
`--no-sync` uses the existing project environment without synchronizing it
each time the server starts, so the project dependencies must already be
installed.

After saving the configuration, restart Codex and start a new local
conversation. Use `/mcp` to check that the server is connected. You can then
ask Codex to use a customer tool from the `userstory` MCP server.

## Tool approvals

You can set an approval mode for all tools on this server by adding this
line to the `[mcp_servers.userstory]` section:

```toml
default_tools_approval_mode = "approve"
```

This allows the server's tools without a separate tool approval prompt,
including tools added later. Alternatively, individual tools can have their
own approval settings.

## Tests

For instructions on running the API and testing the server, see
[Testing](testing.md).
