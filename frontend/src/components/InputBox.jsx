function InputBox({ value, onChange, onSend }) {
  return (
    <div style={styles.row}>
      <input
        value={value}
        onChange={e => onChange(e.target.value)}
        placeholder="Type your message..."
      />
      <button onClick={onSend}>Send</button>
    </div>
  );
}

const styles = {
  row: {
    display: "flex",
    gap: "10px",
    marginTop: "10px"
  }
};

export default InputBox;
















