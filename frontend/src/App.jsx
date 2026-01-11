import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";
import GenerateQuiz from "./pages/GenerateQuiz";
import History from "./components/History";

function App() {
  return (
    <Router>
      {/* Navbar stays visible on all pages */}
      <Navbar />

      {/* Page routing */}
      <Routes>
        <Route path="/" element={<GenerateQuiz />} />
        <Route path="/history" element={<History />} />
      </Routes>
    </Router>
  );
}

export default App;
