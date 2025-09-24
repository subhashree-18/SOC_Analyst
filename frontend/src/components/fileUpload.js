import React, { useState } from "react";
import { uploadLogFile } from "../services/api";
import AlertsTable from "./AlertsTable";

const FileUpload = () => {
  const [file, setFile] = useState(null);
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a file first!");
      return;
    }
    setLoading(true);
    try {
      const result = await uploadLogFile(file);
      setAlerts(result); // result should be an array of alert objects
    } catch (err) {
      console.error(err);
      alert("Error uploading file");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>Upload Log File</h2>
      <input type="file" onChange={handleFileChange} />
      <button onClick={handleUpload} disabled={loading}>
        {loading ? "Processing..." : "Upload & Classify"}
      </button>

      {alerts.length > 0 && <AlertsTable data={alerts} />}
    </div>
  );
};

export default FileUpload;
