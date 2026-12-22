import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import { ThemeProvider } from './context/ThemeContext';
import Homepage from './components/Homepage';
import UserDashboard from './components/UserDashboard';
import AdminDashboard from './components/AdminDashboard';
import InvestmentsPage from './components/InvestmentsPage';
import SavingsPage from './components/SavingsPage';
import ChatPage from './components/ChatPage';
import LoansPage from './components/LoansPage';
import './App.css';

function App() {
  return (
    <AuthProvider>
      <ThemeProvider>
        <Router>
          <div className="App">
            <div className="demo-notice" role="note">
              Demo project, not a real bank. Use made-up details only: no real Aadhaar number, password or PIN.
            </div>
            <Routes>
              <Route path="/" element={<Homepage />} />
              <Route path="/user-dashboard" element={<UserDashboard />} />
              <Route path="/admin-dashboard" element={<AdminDashboard />} />
              <Route path="/investments" element={<InvestmentsPage />} />
              <Route path="/savings" element={<SavingsPage />} />
              <Route path="/chat" element={<ChatPage />} />
              <Route path="/loans" element={<LoansPage />} />
            </Routes>
          </div>
        </Router>
      </ThemeProvider>
    </AuthProvider>
  );
}

export default App;