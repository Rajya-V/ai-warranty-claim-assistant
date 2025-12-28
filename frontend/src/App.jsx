import { BrowserRouter, Routes, Route } from "react-router-dom";

import LandingPage from "./pages/LandingPage";
import UserAuth from "./pages/UserAuth";
import AdminLogin from "./pages/AdminLogin";
import ChatPage from "./pages/ChatPage";
import AdminDashboard from "./pages/AdminDashboard";

import "./styles/main.css";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Landing */}
        <Route path="/" element={<LandingPage />} />

        {/* User flow */}
        <Route path="/auth/user" element={<UserAuth />} />
        <Route path="/chat" element={<ChatPage />} />

        {/* Admin flow */}
        <Route path="/auth/admin" element={<AdminLogin />} />
        <Route path="/admin/dashboard" element={<AdminDashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
