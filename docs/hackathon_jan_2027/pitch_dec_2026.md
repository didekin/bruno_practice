#### Everything here: https://gitlab.dev.codefactory.sh/pedro.nevadoraja/userstory_tests/-/blob/main/docs/hackathon_jan_2027/pitch_dec_2026.md?ref_type=heads
#### Sign-up: https://confluence.dkb.ag/plugins/easyevents/event-hub.action#/eventhub/d7316b94-0a47-43bc-9f75-ea7d32edf96b/1##
#### *Developers and analysts are most welcome*

# The business goal

To automate the validation of certain preconditions of user stories. Specifically, those related to the current behavior of the OS+ endpoints underlying the new features to be developed in the user story.

# The technical goal

To build a Python prototype based on an MCP server architecture with the following components:

- A connector to a PostgreSQL database with OS+ API specifications. 
- A connector to a subset of OS+ API endpoints. 
- A connector to a real (test env) or simulated OS+ database, with the minimal configuration required by the subset of endpoints. 
- A set of skills for the automation of a predefined sequence of tasks.

**Target deployment diagram**

<img src="../images/userstory-target-deployment-diagram.svg" alt="Target deployment diagram" width="800">

# The functional scope

The scope of the prototype would comprise the following sequence of tasks/steps:

  1.  From a set of requirements or a high-level user story  →  OS+ requirements.
  2.  OS+ requirements  →  DABA Jira tickets *(alternative paths to be discussed)*
  3.  DABA tickets  →  Set of OS+ API endpoints  *(alternative paths to be discussed)*
  4.  OS+ endpoint candidates  →  uniquely selected OS+ endpoints. 
  5.  OS+ selected endpoints  →  download (?) endpoint specification  →  update (?) the specification in the database.
  6.  Generation of tests based on the endpoint specification;
      - Data for the test → through OS+ database connector / OS+ API connector.
      - Execution
      - Deletion of test data
  7. Test results →  user story.

<div style="width: 80%;">

```mermaid
%%{init: {"sequence": {"useMaxWidth": true, "actorMargin": 20}}}%%
sequenceDiagram
    actor User
    participant Skills as Codex / skills
    participant Jira as DABA Jira
    participant MCP as MCP server
    participant Specs as Specification database
    participant API as OS+ API
    participant DB as OS+ test database

    User->>Skills: Provide requirements or a high-level user story
    Skills->>Skills: Identify OS+ requirements

    Skills->>Jira: Find related DABA tickets
    Jira-->>Skills: Candidate tickets
    Skills->>Skills: Identify candidate OS+ endpoints
    Skills->>Skills: Select the relevant endpoints

    opt Download and store specifications, if required
        Note over Skills,Specs: Specification source and update process to be decided
        Skills->>MCP: Request specification database update
        MCP->>Specs: Store or update specifications
    end

    Skills->>MCP: Request specifications for selected endpoints
    MCP->>Specs: Read endpoint specifications
    Specs-->>MCP: Endpoint specifications
    MCP-->>Skills: Endpoint specifications

    Skills->>Skills: Generate tests from specifications

    loop For each selected endpoint
        Skills->>MCP: Prepare test data
        MCP->>DB: Create test data

        Skills->>MCP: Execute generated test
        MCP->>API: Call selected endpoint
        API-->>MCP: Response
        MCP-->>Skills: Test response

        Skills->>Skills: Evaluate result

        Skills->>MCP: Delete test data
        MCP->>DB: Delete test data
    end

    Skills-->>User: New version of the user story
```

</div>

# Hackathon: point of departure

What is already done:
- Skills for the sequence:  high-level user story  →  uniquely selected OS+ endpoints.
- A working prototype with the following components:
  - A connector to a local PostgreSQL local database with one table.
  - A connector to a locally deployed API, with one endpoint.
  - A suite of automated tests for the different components.
- A local database for the OS+ specifications (no connector yet).

**Modules diagram**

<img src="../images/userstory-package-diagram.svg" alt="Current diagram of modules" width="600">

**Deployment diagram**

<img src="../images/userstory-deployment-diagram.svg" alt="Current deployment diagram" width="600">

# Hackathon scope: a proposal.

### Authentication/authorization issues;
  -  For the OS+ endpoints: credentials, via BAPI?, producing directly the JWT?
  -  For the OS+ test database: credentials.
  -  Do we need a connector for authentication/authorization?
  
  *To begin with, we limit the specifications database to a local installation*

### Connection issues
  - Substitution of the OS+ (test) addresses for the local addresses currently used.

### Connector tools design and development
  - How to avoid the trap of the excessive granularity, just replicating the endpoint behavior?
  - Do we integrate with BAPI?
  - Development of new connectors and modification of the existing ones.
  - Automated tests for the connectors.

### Heuristics for the specification → story assignment
  - How to integrate the specification database in the process of assigning an OS+ specification to a user story?
  - What information do we need for the new heuristics?
  - How to update specifications in the database? Event-driven/periodic?

### Tests of the endpoints
  - Code generation.
  - Management of the data: directly through the database or through the OS+ API?
  - Results: what for, how to?
    - Improvement of the user stories.
    - Modification of the *internal* version of the specification.
    - ...









