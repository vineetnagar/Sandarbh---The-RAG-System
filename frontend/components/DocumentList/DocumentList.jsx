import { useState } from "react";
import Style from "./DocumentList.module.css";

function DocumentList({ DocumentItems }) {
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

          {DocumentItems.length > 0 ? (
            DocumentItems.map((item, index) => (
              <div
                className={
                  Style.document_container_right_main_documentBox_mainDocument
                }
                key={index}
              >
                <div
                  className={
                    Style.document_container_right_main_documentBox_mainDocument_name
                  }
                >
                  <h3>{item.name}</h3>
                  <p>{item.uploadedOn}</p>
                </div>

                <div
                  className={
                    Style.document_container_right_main_documentBox_mainDocument_status
                  }
                >
                  <span
                    className={`badge rounded-pill ${
                      item.status === "Ready"
                        ? "bg-success"
                        : item.status === "Processing"
                          ? "bg-primary"
                          : item.status === "Queued"
                            ? "bg-warning text-dark"
                            : "bg-danger"
                    }`}
                  >
                    {item.status}
                  </span>
                </div>

                <div
                  className={
                    Style.document_container_right_main_documentBox_mainDocument_pages
                  }
                >
                  <p>{item.pages}</p>
                </div>

                <div
                  className={
                    Style.document_container_right_main_documentBox_mainDocument_delete
                  }
                >
                  <p>{item.Actions}</p>
                </div>
              </div>
            ))
          ) : (
            <div className={Style.emptyDocument}>
              <h3>No documents found</h3>
              <p>Please upload a document to get started.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default DocumentList;
