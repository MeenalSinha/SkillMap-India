import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Onboarding from './components/Onboarding';
import Dashboard from './components/Dashboard';
import RegionalDemand from './components/RegionalDemand';
import Recommendations from './components/Recommendations';
import Chat from './components/Chat';
import './index.css';

function App() {
  const [currentUser, setCurrentUser] = useState(null);

  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Routes>
          <Route 
            path="/" 
            element={
              currentUser ? (
                <Navigate to="/dashboard" replace />
              ) : (
                <Onboarding onComplete={setCurrentUser} />
              )
            } 
          />
          <Route 
            path="/dashboard" 
            element={
              currentUser ? (
                <Dashboard user={currentUser} />
              ) : (
                <Navigate to="/" replace />
              )
            } 
          />
          <Route 
            path="/regional-demand" 
            element={
              currentUser ? (
                <RegionalDemand user={currentUser} />
              ) : (
                <Navigate to="/" replace />
              )
            } 
          />
          <Route 
            path="/recommendations" 
            element={
              currentUser ? (
                <Recommendations user={currentUser} />
              ) : (
                <Navigate to="/" replace />
              )
            } 
          />
          <Route 
            path="/chat" 
            element={
              currentUser ? (
                <Chat user={currentUser} />
              ) : (
                <Navigate to="/" replace />
              )
            } 
          />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
