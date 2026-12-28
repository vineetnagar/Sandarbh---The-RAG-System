import Style from "./NavBar.module.css";
import Button from "../Button/Button";
function NavBar() {
  return (
    <div className={Style.navbar}>
      <div className={Style.navbar_container}>
        <div className={Style.navbar_container_brand}>
          <div className={Style.navbar_container_brand_logo}>
            <h3>S</h3>
          </div>
          <div className={Style.navbar_container_brand_name}>
            <h2>Sandarbh</h2>
          </div>
        </div>

        <div className={Style.navbar_container_links}>
          <a href="">Home</a>
          <a href="">Features</a>
          <a href="">How it Works</a>
          <a href="">About</a>
        </div>

        <div className={Style.navbar_container_buttons}>
          <Button btnName="Get Started" />
        </div>
      </div>
    </div>
  );
}

export default NavBar;
