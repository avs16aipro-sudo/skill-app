import requests
import json

API_URL = "http://localhost:8000"

def seed():
    print("🌱 Seeding Data...")

    # 1. Concept: Data Science
    print("Creating Concept: Data Science")
    res = requests.post(f"{API_URL}/concepts/", json={
        "name": "Data Science",
        "description": "The field of study that combines domain expertise, programming skills, and knowledge of mathematics and statistics to extract meaningful insights from data."
    })
    if res.status_code != 200:
        print(f"Failed: {res.text}")
        return
    c_ds = res.json()

    # 2. Subskill: Machine Learning
    print("Creating Subskill: Machine Learning")
    res = requests.post(f"{API_URL}/subskills/", json={
        "name": "Machine Learning",
        "description": "A subset of artificial intelligence that focuses on building systems that learn from data.",
        "concept_id": c_ds['id']
    })
    ss_ml = res.json()

    # 3. Micro-skills
    microskills = [
        {"name": "Gradient Descent", "description": "An optimization algorithm used to minimize the cost function."},
        {"name": "Backpropagation", "description": "Algorithm for training neural networks by calculating gradients."},
        {"name": "Overfitting", "description": "When a model learns the training data too well, failing to generalize to new data."}
    ]

    for ms in microskills:
        print(f"Creating Micro-skill: {ms['name']}")
        requests.post(f"{API_URL}/microskills/", json={
            "name": ms['name'],
            "description": ms['description'],
            "subskill_id": ss_ml['id']
        })

    # 1. Concept: Software Engineering
    print("Creating Concept: Software Engineering")
    res = requests.post(f"{API_URL}/concepts/", json={
        "name": "Software Engineering",
        "description": "The systematic application of engineering approaches to the development of software."
    })
    c_se = res.json()

    # 2. Subskill: Debugging
    print("Creating Subskill: Debugging")
    res = requests.post(f"{API_URL}/subskills/", json={
        "name": "Debugging",
        "description": "The process of identifying and removing errors from computer hardware or software.",
        "concept_id": c_se['id']
    })
    ss_debug = res.json()

    # 3. Micro-skills
    debug_skills = [
        {"name": "Stack Trace Analysis", "description": "Reading the list of method calls that the application was in the middle of when an exception was thrown."},
        {"name": "Rubber Ducking", "description": "Explaining code line-by-line to an inanimate object to find logic errors."}
    ]

    for ms in debug_skills:
        print(f"Creating Micro-skill: {ms['name']}")
        requests.post(f"{API_URL}/microskills/", json={
            "name": ms['name'],
            "description": ms['description'],
            "subskill_id": ss_debug['id']
        })

    print("✅ Seeding Complete!")

if __name__ == "__main__":
    try:
        seed()
    except Exception as e:
        print(f"❌ Error seeding (is the server running?): {e}")
