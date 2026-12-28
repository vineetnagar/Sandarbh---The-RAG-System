import React from "react";
import Style from "./SignUp.module.css";
import Button from "../components/Button/Button";
function Signup() {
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

          <div className={Style.signup_container_left_form}>
            <div class="mb-3">
              <input
                type="name"
                class="form-control"
                id="exampleFormControlInput1"
                placeholder="Alex Patrik"
              />
            </div>
            <div class="mb-3">
              <input
                type="email"
                class="form-control"
                id="exampleFormControlInput1"
                placeholder="Alex@example.com"
              />
            </div>
            <input
              type="password"
              id="inputPassword5"
              class="form-control"
              aria-describedby="passwordHelpBlock"
              placeholder="Password......."
            />
            <button type="button" class="btn btn-primary ">
              Sign Up
            </button>
            <div id="passwordHelpBlock" class="form-text">
              ---------------------------------OR-----------------------------------
            </div>{" "}
            <button
              class="w-100 py-2 mb-2 btn btn-outline-secondary rounded-3"
              type="submit"
            >
              {" "}
              <svg class="bi me-1" width="16" height="16" aria-hidden="true">
                <use xlink:href="#google"></use>
              </svg>
              Continue with Google
            </button>
          </div>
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
