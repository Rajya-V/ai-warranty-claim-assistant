function ChatWindow({ messages }) {
  return (
    <div style={styles.box}>
      {messages.map((m, i) => (
        <div
          key={i}
          style={{
            ...styles.msg,
            alignSelf: m.role === "user" ? "flex-end" : "flex-start",
            background:
              m.role === "user" ? "var(--bg-dark)" : "var(--white)",
            color: m.role === "user" ? "white" : "var(--text-dark)"
          }}
        >
          {m.text}
        </div>
      ))}
    </div>
  );
}

const styles = {
  box: {
    height: "70vh",
    background: "var(--bg-mid)",
    padding: "15px",
    borderRadius: "10px",
    overflowY: "auto",
    display: "flex",
    flexDirection: "column",
    gap: "10px"
  },
  msg: {
    padding: "10px 14px",
    borderRadius: "8px",
    maxWidth: "70%"
  }
};

export default ChatWindow;
