import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import SignUp from "../Signup/Signup";
import Login from "../Login/Login";
import Dashboard from "../Dashboard/Dashboard";
import Document from "../Document/Document";
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/signup" element={<SignUp />} />
        <Route path="/login" element={<Login />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/document" element={<Document />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
