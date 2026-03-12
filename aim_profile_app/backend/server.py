from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer
import numpy as np
import sqlite3
import os

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing for React

print("Loading AI Model... Please wait...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("Model Loaded!")

import sqlite3
import os

# ... (Imports remain roughly same, add os, sqlite3)

# ... (Model loading remains same)

# Hardcoded Knowledge Base (In-Memory Vector Store)
# Matches the skills in candidates.db
SKILLS_DATA = [
    # Frontend
    {"name": "React", "desc": "JavaScript library for building user interfaces.", "context": "Web > Frontend"},
    {"name": "CSS", "desc": "Style sheet language used for describing the presentation of a document.", "context": "Web > Design"},
    
    # Backend
    {"name": "Node.js", "desc": "JavaScript runtime built on Chrome's V8 engine.", "context": "Web > Backend"},
    {"name": "Express", "desc": "Fast, unopinionated, minimalist web framework for Node.js.", "context": "Web > Backend"},
    {"name": "SQL", "desc": "Domain-specific language used in programming and designed for managing data held in a relational database management system.", "context": "Data > Database"},

    # Data Science
    {"name": "Python", "desc": "High-level programming language.", "context": "Programming > General"},
    {"name": "Pandas", "desc": "Software library written for the Python programming language for data manipulation and analysis.", "context": "Data > Science"},
    {"name": "Machine Learning", "desc": "Study of computer algorithms that improve automatically through experience.", "context": "Data > AI"},
    
    # Misc
    {"name": "Cooking", "desc": "The practice or skill of preparing food by combining, mixing, and heating ingredients.", "context": "Life > Skills"}
]

# Compute embeddings on startup
VECTOR_STORE = []
for skill in SKILLS_DATA:
    text = f"{skill['context']}. {skill['name']}: {skill['desc']}"
    vec = model.encode(text)
    VECTOR_STORE.append({"data": skill, "vector": vec})

def cosine_similarity(v1, v2):
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

DB_PATH = os.path.join(os.path.dirname(__file__), 'candidates.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify([])

    print(f"Searching for: {query}")
    query_vec = model.encode(query)

    # 1. Semantic Match (Find which SKILL the user wants)
    # In a real app, this 'SKILLS_DATA' should also be in DB, but we keep it here as the "AI Knowledge Base"
    # mapping "Human Problems" -> "Technical Terms"
    
    best_skill_term = None
    best_score = -1
    
    for item in VECTOR_STORE:
        score = cosine_similarity(query_vec, item['vector'])
        if score > best_score:
            best_score = score
            best_skill_term = item['data']['name']

    results = []
    
    # Threshold for "I understand what you mean"
    if best_score > 0.3:
        print(f"AI matched '{query}' -> '{best_skill_term}' (Score: {best_score:.2f})")
        
        # 2. Database Lookup (Find CANDIDATES with this skill)
        conn = get_db_connection()
        
        # Simple exact match on skill name for now (Real app would use vector match in DB too)
        # We try to match the AI term against DB skills.
        # e.g AI says "React Hooks" -> DB has "React". Partial match needed.
        
        # We'll use a LIKE query for broader matching
        search_pattern = f"%{best_skill_term.split(' ')[0]}%" # Take first word e.g "React" from "React Hooks"
        
        sql = '''
            SELECT users.name, users.role, user_skills.skill_name 
            FROM users 
            JOIN user_skills ON users.id = user_skills.user_id
            WHERE user_skills.skill_name LIKE ?
        '''
        
        rows = conn.execute(sql, (search_pattern,)).fetchall()
        conn.close()
        
        for row in rows:
            results.append({
                "candidate": row['name'],
                "role": row['role'],
                "matched_skill": row['skill_name'],
                "ai_inference": best_skill_term,
                "score": float(best_score)
            })
            
    return jsonify(results)

if __name__ == '__main__':
    app.run(port=5000)
