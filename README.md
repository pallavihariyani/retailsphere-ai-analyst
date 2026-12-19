# RetailSphere – AI-Powered Retail Analyst

An AI-powered retail analytics application that converts natural-language business questions into SQL queries and generates meaningful business insights.

## Project Overview

RetailSphere helps business users analyze retail data without writing SQL manually.

Users can ask questions such as:
- What is the total revenue this month?
- Which are the top 5 products by revenue?
- Who are our highest-value customers?
- What is the monthly sales trend?
- Which products have low inventory?

The system understands the question, generates SQL, executes it securely, and presents results through an interactive dashboard.

## Technology Stack

- **Programming:** Python
- **LLM:** Ollama – Qwen 2.5 (1.5B)
- **LLM Framework:** LangChain
- **Workflow Orchestration:** LangGraph
- **API:** FastAPI
- **Frontend:** Streamlit
- **Database:** PostgreSQL
- **Database Access:** SQLAlchemy
- **SQL Validation:** SQLGlot
- **Data Validation:** Pydantic
- **Visualization:** Plotly

## System Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
FastAPI Backend
  |
  v
LangGraph Workflow
  |
  +--> Query Understanding
  |
  +--> Semantic Layer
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
- SQL validation and read-only database access
- Automatic SQL correction with bounded retries
- Business insights and recommendations
- Interactive KPI dashboard
- Product profitability analysis
- Customer analytics and RFM segmentation
- Inventory overview
- REST API using FastAPI

## Security Measures

- Read-only PostgreSQL database user
- SQL parsing and validation using SQLGlot
- Only SELECT queries are permitted
- Only authorized database tables are allowed
- Multiple SQL statements are rejected
- Query result size is limited to 500 rows
- API input validation using Pydantic

## Running the Project Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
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

Create a `.env` file:

```env
DATABASE_URL=postgresql+psycopg://retail_reader:YOUR_PASSWORD@localhost:5432/retailsphere
```

Use your own local PostgreSQL credentials. Do not commit `.env` to GitHub.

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

`http://127.0.0.1:8000/docs`

### 7. Start the Streamlit frontend

Open another terminal:

```bash
source .venv/bin/activate
python -m streamlit run app/streamlit_app.py
```

Application:

`http://localhost:8501`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/ask` | Process a retail analytics question |

Example request:

```json
{
  "question": "Show total revenue this month"
}
```

## Example Business Metrics

- Revenue
- Profit
- Number of orders
- Number of customers
- Average order value
- Product profitability
- Inventory availability
- Customer RFM segmentation

## Project Status

Core analytics, LangGraph workflow, SQL validation, FastAPI integration, and Streamlit dashboard have been implemented and tested locally.

Deployment and final documentation verification are pending.

## Future Improvements

- Cloud deployment
- Automated testing
- Authentication and API rate limiting
- Database query timeout and additional resource controls
# RetailSphere – AI-Powered Retail Analyst

An AI-powered retail analytics application that converts natural-language business questions into SQL queries and generates meaningful business insights.

## Project Overview

RetailSphere helps business users analyze retail data without writing SQL manually.

Users can ask questions such as:
- What is the total revenue this month?
- Which are the top 5 products by revenue?
- Who are our highest-value customers?
- What is the monthly sales trend?
- Which products have low inventory?

The system understands the question, generates SQL, executes it securely, and presents results through an interactive dashboard.

## Technology Stack

- **Programming:** Python
- **LLM:** Ollama – Qwen 2.5 (1.5B)
- **LLM Framework:** LangChain
- **Workflow Orchestration:** LangGraph
- **API:** FastAPI
- **Frontend:** Streamlit
- **Database:** PostgreSQL
- **Database Access:** SQLAlchemy
- **SQL Validation:** SQLGlot
- **Data Validation:** Pydantic
- **Visualization:** Plotly

## System Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
FastAPI Backend
  |
  v
LangGraph Workflow
  |
  +--> Query Understanding
  |
  +--> Semantic Layer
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
- SQL validation and read-only database access
- Automatic SQL correction with bounded retries
- Business insights and recommendations
- Interactive KPI dashboard
- Product profitability analysis
- Customer analytics and RFM segmentation
- Inventory overview
- REST API using FastAPI

## Security Measures

- Read-only PostgreSQL database user
- SQL parsing and validation using SQLGlot
- Only SELECT queries are permitted
- Only authorized database tables are allowed
- Multiple SQL statements are rejected
- Query result size is limited to 500 rows
- API input validation using Pydantic

## Running the Project Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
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

Create a `.env` file:

```env
DATABASE_URL=postgresql+psycopg://retail_reader:YOUR_PASSWORD@localhost:5432/retailsphere
```

Use your own local PostgreSQL credentials. Do not commit `.env` to GitHub.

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

`http://127.0.0.1:8000/docs`

### 7. Start the Streamlit frontend

Open another terminal:

```bash
source .venv/bin/activate
python -m streamlit run app/streamlit_app.py
```

Application:

`http://localhost:8501`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/ask` | Process a retail analytics question |

Example request:

```json
{
  "question": "Show total revenue this month"
}
```

## Example Business Metrics

- Revenue
- Profit
- Number of orders
- Number of customers
- Average order value
- Product profitability
- Inventory availability
- Customer RFM segmentation

## Project Status

Core analytics, LangGraph workflow, SQL validation, FastAPI integration, and Streamlit dashboard have been implemented and tested locally.

Deployment and final documentation verification are pending.

## Future Improvements

- Cloud deployment
- Automated testing
- Authentication and API rate limiting
- Database query timeout and additional resource controls
