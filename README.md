# RetailSphere – AI-Powered Retail Analyst

An AI-powered retail analytics application that converts natural-language business questions into SQL queries and generates meaningful business insights through an interactive dashboard.

**Live Application:** https://retailsphere-ai-analyst-uo42djbsqcwehcnj8htvev.streamlit.app/

**Backend API:** https://retailsphere-ai-analyst.onrender.com/

**API Documentation:** https://retailsphere-ai-analyst.onrender.com/docs

**GitHub Repository:** https://github.com/pallavihariyani/retailsphere-ai-analyst

---

## Project Overview

RetailSphere enables business users to analyze retail data without manually writing SQL queries.

Users can ask questions such as:

- What is the total revenue this month?
- Which are the top 5 products by revenue?
- Who are our highest-value customers?
- What is the monthly sales trend?
- Which products have low inventory?

The application understands the question, generates SQL, validates and executes it against PostgreSQL, and presents results with business insights and visualizations.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM – Local | Ollama, Qwen 2.5 (1.5B) |
| LLM – Cloud | Groq |
| LLM Framework | LangChain |
| Workflow Orchestration | LangGraph |
| Backend API | FastAPI |
| Frontend | Streamlit |
| Database | PostgreSQL, Neon |
| Database Access | SQLAlchemy, Psycopg |
| SQL Validation | SQLGlot |
| Data Validation | Pydantic |
| Visualization | Plotly |

## System Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
HTTP Request
  |
  v
FastAPI Backend
  |
  v
LangGraph Workflow
  |
  +--> Query Understanding
  |
  +--> Semantic Resolution
  |
  +--> SQL Generation
  |
  +--> SQL Validation
  |
  +--> SQL Execution
  |
  +--> Business Insights
  |
  +--> Chart Generation
  |
  v
PostgreSQL Database
```

## Key Features

- Natural-language-to-SQL analytics
- LLM-powered query understanding
- Semantic definitions for retail business metrics
- LangGraph-based workflow orchestration
- SQL validation before execution
- Read-only database access
- Automatic SQL correction with bounded retries
- Business insights and recommendations
- Interactive KPI dashboard
- Product profitability analysis
- Customer analytics and RFM segmentation
- Inventory overview
- REST API using FastAPI
- Local and cloud LLM support

## SQL Security Measures

- Read-only PostgreSQL database user
- SQL parsing and validation using SQLGlot
- Only SELECT queries are permitted
- Only authorized database tables are allowed
- Multiple SQL statements are rejected
- Query results are limited to 500 rows
- API input validation using Pydantic
- Generic error responses to API clients, with detailed server-side logging

## Deployment Architecture

| Component | Platform |
|---|---|
| Frontend | Streamlit Community Cloud |
| Backend API | Render |
| Database | Neon PostgreSQL |
| Cloud LLM | Groq |
| Source Code | GitHub |

The application supports Ollama for local development and Groq for cloud deployment.

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/pallavihariyani/retailsphere-ai-analyst.git
cd retailsphere-ai-analyst
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=postgresql+psycopg://retail_reader:YOUR_PASSWORD@YOUR_DATABASE_HOST/neondb?sslmode=require

LLM_PROVIDER=ollama
OLLAMA_MODEL=qwen2.5:1.5b
OLLAMA_BASE_URL=http://localhost:11434
```

Use your own PostgreSQL connection details. Never commit `.env` or API keys to GitHub.

### 5. Start Ollama

Install Ollama and download the model:

```bash
ollama pull qwen2.5:1.5b
```

### 6. Start the FastAPI backend

```bash
uvicorn app.api.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 7. Start the Streamlit frontend

Open another terminal:

```bash
source .venv/bin/activate
python -m streamlit run app/streamlit_app.py
```

Application:

http://localhost:8501

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/health` | API health check |
| POST | `/ask` | Process a retail analytics question |

Example request:

```json
{
  "question": "Show total revenue this month"
}
```

## Example Business Metrics

- Total revenue
- Total profit
- Number of orders
- Number of customers
- Average order value
- Product profitability
- Monthly sales trends
- Inventory availability
- Customer RFM segmentation

## Project Status

**Deployed and operational.**

- LangGraph analytics workflow implemented
- SQL generation and validation implemented
- Read-only PostgreSQL access configured
- FastAPI backend deployed on Render
- Streamlit frontend deployed on Streamlit Community Cloud
- Neon PostgreSQL cloud database connected
- Cloud LLM integration configured with Groq
- Dashboard and natural-language analytics tested

## Future Improvements

- Authentication and role-based access control
- API rate limiting
- Database query timeouts and additional resource controls
- Expanded automated testing and monitoring
- Improved observability and production performance