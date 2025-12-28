import { useNavigate } from "react-router-dom";

function AdminLogin() {
  const navigate = useNavigate();

  return (
    <div className="page-center">
      <div className="auth-card">
        <h2>Admin Login</h2>

        <input placeholder="Admin Email" />
        <input type="password" placeholder="Password" />

        <button onClick={() => navigate("/admin/dashboard")}>
          Login
        </button>
      </div>
    </div>
  );
}

export default AdminLogin;
