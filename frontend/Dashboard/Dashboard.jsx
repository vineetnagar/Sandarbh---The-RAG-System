import React, { useState } from "react";
import Style from "./Dashboard.module.css";
import SideBar from "../components/SideBar/SideBar";

function Dashboard() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: "user",
      message: "What is Machine Learning?",
    },
    {
      id: 2,
      sender: "ai",
      message:
        "Machine Learning is a branch of AI that allows computers to learn patterns from data and make predictions.",
    },
  ]);

  const [input, setInput] = useState("");

  const sendMessage = () => {
    if (!input.trim()) return;

    const newMessage = {
      id: Date.now(),
      sender: "user",
      message: input.trim(),
    };

    setMessages((previousMessages) => [...previousMessages, newMessage]);

    setInput("");
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") {
      sendMessage();
    }
  };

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
            <div className={Style.dashboard_container_right_main_documentBox}>
              <div
                className={
                  Style.dashboard_container_right_main_documentBox_heading
                }
              >
                <h4>All Documents</h4>

                <div
                  className={
                    Style.dashboard_container_right_main_documentBox_heading_statusSelectors
                  }
                >
                  <div
                    className={
                      Style.dashboard_container_right_main_documentBox_heading_statusSelectors_box
                    }
                  >
                    <p>All</p>
                  </div>
                  <div
                    className={
                      Style.dashboard_container_right_main_documentBox_heading_statusSelectors_box
                    }
                  >
                    <p>Ready</p>
                  </div>
                  <div
                    className={
                      Style.dashboard_container_right_main_documentBox_heading_statusSelectors_box
                    }
                  >
                    <p>Failed</p>
                  </div>
                </div>
              </div>

              <div
                className={
                  Style.dashboard_container_right_main_documentBox_documentHeading
                }
              >
                <p>Name</p>
                <p>Status</p>
                <p>Pages</p>
                <p>Actions</p>
              </div>

              <div
                className={
                  Style.dashboard_container_right_main_documentBox_mainDocument
                }
              >
                <div
                  className={
                    Style.dashboard_container_right_main_documentBox_mainDocument_name
                  }
                >
                  <h3>Introduction to AI notes.pdf</h3>
                  <p>Uploaded today, 10:12</p>
                </div>

                <div
                  className={
                    Style.dashboard_container_right_main_documentBox_mainDocument_status
                  }
                >
                  <span className="badge rounded-pill text-bg-success">
                    Success
                  </span>
                </div>

                <div
                  className={
                    Style.dashboard_container_right_main_documentBox_mainDocument_pages
                  }
                >
                  <p>5</p>
                </div>

                <div
                  className={
                    Style.dashboard_container_right_main_documentBox_mainDocument_delete
                  }
                >
                  <p>Delete</p>
                </div>
              </div>
            </div>

            <div className={Style.dashboard_container_right_main_chatBox}>
              <div
                className={Style.dashboard_container_right_main_chatBox_heading}
              >
                <div>
                  <h3>Sandarbh AI</h3>
                  <p>Ask questions about your documents</p>
                </div>
              </div>

              <div
                className={
                  Style.dashboard_container_right_main_chatBox_chatMessages
                }
              >
                {messages.map((item) => (
                  <div
                    key={item.id}
                    className={
                      item.sender === "user"
                        ? Style.userMessage
                        : Style.aiMessage
                    }
                  >
                    {item.sender === "ai" && (
                      <div className={Style.aiAvatar}>S</div>
                    )}

                    <div
                      className={
                        Style.dashboard_container_right_main_chatBox_messageContent
                      }
                    >
                      <p>{item.message}</p>
                    </div>
                  </div>
                ))}
              </div>

              <div
                className={
                  Style.dashboard_container_right_main_chatBox_chatInput
                }
              >
                <input
                  type="text"
                  placeholder="Ask something about your documents..."
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyDown={handleKeyDown}
                />

                <button onClick={sendMessage}>Send</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
