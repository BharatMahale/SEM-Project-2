export default function ChatBox({ messages }) {
  return (
    <div>
      {messages.map((msg, i) => (
        <div
          key={i}
          style={{
            textAlign: msg.sender === "user" ? "right" : "left",
            marginBottom: "10px"
          }}
        >
          <div
            style={{
              display: "inline-block",
              padding: "10px 15px",
              borderRadius: "20px",
              background:
                msg.sender === "user"
                  ? "rgba(0,150,255,0.2)"
                  : "rgba(0,255,200,0.1)",
              border: "1px solid rgba(0,255,255,0.3)"
            }}
          >
            {msg.text}
          </div>
        </div>
      ))}
    </div>
  );
}