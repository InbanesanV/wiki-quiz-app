import { useState } from "react";

import { generateQuiz } from "../api/api";
import QuizCard from "../components/QuizCard";
import "./GenerateQuiz.css";

const GenerateQuiz = () => {
  const [url, setUrl] = useState("");
  const [quiz, setQuiz] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleGenerate = async () => {
    if (!url) return;
    setLoading(true);
    try {
      const res = await generateQuiz(url);
      setQuiz(res.data);
    } catch {
      alert("Failed to generate quiz");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="input-box">
        <input
          type="text"
          placeholder="Enter Wikipedia URL"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />
        <button onClick={handleGenerate} disabled={loading}>
          {loading ? "Generating..." : "Generate Quiz"}
        </button>
      </div>

      {quiz && (
        <div className="quiz-list">
          {quiz.quiz.map((q, i) => (
            <QuizCard key={i} data={q} />
          ))}
        </div>
      )}
    </div>
  );
};

export default GenerateQuiz;
