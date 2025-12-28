import { useEffect, useState } from "react";
import { fetchClaims } from "../api/adminApi";

function AdminDashboard() {
  const [claims, setClaims] = useState([]);

  useEffect(() => {
    fetchClaims().then(setClaims);
  }, []);

  return (
    <div className="admin-container">
      <h2>Pending Warranty Claims</h2>

      <table>
        <thead>
          <tr>
            <th>Device</th>
            <th>Serial</th>
            <th>Issue</th>
            <th>Status</th>
            <th>Date</th>
          </tr>
        </thead>

        <tbody>
          {claims.map(c => (
            <tr key={c.id}>
              <td>{c.brand} {c.model}</td>
              <td>{c.serial_number}</td>
              <td>{c.issue_description}</td>
              <td>{c.claim_status}</td>
              <td>{c.created_at}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default AdminDashboard;
