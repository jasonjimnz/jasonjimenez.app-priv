import React, { useState } from 'react';


const PingPage = () => {
  const [pingResponse, setPingResponse] = useState(null);
  const [input, setInput] = useState('');

  const backendUrl = import.meta.env.VITE_BACKEND_URL;
  const handlePing = async () => {
    try {
      const res = await fetch(`${backendUrl}/ping`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ping: input }),
      });
      const data = await res.json();
      setPingResponse(data);
    } catch (err) {
      setPingResponse({ error: 'Error calling ping endpoint' });
    }
  };

  return (
    <div>
      <h1>Ping Backend</h1>
      <input
        type="text"
        value={input}
        onChange={e => setInput(e.target.value)}
        placeholder="Enter ping value"
        style={{ marginRight: 8 }}
      />
      <button onClick={handlePing}>Ping</button>
      {pingResponse && (
        <pre>{JSON.stringify(pingResponse, null, 2)}</pre>
      )}
    </div>
  );
};

export default PingPage;
