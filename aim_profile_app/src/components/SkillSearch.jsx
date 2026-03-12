import React, { useState } from 'react';

const SkillSearch = () => {
    const [query, setQuery] = useState("");
    const [results, setResults] = useState([]);
    const [loading, setLoading] = useState(false);

    const handleSearch = async () => {
        if (!query) return;
        setLoading(true);
        try {
            const res = await fetch(`http://localhost:5000/search?q=${encodeURIComponent(query)}`);
            const data = await res.json();
            setResults(data);
        } catch (error) {
            console.error("Failed to fetch skills:", error);
            // alert("Error connecting to AI Server. Is 'backend/server.py' running?"); // No alerts in good UI
        } finally {
            setLoading(false);
        }
    };

    return (
        <section className="glass-panel" style={{ padding: '2rem', marginBottom: '2rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '1.5rem' }}>
                <div>
                    <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 700 }}>AI Skill Compass</h2>
                    <p style={{ color: 'var(--text-muted)', marginTop: '0.5rem' }}>
                        Transform vague problems into precise candidate matches.
                    </p>
                </div>
                <div style={{ 
                    background: 'rgba(99, 102, 241, 0.1)', 
                    color: 'var(--accent-primary)', 
                    padding: '0.5rem 1rem', 
                    borderRadius: '8px', 
                    fontSize: '0.8rem', 
                    fontWeight: 600 
                }}>
                    BETA v2.0
                </div>
            </div>
            
            <div style={{ display: 'flex', gap: '1rem' }}>
                <div style={{ flex: 1, position: 'relative' }}>
                    <input 
                        type="text" 
                        value={query}
                        onChange={(e) => setQuery(e.target.value)}
                        onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
                        placeholder="Describe the technical challenge... (e.g., 'optimize latency')"
                        style={{ width: '100%' }}
                    />
                    {query && (
                        <div style={{ 
                            position: 'absolute', 
                            right: '12px', 
                            top: '50%', 
                            transform: 'translateY(-50%)', 
                            color: 'var(--text-muted)', 
                            fontSize: '0.8rem' 
                        }}>
                            AI Active
                        </div>
                    )}
                </div>
                <button 
                    className="btn-primary"
                    onClick={handleSearch}
                    disabled={loading}
                    style={{ minWidth: '120px' }}
                >
                    {loading ? "Scanning..." : "Search"}
                </button>
            </div>

            {results.length > 0 && (
                <div style={{ marginTop: '2rem' }}>
                    <div style={{ 
                        color: 'var(--text-muted)', 
                        textTransform: 'uppercase', 
                        fontSize: '0.75rem', 
                        letterSpacing: '1px', 
                        marginBottom: '1rem', 
                        fontWeight: 600 
                    }}>
                        Identified {results.length} Candidates
                    </div>
                    
                    <div style={{ display: 'grid', gap: '1rem' }}>
                        {results.map((r, idx) => (
                            <div key={idx} className="candidate-card animate-fade-in" style={{ animationDelay: `${idx * 100}ms` }}>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                                    <div style={{ 
                                        width: '40px', 
                                        height: '40px', 
                                        borderRadius: '50%', 
                                        background: 'linear-gradient(135deg, #cbd5e1 0%, #94a3b8 100%)',
                                        display: 'flex', 
                                        alignItems: 'center', 
                                        justifyContent: 'center',
                                        color: '#334155',
                                        fontWeight: 'bold'
                                    }}>
                                        {r.candidate.charAt(0)}
                                    </div>
                                    <div>
                                        <div style={{ fontWeight: 600, fontSize: '1.1rem' }}>{r.candidate}</div>
                                        <div style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>{r.role}</div>
                                    </div>
                                </div>
                                
                                <div style={{ textAlign: 'right' }}>
                                    <div className="skill-tag">
                                        Has: {r.matched_skill}
                                    </div>
                                    <div style={{ 
                                        marginTop: '0.5rem', 
                                        fontSize: '0.75rem', 
                                        color: 'var(--text-muted)',
                                        fontStyle: 'italic' 
                                    }}>
                                        Inferred from "{r.ai_inference}" (Match: {(r.score * 100).toFixed(0)}%)
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </section>
    );
};

export default SkillSearch;
