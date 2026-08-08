# Architecture Overview

```mermaid
flowchart LR
    User["Business User"]
    API["Analytics Agent API"]
    Catalog["Schema + Semantic Catalog"]
    Planner["Query Planner"]
    Validator["SQL Validator"]
    DB["Read-only Database"]
    Viz["Visualization"]
    User --> API
    API --> Catalog
    Catalog --> Planner
    Planner --> Validator
    Validator --> DB
    DB --> Viz
```
