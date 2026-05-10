import React, { useState } from "react";
import InputBar from "./components/InputBar";
import "./App.css";

function App() {
  const [messages, setMessages] = useState([]);
  const [thinking, setThinking] = useState(false);

  const speak = (text) => {
    const speech = new SpeechSynthesisUtterance(text);
    speech.rate = 1;
    speech.pitch = 0.9;
    window.speechSynthesis.speak(speech);
  };

  const sendMessage = async (text) => {
    if (!text) return;

    const newMessages = [...messages, { role: "user", text }];
    setMessages(newMessages);

    setThinking(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: text }),
      });

      const data = await res.json();
      speak(data.response);

      setMessages([
        ...newMessages,
        { role: "jarvis", text: data.response },
      ]);
    }
    catch (err) {
      setMessages([...newMessages, { role: "jarvis", text: "Error connecting to Jarvis" }]);
    }

    setThinking(false);
  };

  return (
    <div className="app-container">

      {/* LEFT CHAT */}
      <div className="chat-panel">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.text}
          </div>
        ))}
      </div>

      {/* CENTER CORE (PLACEHOLDER) */}
      <div className="core-panel">
        <div className="core-circle">
          <div style={{
            width: "100%",
            height: "100%",
            borderRadius: "50%",
            background: thinking
              ? "radial-gradient(circle, orange, transparent)"
              : "radial-gradient(circle, cyan, transparent)",
            boxShadow: thinking
              ? "0 0 60px orange"
              : "0 0 30px cyan",
            transition: "0.3s"
          }} />
        </div>
      </div>
      
      {thinking && <p style={{ color: "orange" }}>PROCESSING...</p>}

      {/* RIGHT CONTROLS */}
      <div className="control-panel">
        <InputBar onSend={sendMessage} />
        {thinking && <p className="thinking">🧠 Jarvis is thinking...</p>}
      </div>

    </div>
  );
}

export default App;