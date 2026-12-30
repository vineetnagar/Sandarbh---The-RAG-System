import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import Style from "./Login.module.css";

function Login() {
  const [formData, setFormData] = useState({
    email: "",
    password: "",
  });

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const navigate = useNavigate();

  const handleChange = (event) => {
    const { name, value } = event.target;

    setFormData({
      ...formData,
      [name]: value,
    });
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    setLoading(true);
    setMessage("");

    try {
      const response = await api.post("/auth/login", formData);

      setMessage("Login successful!");
      setFormData({
        email: "",
        password: "",
      });

      navigate("/dashboard", { replace: true });
    } catch (error) {
      setMessage(error.response?.data?.detail || "Login failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={Style.login}>
      <div className={Style.login_container_heading}>
        <h3>S</h3>
        <h2>Sandarbh</h2>
      </div>

      <div className={Style.login_container}>
        <div className={Style.login_container_left}>
          <div className={Style.login_container_left_heading}>
            <h2>Question what's next</h2>
            <p>Your thinking partner for big ambitions</p>
          </div>

          <form
            className={Style.login_container_left_form}
            onSubmit={handleSubmit}
          >
            <div className="mb-3">
              <input
                type="email"
                className="form-control"
                name="email"
                value={formData.email}
                onChange={handleChange}
                placeholder="Alex@example.com"
                required
              />
            </div>

            <input
              type="password"
              className="form-control"
              name="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="Password"
              required
            />

            <button
              type="submit"
              className="btn btn-primary"
              disabled={loading}
            >
              {loading ? "Logging in..." : "Login"}
            </button>

            {message && <p>{message}</p>}
          </form>
        </div>

        <div className={Style.login_container_right}></div>
      </div>
    </div>
  );
}

export default Login;
