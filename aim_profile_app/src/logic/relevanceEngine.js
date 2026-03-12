import { SKILL_GRAPH, getSkillDomain } from '../data/skillGraph';

// Relevance Constants
export const SCORES = {
    DIRECT_LINK: 10,  // Is in 'related' list
    SAME_DOMAIN: 3,   // Shares the same 'domain'
    UNRELATED: 0      // Different domain, no link
};

// Threshold to decide if we should ask
const ASK_THRESHOLD = 3; 

/**
 * The Brain of AIM.
 * Decides if a User should be asked about a Target Skill based on their current profile.
 * 
 * @param {Object} user - The user object { skills: ["A", "B"], denied_skills: ["X"], pending: [] }
 * @param {string} targetSkill - The skill the recruiter is searching for
 * @returns {number} Score indicating relevance.
 */
export const calculateRelevance = (user, targetSkill) => {
    // 0. Sanity: If user already has it or denied it, score is 0 (Logic handled elsewhere, but good safety)
    if (user.skills.includes(targetSkill) || user.denied_skills.includes(targetSkill)) {
        return 0;
    }

    const targetNode = SKILL_GRAPH[targetSkill];
    if (!targetNode) return 0; // Unknown skill

    let totalScore = 0;

    // Loop through user's *existing* skills to find connections
    for (const existingSkill of user.skills) {
        let skillScore = SCORES.UNRELATED;
        const existingNode = SKILL_GRAPH[existingSkill];
        
        // Safety check if user has a skill not in our graph
        if (!existingNode) continue; 

        // 1. Direct Link Check
        const isRelated = targetNode.related.includes(existingSkill) || existingNode.related.includes(targetSkill);

        if (isRelated) {
            skillScore = SCORES.DIRECT_LINK;
        } 
        // 1.5 Shared Neighbor Check (Distance 2)
        // e.g. Node.js -> [JavaScript] <- React
        else {
            const sharedNeighbors = targetNode.related.filter(n => existingNode.related.includes(n));
            if (sharedNeighbors.length > 0) {
                skillScore = 5; // New Score for Indirect Link
            }
            // 2. Domain Match Check (Fallback)
            else if (targetNode.domain === existingNode.domain) {
                skillScore = SCORES.SAME_DOMAIN;
            }
        }

        if (skillScore > totalScore) {
            totalScore = skillScore;
        }
    }

    return totalScore;
};

/**
 * Main function to generate questions for a specific Target SkillSearch.
 * Returns a list of objects: { userId, question: "...", relevance: score }
 */
export const findQuestionsForRecruiterSearch = (users, targetSkill) => {
    const results = [];

    users.forEach(user => {
        // Filter: Don't ask if they already have it
        if (user.skills.includes(targetSkill)) return;
        // Filter: Don't ask if they explicitly said NO previously
        if (user.denied_skills.includes(targetSkill)) return;

        // Calculate
        const score = calculateRelevance(user, targetSkill);

        if (score >= ASK_THRESHOLD) {
            // Found a candidate for a question!
            results.push({
                userId: user.id,
                targetSkill: targetSkill,
                relevance: score,
                reason: score === 10 ? "Closely related to your profile" : "In your field of expertise"
            });
        }
    });

    return results;
};
