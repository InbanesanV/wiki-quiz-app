import { useEffect, useState } from "react";
import { fetchHistory } from "../api/api";
import "./History.css";

const History = () => {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    fetchHistory().then((res) => setHistory(res.data));
  }, []);

  return (
    <div className="history-page">
      <h2>Quiz History</h2>

      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Wikipedia URL</th>
            <th>Date</th>
          </tr>
        </thead>
        <tbody>
          {history.map((q) => (
            <tr key={q.id}>
              <td>{q.id}</td>
              <td>{q.url}</td>
              <td>{q.created_at}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default History;
