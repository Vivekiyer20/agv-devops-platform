import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [agvs, setAgvs] = useState([]);

  const fetchData = async () => {
    const res = await fetch("http://localhost:8001/agvs");
    const data = await res.json();
    setAgvs(data);
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="container">
      <h1>🚗 AGV Fleet Dashboard</h1>

      <div className="grid">
        {agvs.map((agv) => (
          <div className="card" key={agv.id}>
            <h2>{agv.id}</h2>
            <p><strong>Status:</strong> {agv.status}</p>
            <p><strong>Location:</strong> {agv.location}</p>
            <p><strong>Battery:</strong> {agv.battery}%</p>
            <p>
              <strong>Task:</strong>{" "}
              {agv.task
                ? `${agv.task.pickup} → ${agv.task.drop}`
                : "No Task"}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
