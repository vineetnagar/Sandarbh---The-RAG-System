import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import SignUp from "../Signup/Signup";
import Login from "../Login/Login";
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/signup" element={<SignUp />} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
