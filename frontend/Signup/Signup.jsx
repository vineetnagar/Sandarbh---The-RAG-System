import { useState } from "react";
import Style from "./SignUp.module.css";
import Button from "../components/Button/Button";
import api from "../services/api";
function Signup() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: "",
  });
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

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
      const response = await api.post("/auth/signup", formData);

      setMessage(`Welcome ${response.data.name}! Account created`);

      setFormData({
        name: "",
        email: "",
        password: "",
      });
    } catch (error) {
      setMessage(error.response?.data?.detail || "Signup failed");
    } finally {
      setLoading(false);
    }
  };
  return (
    <div className={Style.signup}>
      <div className={Style.signup_container_heading}>
        <h3>S</h3>
        <h2>Sandarbh</h2>
      </div>
      <div className={Style.signup_container}>
        <div className={Style.signup_container_left}>
          <div className={Style.signup_container_left_heading}>
            <h2>Question what's next</h2>
            <p>Your thinking partner for big ambitions</p>
          </div>

          <form
            className={Style.signup_container_left_form}
            onSubmit={handleSubmit}
          >
            <div className="mb-3">
              <input
                type="text"
                className="form-control"
                name="name"
                value={formData.name}
                onChange={handleChange}
                placeholder="Alex Patrik"
                required
              />
            </div>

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

            <button type="submit" disabled={loading}>
              {loading ? "Creating account..." : "Sign Up"}
            </button>

            <p>{message}</p>
          </form>
        </div>

        <div className={Style.signup_container_right}>
          <div class="d-flex flex-column h-100 p-5 pb-3 text-white text-shadow-1">
            {" "}
            <h3 class="pt-5 mt-5 mb-4 display-6 lh-1 fw-bold">
              Short title, long jacket
            </h3>{" "}
            <ul class="d-flex list-unstyled mt-auto">
              {" "}
              <li class="me-auto">
                {" "}
                <img
                  src="https://github.com/twbs.png"
                  alt="Bootstrap"
                  width="32"
                  height="32"
                  class="rounded-circle border border-white"
                />{" "}
              </li>{" "}
              <li class="d-flex align-items-center me-3">
                {" "}
                <svg
                  class="bi me-2"
                  width="1em"
                  height="1em"
                  role="img"
                  aria-label="Location"
                >
                  <use xlink:href="#geo-fill"></use>
                </svg>{" "}
                <small>Earth</small>{" "}
              </li>{" "}
              <li class="d-flex align-items-center">
                {" "}
                <svg
                  class="bi me-2"
                  width="1em"
                  height="1em"
                  role="img"
                  aria-label="Duration"
                >
                  <use xlink:href="#calendar3"></use>
                </svg>{" "}
                <small>3d</small>{" "}
              </li>{" "}
            </ul>{" "}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Signup;
