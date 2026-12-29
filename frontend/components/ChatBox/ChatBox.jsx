import { useState, useRef, useEffect } from "react";
import Style from "./ChatBox.module.css";

function ChatBox({ variant = "card" }) {
  const [messages, setMessages] = useState([
    { id: 1, sender: "user", message: "What is Machine Learning?" },
    {
      id: 2,
      sender: "ai",
      message:
        "Machine Learning is a branch of AI that allows computers to learn patterns from data and make predictions.",
    },
  ]);

  const [input, setInput] = useState("");
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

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
    <div className={Style.chatbox}>
      <div className={Style.chatbox_container}>
        <div
          className={`${Style.dashboard_container_right_main_chatBox} ${Style[variant]}`}
        >
          <div className={Style.dashboard_container_right_main_chatBox_heading}>
            <div className={Style.inner}>
              <h3>Sandarbh AI</h3>
              <p>Ask questions about your documents</p>
            </div>
          </div>

          <div
            className={
              Style.dashboard_container_right_main_chatBox_chatMessages
            }
          >
            <div className={`${Style.inner} ${Style.messageList}`}>
              {messages.map((item) => (
                <div
                  key={item.id}
                  className={
                    item.sender === "user" ? Style.userMessage : Style.aiMessage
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
              <div ref={messagesEndRef} />
            </div>
          </div>

          <div
            className={Style.dashboard_container_right_main_chatBox_chatInput}
          >
            <div className={`${Style.inner} ${Style.inputRow}`}>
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
  );
}

export default ChatBox;
