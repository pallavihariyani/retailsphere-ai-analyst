
# RetailSphere System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B -->|HTTP Request| C[FastAPI Backend]
    C --> D[LangGraph Workflow]

    D --> E[Query Understanding]
    E --> F[Semantic Resolution]
    F --> G[SQL Generation]
    G --> H[SQL Validation]
    H --> I[SQL Execution]
    I --> J[Business Insights]
    J --> K[Chart Generation]

    I <--> L[(Neon PostgreSQL)]

    E -.-> M[Ollama / Groq]
    G -.-> M
    J -.-> M
```
