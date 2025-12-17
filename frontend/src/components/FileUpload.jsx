import { useState } from "react";
import api from "../api/client";

export default function FileUpload({ onUpload }) {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");

  const upload = async () => {
    if (!file) return;
    const data = new FormData();
    data.append("file", file);

    try {
      setStatus("Uploading...");
      await api.post("/upload/", data);
      setStatus("Upload successful");
      setFile(null);
      onUpload();
    } catch {
      setStatus("Upload failed");
    }
  };

  return (
    <div className="space-y-3">
      <input
        type="file"
        accept=".pdf,image/*,.dcm"
        onChange={(e) => setFile(e.target.files[0])}
      />
      <button
        onClick={upload}
        className="bg-blue-600 text-white px-4 py-2 rounded"
      >
        Upload
      </button>
      <p className="text-sm text-gray-600">{status}</p>
    </div>
  );
}
