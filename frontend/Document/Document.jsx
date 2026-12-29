import { useRef, useState } from "react";
import Style from "./Document.module.css";
import Sidebar from "../components/SideBar/SideBar";
import Button from "../components/Button/Button";
import DocumentList from "../components/DocumentList/DocumentList";
function Document() {
  const fileInputRef = useRef(null);
  const [selectedFile, setSelectedFile] = useState([]);
  const [progress, setProgress] = useState(25);

  const handleFileChange = (event) => {
    const files = Array.from(event.target.files);

    setSelectedFile(files);
  };
  return (
    <div className={Style.document}>
      <div className={Style.document_container}>
        <div className={Style.document_container_left}>
          <Sidebar />
        </div>

        <div className={Style.document_container_right}>
          <div className={Style.document_container_right_heading}>
            <small>Research notes / Document</small>
            <h4>Documents</h4>
          </div>

          <div className={Style.document_container_right_file_selector}>
            <div
              className={Style.document_container_right_file_selector_uploadBox}
            >
              <input
                type="file"
                ref={fileInputRef}
                onChange={handleFileChange}
                accept=".pdf,.doc,.docx,.txt"
                multiple
                hidden
              />

              <div
                className={
                  Style.document_container_right_file_selector_uploadBox_left
                }
              >
                <div
                  className={
                    Style.document_container_right_file_selector_uploadIcon
                  }
                >
                  ↑
                </div>
                <div
                  className={
                    Style.document_container_right_file_selector_uploadText
                  }
                >
                  <h5>Upload your document</h5>
                  <small>
                    PDF only, upto 20MB each.Several files can be uploaded at
                    once
                  </small>
                </div>
              </div>

              <Button
                type="button"
                handleClick={() => fileInputRef.current.click()}
                btnName="Choose Files"
              />

              {selectedFile.length > 0 && (
                <div>
                  {selectedFile.map((file, index) => (
                    <p
                      key={`${file.name}-${index}`}
                      className={
                        Style.document_container_right_file_selector_fileName
                      }
                    >
                      {file.name}
                    </p>
                  ))}
                </div>
              )}
            </div>
          </div>

          <div className={Style.document_container_right_uploadProgressdata}>
            <div
              className={Style.document_container_right_uploadProgressdata_box}
            >
              <div
                className={
                  Style.document_container_right_uploadProgressdata_pdfName
                }
              >
                <h5>Thesis chapter 3.pdf</h5>
                <small>12.4 MB, uploading</small>
              </div>

              <div
                className={
                  Style.document_container_right_uploadProgressdata_progressBar
                }
              >
                {" "}
                <div
                  className="progress"
                  role="progressbar"
                  aria-valuenow={progress}
                  aria-valuemin={0}
                  aria-valuemax={100}
                >
                  <div
                    className="progress-bar text-bg-success"
                    style={{ width: `${progress}%` }}
                  >
                    {progress}%
                  </div>
                </div>
              </div>

              <div
                className={
                  Style.document_container_right_uploadProgressdata_button
                }
              >
                <Button btnName="Cancel" />
              </div>
            </div>
            <div
              className={Style.document_container_right_uploadProgressdata_box}
            >
              <div
                className={
                  Style.document_container_right_uploadProgressdata_pdfName
                }
              >
                <h5>Thesis chapter 3.pdf</h5>
                <small>12.4 MB, uploading</small>
              </div>

              <div
                className={
                  Style.document_container_right_uploadProgressdata_progressBar
                }
              >
                {" "}
                <div
                  className="progress"
                  role="progressbar"
                  aria-valuenow={progress}
                  aria-valuemin={0}
                  aria-valuemax={100}
                >
                  <div
                    className="progress-bar text-bg-success"
                    style={{ width: `${progress}%` }}
                  >
                    {progress}%
                  </div>
                </div>
              </div>

              <div
                className={
                  Style.document_container_right_uploadProgressdata_button
                }
              >
                <Button btnName="Cancel" />
              </div>
            </div>{" "}
            <div
              className={Style.document_container_right_uploadProgressdata_box}
            >
              <div
                className={
                  Style.document_container_right_uploadProgressdata_pdfName
                }
              >
                <h5>Thesis chapter 3.pdf</h5>
                <small>12.4 MB, uploading</small>
              </div>

              <div
                className={
                  Style.document_container_right_uploadProgressdata_progressBar
                }
              >
                {" "}
                <div
                  className="progress"
                  role="progressbar"
                  aria-valuenow={progress}
                  aria-valuemin={0}
                  aria-valuemax={100}
                >
                  <div
                    className="progress-bar text-bg-success"
                    style={{ width: `${progress}%` }}
                  >
                    {progress}%
                  </div>
                </div>
              </div>

              <div
                className={
                  Style.document_container_right_uploadProgressdata_button
                }
              >
                <Button btnName="Cancel" />
              </div>
            </div>
          </div>

          <div className={Style.document_container_right_documentList}>
            <DocumentList />
          </div>
        </div>
      </div>
    </div>
  );
}

export default Document;
