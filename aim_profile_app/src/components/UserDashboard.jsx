import React from 'react';
import { useApp } from '../context/AppContext';

export default function UserDashboard() {
    const { state, dispatch, ACTION_TYPES } = useApp();
    const currentUser = state.users[state.currentUserIdx];

    const handleAnswer = (targetSkill, accepted) => {
        dispatch({
            type: ACTION_TYPES.ANSWER_QUESTION,
            payload: { userId: currentUser.id, targetSkill, accepted }
        });
    };

    if (!currentUser) return <div>Loading...</div>;

    return (
        <div className="dashboard-grid">
            {/* Profile Section */}
            <div className="profile-header glass">
                <div style={{display:'flex', alignItems: 'center', justifyContent:'center', gap:'1rem'}}>
                    <div style={{width:'60px', height:'60px', borderRadius:'50%', background:'linear-gradient(45deg, #ff9966, #ff5e62)', display:'flex', alignItems:'center', justifyContent:'center', fontSize:'1.5rem', fontWeight:'bold'}}>
                        {currentUser.name.charAt(0)}
                    </div>
                    <div style={{textAlign:'left'}}>
                        <h2 style={{margin:0}}>{currentUser.name}</h2>
                        <p style={{margin:0, opacity:0.7}}>{currentUser.role}</p>
                    </div>
                </div>
                
                <div style={{marginTop: '1rem', textAlign: 'left'}}>
                    <strong>My Skills:</strong>
                    <div style={{marginTop: '0.5rem'}}>
                        {currentUser.skills.map(s => <span key={s} className="skill-tag">{s}</span>)}
                    </div>
                </div>
            </div>

            {/* Inbox Section */}
            <div>
                <h3 style={{marginLeft: '1rem'}}>🔔 Action Required ({currentUser.pending_questions.length})</h3>
                <div className="inbox-section">
                    {currentUser.pending_questions.length === 0 && (
                        <div className="empty-state glass">
                            <p>All caught up! No pending questions.</p>
                        </div>
                    )}

                    {currentUser.pending_questions.map((q, idx) => (
                        <div key={idx} className="card glass question-card">
                            <h4>Skill Verification</h4>
                            <p>Because you know <strong>{q.reason}</strong>...</p>
                            <p style={{fontSize:'1.1rem'}}>Do you also have experience with <strong>{q.targetSkill}</strong>?</p>
                            
                            <div className="btn-group">
                                <button className="btn-yes" onClick={() => handleAnswer(q.targetSkill, true)}>Yes, I do</button>
                                <button className="btn-no" onClick={() => handleAnswer(q.targetSkill, false)}>No, I don't</button>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
}
