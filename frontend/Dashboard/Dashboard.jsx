import React, { useState, useRef } from "react";
import Style from "./Dashboard.module.css";
import SideBar from "../components/SideBar/SideBar";
import DocumentList from "../components/DocumentList/DocumentList";
import ChatBox from "../components/ChatBox/ChatBox";
import Button from "../components/Button/Button";

function Dashboard() {
  const fileInputRef = useRef(null);

  const [DocumentItems, setDocumentItems] = useState([]);

  const [selectedFile, setSelectedFile] = useState([]);

  const handleFileChange = (event) => {
    const files = Array.from(event.target.files);

    setSelectedFile(files);

    const newDocuments = files.map((file, index) => ({
      id: `${Date.now()}-${index}`,
      name: file.name,
      uploadedOn: "Selected just now",
      status: "Queued",
      pages: "-",
      Actions: "Delete",
      file: file,
    }));

    setDocumentItems((prevDocuments) => [...prevDocuments, ...newDocuments]);

    event.target.value = "";
  };

  return (
    <div className={Style.dashboard}>
      <div className={Style.dashboard_container}>
        <div className={Style.dashboard_container_left}>
          <SideBar />
        </div>

        <div className={Style.dashboard_container_right}>
          <div className={Style.dashboard_container_right_top}>
            <div className={Style.dashboard_container_right_top_heading}>
              <p>Workspace/Notes</p>
              <h2>Documents</h2>
            </div>

            <div
              className={Style.dashboard_container_right_top_heading_uploadBtn}
            >
              <Button
                type="button"
                handleClick={() => fileInputRef.current.click()}
                btnName="Choose Files"
              />

              <input
                type="file"
                ref={fileInputRef}
                onChange={handleFileChange}
                accept=".pdf"
                multiple
                hidden
              />
            </div>
          </div>

          <div className={Style.dashboard_container_right_status}>
            <div className={Style.dashboard_container_right_status_cards}>
              <p>Ready</p>
              <h2>
                {DocumentItems.filter((item) => item.status === "Ready").length}
              </h2>
            </div>

            <div className={Style.dashboard_container_right_status_cards}>
              <p>Processing</p>
              <h2>
                {
                  DocumentItems.filter((item) => item.status === "Processing")
                    .length
                }
              </h2>
            </div>

            <div className={Style.dashboard_container_right_status_cards}>
              <p>Queued</p>
              <h2>
                {
                  DocumentItems.filter((item) => item.status === "Queued")
                    .length
                }
              </h2>
            </div>

            <div className={Style.dashboard_container_right_status_cards}>
              <p>Failed</p>
              <h2>
                {
                  DocumentItems.filter((item) => item.status === "Failed")
                    .length
                }
              </h2>
            </div>
          </div>

          <div className={Style.dashboard_container_right_main}>
            <DocumentList DocumentItems={DocumentItems} />

            <ChatBox />
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
