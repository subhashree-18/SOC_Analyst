import React from "react";

const AlertsTable = ({ data }) => {
  return (
    <table border="1" cellPadding="5" style={{ marginTop: "20px" }}>
      <thead>
        <tr>
          <th>Timestamp</th>
          <th>Severity</th>
          <th>IP Address</th>
          <th>Description</th>
        </tr>
      </thead>
      <tbody>
        {data.map((alert, index) => (
          <tr key={index}>
            <td>{alert.timestamp || "N/A"}</td>
            <td>{alert.severity || "N/A"}</td>
            <td>{alert.ip || "N/A"}</td>
            <td>{alert.description || "N/A"}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
};

export default AlertsTable;
