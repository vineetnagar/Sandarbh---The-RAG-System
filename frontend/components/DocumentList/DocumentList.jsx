import { useState } from "react";
import Style from "./DocumentList.module.css";

function DocumentList() {
  return (
    <div className={Style.documentList}>
      <div className={Style.documentList_container}>
        <div className={Style.document_container_right_main_documentBox}>
          <div
            className={Style.document_container_right_main_documentBox_heading}
          >
            <h4>All Documents</h4>

            <div
              className={
                Style.document_container_right_main_documentBox_heading_statusSelectors
              }
            >
              <div
                className={
                  Style.document_container_right_main_documentBox_heading_statusSelectors_box
                }
              >
                <p>All</p>
              </div>
              <div
                className={
                  Style.document_container_right_main_documentBox_heading_statusSelectors_box
                }
              >
                <p>Ready</p>
              </div>
              <div
                className={
                  Style.document_container_right_main_documentBox_heading_statusSelectors_box
                }
              >
                <p>Failed</p>
              </div>
            </div>
          </div>

          <div
            className={
              Style.document_container_right_main_documentBox_documentHeading
            }
          >
            <p>Name</p>
            <p>Status</p>
            <p>Pages</p>
            <p>Actions</p>
          </div>

          <div
            className={
              Style.document_container_right_main_documentBox_mainDocument
            }
          >
            <div
              className={
                Style.document_container_right_main_documentBox_mainDocument_name
              }
            >
              <h3>Introduction to AI notes.pdf</h3>
              <p>Uploaded today, 10:12</p>
            </div>

            <div
              className={
                Style.document_container_right_main_documentBox_mainDocument_status
              }
            >
              <span className="badge rounded-pill text-bg-success">
                Success
              </span>
            </div>

            <div
              className={
                Style.document_container_right_main_documentBox_mainDocument_pages
              }
            >
              <p>5</p>
            </div>

            <div
              className={
                Style.document_container_right_main_documentBox_mainDocument_delete
              }
            >
              <p>Delete</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default DocumentList;
