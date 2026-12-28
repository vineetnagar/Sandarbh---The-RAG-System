import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import SignUp from "../Signup/Signup";
import Login from "../Login/Login";
import Dashboard from "../Dashboard/Dashboard";
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/signup" element={<SignUp />} />
        <Route path="/login" element={<Login />} />
        <Route path="/dashboard" element={<Dashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
