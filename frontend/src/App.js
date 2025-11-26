import React, { useState } from 'react';
import './App.css';

// A single result card component
const ResultCard = ({ result }) => {
  const copyToClipboard = () => {
    navigator.clipboard.writeText(result.url);
    // Optional: show a notification that text was copied
  };

  return (
    <div className={`result-item ${result.qualification}`}>
      <h3><a href={result.url} target="_blank" rel="noopener noreferrer">{result.name}</a></h3>
      <p className="snippet">{result.snippet}</p>
      <div className="summary">
        <strong>Summary:</strong> {result.summary}
      </div>
      <div className="result-footer">
        <div className="qualification">
          <strong>Qualification:</strong> {result.qualification}
        </div>
        <button onClick={copyToClipboard} className="copy-button">Copy Link</button>
      </div>
    </div>
  );
};

// Accordion component for each template
const AnalysisAccordion = ({ analysisItem }) => {
  const [isOpen, setIsOpen] = useState(true);
  const [showRejected, setShowRejected] = useState(false);

  const riskResults = analysisItem.results.filter(r => r.qualification === 'Risk');
  const noRiskResults = analysisItem.results.filter(r => r.qualification === 'NoRisk');

  return (
    <div className="accordion-item">
      <div className="accordion-header" onClick={() => setIsOpen(!isOpen)}>
        <span>{analysisItem.template_name}</span>
        <div className="header-right">
          {analysisItem.has_risk && <span className="risk-badge">Risk Flagged</span>}
          <span className={`accordion-icon ${isOpen ? 'open' : ''}`}>▼</span>
        </div>
      </div>
      {isOpen && (
        <div className="accordion-content">
          <p><strong>Generated Search Query:</strong> {analysisItem.query}</p>

          {riskResults.map((result, index) => (
            <ResultCard key={`risk-${index}`} result={result} />
          ))}

          {noRiskResults.length > 0 && (
            <div className="rejected-toggle">
              <button onClick={() => setShowRejected(!showRejected)}>
                {showRejected ? 'Hide' : 'Show'} {noRiskResults.length} Rejected Items
              </button>
            </div>
          )}

          {showRejected && noRiskResults.map((result, index) => (
            <ResultCard key={`norisk-${index}`} result={result} />
          ))}
        </div>
      )}
    </div>
  );
};


function App() {
  const [address, setAddress] = useState('123 Main St, Anytown, USA');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleAnalyze = async () => {
    setLoading(true);
    setError('');
    setAnalysis(null);
    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ address }),
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const data = await response.json();
      // Assuming the new structure is { "analysis": [...] }
      setAnalysis(data.analysis);
    } catch (e) {
      setError(`Failed to fetch analysis: ${e.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Weak Risk Signal Detector</h1>
      </header>
      <main>
        <div className="analysis-form">
          <input
            type="text"
            value={address}
            onChange={(e) => setAddress(e.target.value)}
            placeholder="Enter address"
            disabled={loading}
          />
          <button onClick={handleAnalyze} disabled={loading}>
            {loading ? 'Analyzing...' : 'Analyze Address'}
          </button>
        </div>

        {error && <div className="error-message">{error}</div>}

        {analysis && (
          <div className="results-container">
            <h2>Analysis for: {address}</h2>
            <div className="accordion-container">
              {analysis.map((item, index) => (
                <AnalysisAccordion key={index} analysisItem={item} />
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;

