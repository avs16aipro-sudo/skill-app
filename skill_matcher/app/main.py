from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import database, models, schemas, crud

# Create DB Tables on startup
# In production, use Alembic migrations instead of this!
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Skill Matching System API", version="0.1.0")

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Hierarchical Skill Matching System API. See /docs for Swagger UI."}

# --- Write Endpoints ---

@app.post("/concepts/", response_model=schemas.ConceptRead)
def create_concept(concept: schemas.ConceptCreate, db: Session = Depends(get_db)):
    return crud.create_concept(db=db, concept=concept)

@app.post("/subskills/", response_model=schemas.SubSkillRead)
def create_subskill(subskill: schemas.SubSkillCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_subskill(db=db, subskill=subskill)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.post("/microskills/", response_model=schemas.MicroSkillRead)
def create_microskill(microskill: schemas.MicroSkillCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_microskill(db=db, microskill=microskill)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

# --- Read Endpoints ---

@app.get("/tree/", response_model=list[schemas.ConceptRead])
def read_full_tree(db: Session = Depends(get_db)):
    return crud.get_full_tree(db)

# --- Search Endpoint ---

@app.post("/search/", response_model=list[schemas.SearchResult])
def search_skills(search_query: schemas.SearchQuery, db: Session = Depends(get_db)):
    """
    Semantic Search: "Find the nearest matching Micro-skill for my problem."
    """
    return crud.search_microskills(db, search_query.query, search_query.top_k)
