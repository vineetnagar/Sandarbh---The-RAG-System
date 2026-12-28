import React from "react";
import { useState } from "react";
import { LuPanelLeftClose } from "react-icons/lu";
import Style from "./SideBar.module.css";

function SideBar() {
  const [workspaces, openWorkspaces] = useState();

  const openWorkspace = () => {
    if (!workspaces) {
      openWorkspace(True);
    } else {
      openWorkspaces(False);
    }
  };
  return (
    <div className={Style.SideBar}>
      <div className={Style.SideBar_container}>
        <div className={Style.SideBar_container_sidebar}>
          <div className={Style.SideBar_container_sidebar_heading}>
            <h3>S</h3>
            <h2>Sandarbh</h2>
            <div className={Style.SideBar_container_sidebar_closeIcon}>
              <LuPanelLeftClose />
            </div>
          </div>

          <div className={Style.SideBar_container_sidebar_workspacesList}>
            <h4>Workspaces</h4>

            <div
              className={Style.SideBar_container_sidebar_workspacesList_item}
            >
              <div
                className={
                  Style.SideBar_container_sidebar_workspacesList_item_box
                }
              >
                <p>Research notes</p>
                <p>8</p>
              </div>
            </div>
          </div>

          <div className={Style.SideBar_container_sidebar_accountDetail}>
            <div className={Style.SideBar_container_sidebar_accountDetail_dp}>
              <p>A</p>
            </div>
            <p>Alex Patrik</p>
            <div
              className={
                Style.SideBar_container_sidebar_accountDetail_logoutIcon
              }
            >
              X{" "}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
export default SideBar;
