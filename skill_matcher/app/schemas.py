from pydantic import BaseModel
from typing import List, Optional

# --- Base Schemas ---
class ConceptBase(BaseModel):
    name: str
    description: Optional[str] = None

class SubSkillBase(BaseModel):
    name: str
    description: Optional[str] = None
    concept_id: int

class MicroSkillBase(BaseModel):
    name: str
    description: Optional[str] = None
    subskill_id: int

# --- Create Schemas (Input) ---
class ConceptCreate(ConceptBase):
    pass

class SubSkillCreate(SubSkillBase):
    pass

class MicroSkillCreate(MicroSkillBase):
    pass

# --- Search Schemas ---
class SearchQuery(BaseModel):
    query: str
    top_k: int = 5

class SearchResult(BaseModel):
    skill_name: str
    skill_type: str  # 'concept', 'subskill', 'microskill'
    description: str
    similarity_score: float
    path: str  # e.g., "Data Science > Machine Learning > Gradient Descent"

# --- Read Schemas (Output) ---
# We use forward references or lazy loading for nested structures usually, 
# but for simplicity we will return flat structures or simple nesting.

class MicroSkillRead(MicroSkillBase):
    id: int
    class Config:
        from_attributes = True

class SubSkillRead(SubSkillBase):
    id: int
    microskills: List[MicroSkillRead] = []
    class Config:
        from_attributes = True

class ConceptRead(ConceptBase):
    id: int
    subskills: List[SubSkillRead] = []
    class Config:
        from_attributes = True
