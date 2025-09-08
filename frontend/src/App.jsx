
import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import HomePage from './pages/HomePage';
import FormPage from './pages/FormPage';
import PingPage from './pages/PingPage';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import ActivatePage from './pages/ActivatePage';
import './App.css';

function App() {
  const [token, setToken] = useState(() => localStorage.getItem('token'));

  const handleLogin = (token) => {
    setToken(token);
    localStorage.setItem('token', token);
  };

  const handleLogout = () => {
    setToken(null);
    localStorage.removeItem('token');
  };

    return (
    <Router>
      <nav style={{ marginBottom: 20 }}>
        <Link to="/" style={{ marginRight: 10 }}>Home</Link>
        <Link to="/form" style={{ marginRight: 10 }}>Form</Link>
        <Link to="/ping" style={{ marginRight: 10 }}>Ping</Link>
        <Link to="/login" style={{ marginRight: 10 }}>Login</Link>
        <Link to="/register" style={{ marginRight: 10 }}>Register</Link>
          <Link to="/activate" style={{ marginRight: 10 }}>Activate</Link>
        {token && <button onClick={handleLogout} style={{ marginLeft: 10 }}>Logout</button>}
      </nav>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/form" element={<FormPage token={token} />} />
        <Route path="/ping" element={<PingPage token={token} />} />
        <Route path="/login" element={<LoginPage onLogin={handleLogin} />} />
        <Route path="/register" element={<RegisterPage />} />
    <Route path="/activate/:activationCode" element={<ActivatePage />} />
      </Routes>
    </Router>
  );
}

export default App;
