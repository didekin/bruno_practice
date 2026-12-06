# User Story Tests

This project prototypes the automated creation of artifacts from a user story:

- A user story ticket consistent with the documented OS+ API.
- An end-to-end test that verifies whether the current behavior of the OS+ API
  endpoints is consistent with the documentation.

The current prototype includes a local PostgreSQL database, a customer API,
and an MCP server that exposes customer operations to Codex.

## Project structure

```text
userstory_tests/
├── docs/
│   ├── images/           # Editable architecture diagrams
│   ├── database.md       # PostgreSQL and database setup
│   ├── env_file.md       # Local environment settings
│   ├── mcp-server.md     # MCP architecture and Codex setup
│   └── testing.md        # Automated and manual testing
├── sql/                  # Database definitions
├── src/
│   ├── settings.py       # Shared project settings
│   ├── userstory_tools/  # Database operations and customer API
│   └── mcp_integration/  # MCP server
├── tests/                # Automated tests
├── pyproject.toml
└── README.md
```

## Package diagram

![Package and module dependencies](docs/images/userstory-package-diagram.svg)

## MCP server

The MCP server exposes customer operations to Codex through direct database
and API tools. For the architecture and setup instructions, see
[MCP server](docs/mcp-server.md).

## Documentation

- [Environment configuration](docs/env_file.md): local settings and `.env`.
- [Local database](docs/database.md): PostgreSQL and database setup.
- [MCP server](docs/mcp-server.md): customer tools and connection to Codex.
- [Testing](docs/testing.md): automated and manual tests.
