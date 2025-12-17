import { useState, useEffect } from "react";
import api  from "../api";

export default function Dashboard() {
  const [file, setFile] = useState(null);
  const [files, setFiles] = useState([]);

  const upload = async () => {
    const form = new FormData();
    form.append("file", file);

    await fetch("http://localhost:8000/upload", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${localStorage.getItem("token")}`
      },
      body: form
    });

    loadFiles();
  };

  const loadFiles = async () => {
    const data = await api("/files");
    setFiles(data);
  };

  useEffect(() => {
    loadFiles();
  }, []);

  return (
    <div>
      <h2>Upload Medical File</h2>
      <input type="file" onChange={e => setFile(e.target.files[0])} />
      <button onClick={upload}>Upload</button>

      <h3>Your Files</h3>
      <ul>
        {files.map(f => (
          <li key={f.id}>{f.original_name}</li>
        ))}
      </ul>
    </div>
  );
}
