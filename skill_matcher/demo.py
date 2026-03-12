import sys
import logging
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SkillCompassDemo")

print("--- Initializing Skill Compass Demo ---")

# 1. SETUP: In-Memory Database (No Docker needed)
Base = declarative_base()
engine = create_engine('sqlite:///:memory:')

class MicroSkill(Base):
    __tablename__ = 'microskills'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)
    tags = Column(String)  # Simple way to store context

Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# 2. SETUP: AI Model (Local)
try:
    print("Loading AI Brain (sentence-transformers)... This may take a minute...")
    from sentence_transformers import SentenceTransformer
    import numpy as np
    
    # We use a tiny model for the demo to be fast
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    def get_vector(text):
        return model.encode(text)
        
    def cosine_similarity(v1, v2):
        return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

except ImportError:
    print("ERROR: Missing libraries.")
    print("Please run: pip install sentence-transformers numpy")
    sys.exit(1)

# 3. DATA: Ingestion
print("Ingesting Knowledge Graph...")

skills_data = [
    {"name": "Gradient Descent", "desc": "Optimization algorithm to minimize cost function.", "context": "Data Science > Machine Learning"},
    {"name": "Backpropagation", "desc": "Calculates gradients for neural network training.", "context": "Data Science > Machine Learning"},
    {"name": "React Hooks", "desc": "Functions to use state in functional components.", "context": "Web Dev > Frontend > React"},
    {"name": "SQL Injection", "desc": "Security vulnerability allowing attackers to interfere with queries.", "context": "Cybersecurity > Web Security"},
    {"name": "IndexError", "desc": "Error when accessing a list index that does not exist.", "context": "Programming > Python > Error Handling"}
]

# We will store vectors in a simple list since SQLite doesn't do vector search natively
vector_store = []

for skill in skills_data:
    # Combine text for the AI
    full_text = f"{skill['context']}. {skill['name']}: {skill['desc']}"
    vec = get_vector(full_text)
    
    # Save to simple "DB"
    s = MicroSkill(name=skill['name'], description=skill['desc'], tags=skill['context'])
    session.add(s)
    session.commit()
    
    # Save to in-memory vector store
    vector_store.append({"id": s.id, "vector": vec, "name": s.name})

print(f"Index complete. {len(skills_data)} skills loaded.")

# 4. ACTION: Search
print("\n--- Live Search Test ---")
queries = [
    "optimize my neural network",
    "prevent hackers stealing data",
    "manage state in javascript ui",
    "list index out of range python"
]

for query in queries:
    print(f"\nUser Query: '{query}'")
    q_vec = get_vector(query)
    
    # Brute-force nearest neighbor (fine for small demos)
    best_score = -1
    best_match = None
    
    for item in vector_store:
        score = cosine_similarity(q_vec, item["vector"])
        if score > best_score:
            best_score = score
            best_match = item
            
    print(f"   > Top Match: {best_match['name']} (Score: {best_score:.4f})")

print("\n--- Demo Complete ---")
