from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.agents.retail_graph import build_retail_graph
from fastapi import HTTPException
import logging

# Add this near the top of the file
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="RetailSphere AI Analyst API",
    description="API for AI-powered retail analytics",
    version="1.0.0"
)

# Request model
class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        description="Retail business question"
    )
# Initialize LangGraph workflow
agent = build_retail_graph()


# Ask AI Analyst endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    initial_state = {
        "question": request.question,
        "query_analysis": None,
        "semantic_result": None,
        "generated_sql": None,
        "execution_result": None,
        "error": None,
        "correction_attempts": 0,
        "business_insights": None,
        "visualization": None,
        "business_recommendations": None
    }

    try:
        result = agent.invoke(initial_state)
    except Exception:
        logger.exception("Error processing user question")
        raise HTTPException(
            status_code=500,
            detail="Unable to process the question. Please try again."
        )

    return {
        "status": "success",
        "question": request.question,
        "query_analysis": result.get("query_analysis"),
        "generated_sql": result.get("generated_sql"),
        "execution_result": result.get("execution_result"),
        "business_insights": result.get("business_insights"),
        "visualization": result.get("visualization"),
        "business_recommendations": result.get("business_recommendations")
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "RetailSphere API is running"
    }

@app.get("/")
def root():
    return {
        "status": "success",
        "message": "Welcome to RetailSphere AI Analyst API",
        "docs": "/docs",
        "health": "/health"
    }