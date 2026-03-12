import React, { createContext, useReducer, useEffect, useContext } from 'react';
import { findQuestionsForRecruiterSearch } from '../logic/relevanceEngine';

const AppContext = createContext();

// -- Initial Data --
const INITIAL_USERS = [
    { id: 1, name: "Alice", role: "Frontend Dev", skills: ["React", "CSS"], denied_skills: [], pending_questions: [] },
    { id: 2, name: "Bob", role: "Backend Dev", skills: ["Node.js", "Express"], denied_skills: [], pending_questions: [] },
    { id: 3, name: "Charlie", role: "Data Scientist", skills: ["Python", "Pandas"], denied_skills: [], pending_questions: [] },
    { id: 4, name: "Dave", role: "Chef", skills: ["Cooking"], denied_skills: [], pending_questions: [] }, // Control group
];

const INITIAL_STATE = {
    users: INITIAL_USERS,
    currentUserIdx: 0, // Mock auth: 0..N-1
    recruiterSearch: "", // Current search term
    searchResultCandidates: [], // Users who MATCH the search
};

// -- Actions --
const ACTION_TYPES = {
    SET_RECRUITER_SEARCH: 'SET_RECRUITER_SEARCH',
    ANSWER_QUESTION: 'ANSWER_QUESTION',
    SWITCH_USER: 'SWITCH_USER',
    RESET_DATA: 'RESET_DATA'
};

function appReducer(state, action) {
    switch (action.type) {
        
        case ACTION_TYPES.SET_RECRUITER_SEARCH: {
            const term = action.payload;
            
            // 1. Update Search Term
            // 2. TRIGGER THE "AIM" LOGIC
            //    Whenever recruiter searches 'term', we not only find people who match,
            //    we also generate questions for people who 'almost' match.
            
            // A. Find direct matches (Display purpose only)
            const matches = state.users.filter(u => u.skills.includes(term));

            // B. Generate Questions for others (The "AIM" Magic)
            // We produce side-effects in 'pending_questions' here.
            
            const newQuestions = findQuestionsForRecruiterSearch(state.users, term);

            // Clone users to update them
            const updatedUsers = state.users.map(user => {
                const myNewQuestions = newQuestions.filter(q => q.userId === user.id);
                
                // If this user already has this question pending, don't duplicate
                const uniqueQuestions = myNewQuestions.filter(nq => 
                    !user.pending_questions.some(pq => pq.targetSkill === nq.targetSkill)
                );

                if (uniqueQuestions.length === 0) return user;

                return {
                    ...user,
                    pending_questions: [...user.pending_questions, ...uniqueQuestions]
                };
            });

            return {
                ...state,
                users: updatedUsers,
                recruiterSearch: term,
                searchResultCandidates: matches
            };
        }

        case ACTION_TYPES.ANSWER_QUESTION: {
            const { userId, targetSkill, accepted } = action.payload;

            const updatedUsers = state.users.map(user => {
                if (user.id !== userId) return user;

                // Remove the question
                const remainingQuestions = user.pending_questions.filter(q => q.targetSkill !== targetSkill);
                
                // Update lists
                const newSkills = accepted ? [...user.skills, targetSkill] : user.skills;
                const newDenied = accepted ? user.denied_skills : [...user.denied_skills, targetSkill];

                return {
                    ...user,
                    pending_questions: remainingQuestions,
                    skills: newSkills,
                    denied_skills: newDenied
                };
            });

            return { ...state, users: updatedUsers };
        }

        case ACTION_TYPES.SWITCH_USER:
            return { ...state, currentUserIdx: action.payload };

        case ACTION_TYPES.RESET_DATA:
            return INITIAL_STATE;

        default:
            return state;
    }
}

export const AppProvider = ({ children }) => {
    // Load from local storage or use initial
    const savedState = localStorage.getItem('aim_app_state');
    const [state, dispatch] = useReducer(appReducer, savedState ? JSON.parse(savedState) : INITIAL_STATE);

    // Persistence Effect
    useEffect(() => {
        localStorage.setItem('aim_app_state', JSON.stringify(state));
        console.log("State Saved:", state);
    }, [state]);

    return (
        <AppContext.Provider value={{ state, dispatch, ACTION_TYPES }}>
            {children}
        </AppContext.Provider>
    );
};

export const useApp = () => useContext(AppContext);
