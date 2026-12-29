import React from "react";
import Style from "./ChatPage.module.css";
import ChatBox from "../components/ChatBox/ChatBox";
import SideBar from "../components/SideBar/SideBar";

function ChatPage() {
  return (
    <div className={Style.chatpage}>
      <div className={Style.chatpage_container}>
        <div className={Style.chatpage_container_left}>
          <SideBar />
        </div>
        <div className={Style.chatpage_container_right}>
          <ChatBox variant="page" />
        </div>
      </div>
    </div>
  );
}

export default ChatPage;
