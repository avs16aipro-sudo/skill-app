/**
 * The Knowledge Graph defining Skills, their Categories, and Relationships.
 * 
 * Structure:
 * key: Skill Name (Unique Display Name)
 * value: {
 *   domain: string (e.g., 'Frontend', 'Backend', 'Data', 'Design'),
 *   related: string[] (Direct neighbors - very high relevance)
 * }
 */
export const SKILL_GRAPH = {
    // Frontend
    "React": { domain: "Frontend", related: ["JavaScript", "Redux", "TypeScript", "Next.js"] },
    "JavaScript": { domain: "Frontend", related: ["React", "TypeScript", "Vue.js", "Node.js"] },
    "TypeScript": { domain: "Frontend", related: ["JavaScript", "React", "Angular", "Node.js"] },
    "Redux": { domain: "Frontend", related: ["React", "State Management"] },
    "CSS": { domain: "Frontend", related: ["HTML", "Sass", "TailwindCSS"] },
    "TailwindCSS": { domain: "Frontend", related: ["CSS", "HTML"] },
    "HTML": { domain: "Frontend", related: ["CSS", "JavaScript"] },
    "Next.js": { domain: "Frontend", related: ["React", "Node.js"] },

    // Backend
    "Node.js": { domain: "Backend", related: ["JavaScript", "TypeScript", "Express", "MongoDB"] },
    "Express": { domain: "Backend", related: ["Node.js", "API Design"] },
    "Python": { domain: "Backend", related: ["Django", "FastAPI", "Data Science", "Machine Learning"] },
    "Django": { domain: "Backend", related: ["Python", "SQL"] },
    "SQL": { domain: "Backend", related: ["PostgreSQL", "MySQL", "Database Design"] },
    "PostgreSQL": { domain: "Backend", related: ["SQL", "Database Design"] },

    // Data
    "Data Science": { domain: "Data", related: ["Python", "Pandas", "Machine Learning"] },
    "Pandas": { domain: "Data", related: ["Python", "Data Analysis"] },
    "Machine Learning": { domain: "Data", related: ["Python", "TensorFlow", "PyTorch"] },

    // DevOps
    "Docker": { domain: "DevOps", related: ["Kubernetes", "CI/CD", "Linux"] },
    "Kubernetes": { domain: "DevOps", related: ["Docker", "Cloud Computing"] },
    "AWS": { domain: "DevOps", related: ["Cloud Computing", "Serverless"] },
};

/**
 * Helper to get domain of a skill
 */
export const getSkillDomain = (skillName) => {
    return SKILL_GRAPH[skillName]?.domain || "Unknown";
};

/**
 * Returns list of all defined skills
 */
export const getAllSkills = () => Object.keys(SKILL_GRAPH).sort();
