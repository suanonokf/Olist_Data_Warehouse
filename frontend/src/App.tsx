import React from 'react';
import PredictionForm from './components/PredictionForm';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <div className="header-content">
          <h1>Olist Logistics AI</h1>
          <p>Predicting freight values with Machine Learning</p>
        </div>
      </header>
      <main>
        <PredictionForm />
      </main>
      <footer className="App-footer">
        <p>&copy; 2026 Olist Data Warehouse Project</p>
      </footer>
    </div>
  );
}

export default App;
