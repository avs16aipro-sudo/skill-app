import React from 'react';
import { useApp } from '../context/AppContext';

export default function RecruiterDashboard() {
    const { state, dispatch, ACTION_TYPES } = useApp();

    const handleSearch = (e) => {
        dispatch({ type: ACTION_TYPES.SET_RECRUITER_SEARCH, payload: e.target.value });
    };

    return (
        <div className="dashboard-grid">
            <div className="search-section glass">
                <h2>🔎 Talent Search</h2>
                <p>Type a skill to find candidates. This will also trigger AIM to interview potential matches.</p>
                <input 
                    type="text" 
                    placeholder="e.g. React, Python, Docker..." 
                    value={state.recruiterSearch}
                    onChange={handleSearch}
                    className="search-input"
                />
            </div>

            <div className="results-section">
                {state.recruiterSearch && state.searchResultCandidates.length === 0 && (
                     <div className="empty-state glass">
                         <h3>No direct matches found.</h3>
                         <p>But don't worry! AIM is currently asking relevant candidates if they verify for "{state.recruiterSearch}".</p>
                     </div>
                )}

                {state.searchResultCandidates.map(user => (
                    <div key={user.id} className="card glass">
                        <h3>{user.name}</h3>
                        <p style={{color:'#aaa'}}>{user.role}</p>
                        <div className="skills-list">
                            {user.skills.map(skill => (
                                <span key={skill} className="skill-tag">{skill}</span>
                            ))}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}
