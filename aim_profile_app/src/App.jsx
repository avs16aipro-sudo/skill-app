import React, { useState } from 'react';
import { AppProvider, useApp } from './context/AppContext';
import RecruiterDashboard from './components/RecruiterDashboard';
import UserDashboard from './components/UserDashboard';
import SkillSearch from './components/SkillSearch';
import './index.css';

const Layout = () => {
  const { state, dispatch, ACTION_TYPES } = useApp();
  const [viewMode, setViewMode] = useState('recruiter'); // 'recruiter' | 'user'

  const currentUser = state.users[state.currentUserIdx];

  const handleUserSwitch = (e) => {
    dispatch({ type: ACTION_TYPES.SWITCH_USER, payload: parseInt(e.target.value) });
  };

 return (
    <div className="app-container">
      <header className="app-header glass-panel">
        <div className="logo">AIM <span>Profile Engine</span></div>
        
        <div className="controls">
          <div className="mode-toggle">
            <button 
              className={viewMode === 'recruiter' ? 'btn-primary' : ''} 
              style={{ background: viewMode === 'recruiter' ? '' : 'transparent', color: viewMode === 'recruiter' ? '' : 'var(--text-muted)' }}
              onClick={() => setViewMode('recruiter')}
            >
              Recruiter View
            </button>
            <button 
              className={viewMode === 'user' ? 'btn-primary' : ''} 
              style={{ background: viewMode === 'user' ? '' : 'transparent', color: viewMode === 'user' ? '' : 'var(--text-muted)', marginLeft: '10px' }}
              onClick={() => setViewMode('user')}
            >
              Candidate View
            </button>
          </div>

          {viewMode === 'user' && (
             <div className="user-selector" style={{ marginLeft: '1rem' }}>
                <select value={state.currentUserIdx} onChange={handleUserSwitch}>
                  {state.users.map((u, idx) => (
                    <option key={u.id} value={idx}>{u.name} ({u.role})</option>
                  ))}
                </select>
             </div>
          )}
        </div>
      </header>
      
      <main className="main-content">
        <SkillSearch />
        {viewMode === 'recruiter' ? <RecruiterDashboard /> : <UserDashboard />}
      </main>

      {/* Debug / Info Footer */}
      <footer className="status-bar glass">
         <p>
           <strong>Algorithm Insight:</strong> 
           {viewMode === 'recruiter' 
              ? " Searching triggers 'Relevance Score' calculation for all users." 
              : " Questions appear if your skills graph neighbors the requested skill."}
         </p>
      </footer>
    </div>
  );
};

export default function App() {
  return (
    <AppProvider> // Wrap everything in Context
      <Layout />
    </AppProvider>
  );
}
