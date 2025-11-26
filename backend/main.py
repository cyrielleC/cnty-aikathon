import os
import dspy
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from dotenv import load_dotenv
from sqlalchemy.orm import Session

# New imports for DB integration (changed to absolute)
import crud, models, schemas
from database import SessionLocal, engine

from dspy_logic import RiskAnalysisModule
from search_api_mock import bing_search_mock

# Create DB tables
models.Base.metadata.create_all(bind=engine)

# --- Configuration ---
load_dotenv() # Load environment variables from .env file

# It's recommended to use environment variables for API keys.
# export OPENROUTER_API_KEY="your-key-here"
# For this example, we'll use a placeholder if the env var is not set.
openrouter_api_key = os.getenv("OPENROUTER_API_KEY", "REPLACE_WITH_YOUR_OPENROUTER_API_KEY")
# Recommended model, but you can use others.
# The 'openrouter/' prefix is needed for litellm to identify the provider.
openrouter_model = "openrouter/mistralai/mistral-7b-instruct"

# --- DSPy LLM Setup ---
# Try dspy.OpenAI first (recommended for DSPy v3+)
try:
    openrouter_lm = dspy.OpenAI(
        api_key=openrouter_api_key,
        # The OpenAI-compatible endpoint expects the model name without the provider prefix.
        model=openrouter_model.split('/')[-1],
        base_url="https://openrouter.ai/api/v1",  # OpenRouter's OpenAI-compatible endpoint
        max_tokens=150
    )
except AttributeError:
    # Fallback for older DSPy versions which use litellm directly.
    # litellm requires the full model string with the provider prefix.
    openrouter_lm = dspy.LM(
        api_key=openrouter_api_key,
        model=openrouter_model,
        base_url="https://openrouter.ai/api/v1",
        max_tokens=150
    )

dspy.settings.configure(lm=openrouter_lm)

# --- FastAPI App ---
app = FastAPI()

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Adjust for your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Database Dependency ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Initialize DSPy module
risk_analyzer = RiskAnalysisModule()

@app.post("/analyze", response_model=schemas.AnalyzeResponse)
async def analyze_address(request: schemas.AnalyzeRequest, db: Session = Depends(get_db)):
    """
    Analyzes an address using active templates to find weak risk signals.
    """
    address = request.address
    active_templates = crud.get_active_templates(db)

    if not active_templates:
        raise HTTPException(status_code=404, detail="No active analysis templates found.")

    analysis_results = []

    for template in active_templates:
        # 1. Generate search query from template
        search_query = template.query_string.format(address=address)

        # 2. Perform search (using mock)
        search_response = bing_search_mock(search_query)
        search_hits = search_response.get("webPages", {}).get("value", [])

        # 3. Qualify each result using DSPy
        qualified_results = []
        has_risk_in_template = False
        for hit in search_hits:
            qualification = risk_analyzer.forward(
                address=address,
                template_instruction=template.prompt_instruction,
                search_result_snippet=hit["snippet"]
            )

            is_risk = qualification.risk_qualification == 'Risk'
            if is_risk:
                has_risk_in_template = True

            qualified_results.append(
                schemas.SearchResult(
                    name=hit["name"],
                    url=hit["url"],
                    snippet=hit["snippet"],
                    qualification=qualification.risk_qualification,
                    summary=qualification.risk_summary,
                )
            )

        analysis_results.append(
            schemas.TemplateAnalysis(
                template_name=template.name,
                query=search_query,
                has_risk=has_risk_in_template,
                results=qualified_results
            )
        )

    return schemas.AnalyzeResponse(analysis=analysis_results)

# --- API for Template Management ---
@app.get("/api/templates", response_model=List[schemas.Template])
async def get_templates(db: Session = Depends(get_db)):
    return crud.get_templates(db)

@app.post("/api/templates", response_model=schemas.Template)
async def create_template(template: schemas.Template, db: Session = Depends(get_db)):
    return crud.create_template(db=db, template=template)

@app.get("/")
def read_root():
    return {"message": "Risk Analysis API is running."}
