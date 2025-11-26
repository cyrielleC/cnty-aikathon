from pydantic import BaseModel
from typing import Dict, Any, List

# --- Template Schemas ---
class TemplateBase(BaseModel):
    id: str
    name: str
    query_string: str
    engine_filters: Dict[str, Any]
    is_active: bool
    prompt_instruction: str

class Template(TemplateBase):
    class Config:
        orm_mode = True

# --- Analysis Schemas ---
class AnalyzeRequest(BaseModel):
    address: str

class SearchResult(BaseModel):
    name: str
    url: str
    snippet: str
    qualification: str
    summary: str

class TemplateAnalysis(BaseModel):
    template_name: str
    query: str
    has_risk: bool
    results: List[SearchResult]

class AnalyzeResponse(BaseModel):
    analysis: List[TemplateAnalysis]
