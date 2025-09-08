import React, { useState } from 'react';
import { useParams } from 'react-router-dom';

const ActivatePage = () => {
  const [email, setEmail] = useState('');
  const { activationCode } = useParams();
  const [message, setMessage] = useState(null);
  const [error, setError] = useState(null);

  const backendUrl = import.meta.env.VITE_BACKEND_URL;
  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    setMessage(null);
    try {
      const res = await fetch(`${backendUrl}/auth/activate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, activation_code: activationCode }),
      });
      const data = await res.json();
      if (res.ok) {
        setMessage('Account activated! You can now log in.');
      } else {
        setError(data.detail || 'Activation failed');
      }
    } catch (err) {
      setError('Error connecting to backend');
    }
  };

  return (
    <div>
      <h1>Activate Account</h1>
      <form onSubmit={handleSubmit}>
        <input type="email" value={email} onChange={e => setEmail(e.target.value)} placeholder="Email" required />
        <div>Activation code: <b>{activationCode}</b></div>
        <button type="submit">Activate</button>
      </form>
      {message && <div style={{color:'green'}}>{message}</div>}
      {error && <div style={{color:'red'}}>{error}</div>}
    </div>
  );
};

export default ActivatePage;
