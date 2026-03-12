from sqlalchemy.orm import Session, joinedload
from sqlalchemy import text
from app import models, schemas
from app.services import embedding_service

# --- Helpers ---
def generate_contextual_text(name: str, description: str, parent_name: str = "") -> str:
    """
    Combines fields to create a rich text for the AI to embed.
    e.g. "Concept: Data Science. Skill: Machine Learning."
    """
    context = f"{name}. {description or ''}"
    if parent_name:
        context = f"Context: {parent_name}. {context}"
    return context

# --- Creators ---
def create_concept(db: Session, concept: schemas.ConceptCreate):
    # 1. Generate Embedding
    text_to_embed = generate_contextual_text(concept.name, concept.description)
    vector = embedding_service.get_embedding(text_to_embed)
    
    # 2. Save to DB
    db_concept = models.Concept(
        name=concept.name,
        description=concept.description,
        embedding=vector
    )
    db.add(db_concept)
    db.commit()
    db.refresh(db_concept)
    return db_concept

def create_subskill(db: Session, subskill: schemas.SubSkillCreate):
    # Fetch parent for context
    parent = db.query(models.Concept).filter(models.Concept.id == subskill.concept_id).first()
    if not parent:
        raise ValueError("Parent Concept not found")

    text_to_embed = generate_contextual_text(subskill.name, subskill.description, parent_name=parent.name)
    vector = embedding_service.get_embedding(text_to_embed)

    db_subskill = models.SubSkill(
        name=subskill.name,
        description=subskill.description,
        concept_id=subskill.concept_id,
        embedding=vector
    )
    db.add(db_subskill)
    db.commit()
    db.refresh(db_subskill)
    return db_subskill

def create_microskill(db: Session, microskill: schemas.MicroSkillCreate):
    # Fetch parent for context
    parent = db.query(models.SubSkill).filter(models.SubSkill.id == microskill.subskill_id).first()
    if not parent:
        raise ValueError("Parent SubSkill not found")

    text_to_embed = generate_contextual_text(microskill.name, microskill.description, parent_name=parent.name)
    vector = embedding_service.get_embedding(text_to_embed)

    db_microskill = models.MicroSkill(
        name=microskill.name,
        description=microskill.description,
        subskill_id=microskill.subskill_id,
        embedding=vector
    )
    db.add(db_microskill)
    db.commit()
    db.refresh(db_microskill)
    return db_microskill

# --- Readers ---
def get_full_tree(db: Session):
    return db.query(models.Concept).options(
        joinedload(models.Concept.subskills).joinedload(models.SubSkill.microskills)
    ).all()

# --- Search Logic ---
def search_microskills(db: Session, query: str, top_k: int = 5):
    """
    Performs Cosine Similarity search using pgvector.
    We convert the user query to a vector, then sort by distance.
    """
    query_vector = embedding_service.get_embedding(query)
    if not query_vector:
        return []

    # '<=>' operator in pgvector is Cosine Distance (lower is better, 0 is exact match)
    # We order by distance ascending.
    results = db.query(models.MicroSkill).order_by(
        models.MicroSkill.embedding.cosine_distance(query_vector)
    ).limit(top_k).all()

    # Format results
    # Ideally we calculate the similarity score (1 - distance) manually or fetch it
    # For now we just return the objects.
    formatted_results = []
    
    # Optimization: We can eager load parents here too if needed
    for r in results:
        # Lazy load parents for the path string
        # Note: In production, optimize this N+1 query
        path = f"{r.subskill.concept.name} > {r.subskill.name} > {r.name}"
        
        formatted_results.append(schemas.SearchResult(
            skill_name=r.name,
            skill_type="micro-skill",
            description=r.description or "",
            similarity_score=0.99, # Placeholder, calculation requires raw SQL usually
            path=path
        ))
    
    return formatted_results
