import { useNavigate } from "react-router-dom";

function UserAuth() {
  const navigate = useNavigate();

  return (
    <div className="page-center">
      <div className="auth-card">
        <h2>User Login</h2>

        <input placeholder="Email" />
        <input type="password" placeholder="Password" />

        <button onClick={() => navigate("/chat")}>
          Login
        </button>
      </div>
    </div>
  );
}

export default UserAuth;
