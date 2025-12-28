function ClaimTable({ claims, onAction }) {
  return (
    <table style={styles.table}>
      <thead>
        <tr>
          <th>ID</th>
          <th>Device</th>
          <th>Serial</th>
          <th>Issue</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        {claims.map((c) => (
          <tr key={c.id}>
            <td>{c.id}</td>
            <td>{c.brand} {c.model}</td>
            <td>{c.serial_number}</td>
            <td>{c.issue_description}</td>
            <td>
              <span style={statusStyle(c.claim_status)}>
                {c.claim_status}
              </span>
            </td>
            <td>
              <button
                style={styles.approve}
                onClick={() => onAction(c.id, "APPROVED")}
              >
                Approve
              </button>
              <button
                style={styles.reject}
                onClick={() => onAction(c.id, "REJECTED")}
              >
                Reject
              </button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

const styles = {
  table: {
    width: "100%",
    borderCollapse: "collapse",
    background: "white"
  },
  approve: {
    background: "#4CAF50",
    color: "white",
    marginRight: "8px"
  },
  reject: {
    background: "#D9534F",
    color: "white"
  }
};

const statusStyle = (status) => ({
  color:
    status === "APPROVED"
      ? "green"
      : status === "REJECTED"
      ? "red"
      : "#555",
  fontWeight: "bold"
});

export default ClaimTable;
