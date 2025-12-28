import { useNavigate } from "react-router-dom";

function LandingPage() {
  const navigate = useNavigate();

  return (
    <div className="page-center">
      <h1>Warranty Claim Assistant</h1>

      <div className="button-row">
        <button onClick={() => navigate("/auth/user")}>
          User
        </button>

        <button onClick={() => navigate("/auth/admin")}>
          Admin
        </button>
      </div>
    </div>
  );
}

export default LandingPage;
