import React, { useState } from "react";

function InputBar({ onSend }) {
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input) return;
    onSend(input);
    setInput("");
  };

  return (
    <div style={{ display: "flex", gap: "10px" }}>
      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Talk to Jarvis..."
        onKeyDown={(e) => e.key === "Enter" && handleSend()} // 🔥 ENTER SUPPORT
        style={{ flex: 1 }}
      />
      <button onClick={handleSend}>Send</button>
    </div>
  );
}

export default InputBar;