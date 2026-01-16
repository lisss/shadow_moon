import React, { useState, useEffect } from 'react';
import StarryBackground from './components/StarryBackground';
import MoonVisualization from './components/MoonVisualization';
import { MoonPhaseData } from './types/moon';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5555';

function App() {
  const [moonData, setMoonData] = useState<MoonPhaseData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchMoonData();
  }, []);

  const fetchMoonData = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await fetch(`${API_URL}/api/moon`);
      if (!response.ok) {
        throw new Error('Failed to fetch moon data');
      }
      const data = await response.json();
      setMoonData(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateStr: string) => {
    const parts = dateStr.split('-');
    const date = new Date(parts[2], parseInt(parts[1]) - 1, parts[0]);
    return date.toLocaleDateString('en-GB', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  };

  return (
    <div className="App">
      <StarryBackground />
      <div className="content">
        <header className="app-header">
          <h1 className="app-title">🌙 Shadow Moon</h1>
        </header>

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Loading moon data...</p>
          </div>
        )}

        {error && (
          <div className="error">
            <p>❌ {error}</p>
            <button onClick={fetchMoonData} className="retry-button">
              Try Again
            </button>
          </div>
        )}

        {moonData && !loading && (
          <div className="moon-container">
            <MoonVisualization
              illumination={moonData.illumination}
              phaseAngle={moonData.phase_angle}
              phaseName={moonData.phase_name}
            />

            <div className="moon-info">
              <div className="info-card">
                <h2>{moonData.phase_name} {moonData.emoji}</h2>
                <p className="date">{formatDate(moonData.date)}</p>
              </div>

              <div className="info-grid">
                <div className="info-item">
                  <span className="info-label">Illumination</span>
                  <span className="info-value">{moonData.illumination.toFixed(1)}%</span>
                </div>
                <div className="info-item">
                  <span className="info-label">Moon Age</span>
                  <span className="info-value">{moonData.age_days} days</span>
                </div>
                <div className="info-item">
                  <span className="info-label">Phase Angle</span>
                  <span className="info-value">{moonData.phase_angle.toFixed(1)}°</span>
                </div>
              </div>

              <div className="next-phases">
                <div className="next-phase">
                  <span className="phase-icon">🌕</span>
                  <div>
                    <span className="phase-type">Next Full Moon</span>
                    <span className="phase-date">
                      {new Date(moonData.next_full_moon).toLocaleDateString('en-GB')}
                    </span>
                  </div>
                </div>
                <div className="next-phase">
                  <span className="phase-icon">🌑</span>
                  <div>
                    <span className="phase-type">Next New Moon</span>
                    <span className="phase-date">
                      {new Date(moonData.next_new_moon).toLocaleDateString('en-GB')}
                    </span>
                  </div>
                </div>
              </div>

              <button onClick={fetchMoonData} className="refresh-button">
                🔄 Refresh
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
