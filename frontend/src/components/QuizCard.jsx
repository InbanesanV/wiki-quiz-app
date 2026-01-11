import "./QuizCard.css";

const QuizCard = ({ data }) => {
  return (
    <div className="quiz-card">
      <h3>{data.question}</h3>

      <ul>
        {data.options.map((opt, i) => (
          <li key={i}>{opt}</li>
        ))}
      </ul>

      <span className="difficulty">{data.difficulty}</span>
    </div>
  );
};

export default QuizCard;
