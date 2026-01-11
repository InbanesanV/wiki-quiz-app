import { useEffect, useState } from "react";
import { fetchHistory } from "../services/api";

function PastQuizzes() {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    fetchHistory().then(res => setHistory(res.data));
  }, []);

  return (
    <div>
      <h2>Past Quizzes</h2>
      <table border="1">
        <thead>
          <tr>
            <th>ID</th>
            <th>URL</th>
            <th>Date</th>
          </tr>
        </thead>
        <tbody>
          {history.map(q => (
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
}

export default PastQuizzes;
