import axios from 'axios';

const API_BASE = "http://localhost:5000";

export const uploadLogFile = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const res = await axios.post(`${API_BASE}/classify-logs`, formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  });
  
  return res.data; // Assuming backend returns parsed results
};
