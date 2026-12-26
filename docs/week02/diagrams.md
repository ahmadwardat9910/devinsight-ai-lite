# Diagrams

## Use case view
```mermaid
flowchart LR
    R([Reporter])
    D([Developer])
    subgraph System[DevInsight AI Lite]
        U1(Sign in)
        U2(Create issue)
        U3(View and search issues)
        U4(Edit issue)
        U5(Change status and priority)
        U6(Delete issue)
        U7(Suggest category)
        U8(Suggest duplicates)
    end
    R --> U1
    R --> U2
    R --> U3
    R --> U4
    D --> U1
    D --> U2
    D --> U3
    D --> U4
    D --> U5
    D --> U6
    U2 -. includes .-> U7
    U2 -. includes .-> U8
```

## Entity-Relationship Diagram
```mermaid
erDiagram
    USER ||--o{ ISSUE : reports
    USER {
        int id PK
        string username UK
        string password_hash
        string role "reporter or developer"
    }
    ISSUE {
        int id PK
        int reporter_id FK
        string title
        string description
        string status
        string priority
        string category
        datetime created_at
        datetime updated_at
    }
```

## System architecture
```mermaid
flowchart LR
    B[Browser] -->|HTTPS| A
    subgraph Server[FastAPI application]
        A[Routes and access checks] --> S[Issue service]
        A --> T[Jinja2 templates]
        S --> M[TF-IDF model: category and similarity]
    end
    S --> DB[(SQLite locally, PostgreSQL online)]
```

The model runs inside the application because it is small, so no separate service
or paid API is needed. Suggestions are advice only: the user makes the final choice.
