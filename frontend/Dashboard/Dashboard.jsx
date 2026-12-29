import React, { useState } from "react";
import Style from "./Dashboard.module.css";
import SideBar from "../components/SideBar/SideBar";
import DocumentList from "../components/DocumentList/DocumentList";
import ChatBox from "../components/ChatBox/ChatBox";

function Dashboard() {
  return (
    <div className={Style.dashboard}>
      <div className={Style.dashboard_container}>
        <div className={Style.dashboard_container_left}>
          <SideBar />
        </div>

        <div className={Style.dashboard_container_right}>
          <div className={Style.dashboard_container_right_heading}>
            <p>Workspace/Notes</p>
            <h2>Documents</h2>
          </div>

          <div className={Style.dashboard_container_right_status}>
            <div className={Style.dashboard_container_right_status_cards}>
              <p>Ready</p>
              <h2>6</h2>
            </div>
            <div className={Style.dashboard_container_right_status_cards}>
              <p>Processing</p>
              <h2>1</h2>
            </div>
            <div className={Style.dashboard_container_right_status_cards}>
              <p>Queued</p>
              <h2>1</h2>
            </div>
            <div className={Style.dashboard_container_right_status_cards}>
              <p>Failed</p>
              <h2>1</h2>
            </div>
          </div>

          <div className={Style.dashboard_container_right_main}>
            <DocumentList />

            <ChatBox />
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
