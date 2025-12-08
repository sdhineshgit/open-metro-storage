import { useEffect, useState } from "react";
import axios from "axios";

export default function Home() {
  const [health, setHealth] = useState({});
  const [drbd, setDrbd] = useState({});

  useEffect(() => {
    axios.get("http://backend:8000/health").then(res => setHealth(res.data));
    axios.get("http://backend:8000/drbd/status").then(res => setDrbd(res.data));
  }, []);

  return (
    <div style={{ padding: 40, fontFamily: "Arial" }}>
      <h1>Open Metro Storage</h1>

      <h2>System Health</h2>
      <pre>{JSON.stringify(health, null, 2)}</pre>

      <h2>DRBD Status</h2>
      <pre>{JSON.stringify(drbd, null, 2)}</pre>
    </div>
  );
}

