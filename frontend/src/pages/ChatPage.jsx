import { useEffect, useState } from "react";
import { sendMessage } from "../api/chatApi";

function ChatPage() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [lastClaimId, setLastClaimId] = useState(null);

  const userId = "test_user";

  useEffect(() => {
    sendMessage(userId, "__INIT__").then(res => {
      setMessages([{ role: "bot", text: res.message || res.response }]);
    });
  }, []);

  const send = async () => {
    if (!input.trim()) return;

    setMessages(prev => [...prev, { role: "user", text: input }]);

    const res = await sendMessage(userId, input);

    // store claim id if present
    if (res.claim_id) {
      setLastClaimId(res.claim_id);
    }

    setMessages(prev => [
      ...prev,
      { role: "bot", text: res.message || res.response }
    ]);

    setInput("");
  };

  const checkStatus = async () => {
    if (!lastClaimId) return;

    const res = await fetch(
      `http://127.0.0.1:8000/api/claims/${lastClaimId}/status`
    );
    const data = await res.json();

    alert(`Current Claim Status: ${data.status}`);
  };

  return (
    <div className="chat-container">
      <h2>Warranty Claim Assistant</h2>

      <div className="chat-box">
        {messages.map((m, i) => (
          <div key={i} className={`chat-msg ${m.role}`}>
            {m.text.split("\n").map((line, idx) => (
              <div key={idx}>{line}</div>
            ))}
          </div>
        ))}
      </div>

      {lastClaimId && (
        <button className="status-btn" onClick={checkStatus}>
          Check Status
        </button>
      )}

      <div className="chat-input">
        <input
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="Type your message..."
        />
        <button onClick={send}>Send</button>
      </div>
    </div>
  );
}

export default ChatPage;
