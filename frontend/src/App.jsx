import { useEffect, useState } from "react";
import api from "./services/api";
import Navbar from "./components/Navbar";
import InteractionForm from "./components/InteractionForm";
import ChatBox from "./components/ChatBox";
import "./App.css";

function App() {
  const [interactions, setInteractions] = useState([]);

  const fetchInteractions = async () => {
    try {
      const res = await api.get("/interaction/");
      setInteractions(res.data);
    } catch (err) {
      console.error("Error fetching interactions:", err);
    }
  };

  useEffect(() => {
    fetchInteractions();
  }, []);

  return (
    <div>
      <Navbar />

      <div className="container">
        <div className="left">
          <InteractionForm />
        </div>

        <div className="right">
          <ChatBox />
        </div>
      </div>

      <div className="history">
        
        {interactions.length > 0 ? (
          interactions.map((interaction) => (
            <div className="card" key={interaction.id}>
              <h3>{interaction.hcp_name}</h3>

              <p>
                <strong>Type:</strong> {interaction.interaction_type}
              </p>

              <p>
                <strong>Date:</strong> {interaction.interaction_date}
              </p>

              <p>
                <strong>Sentiment:</strong> {interaction.sentiment}
              </p>

              <p>
                <strong>Summary:</strong> {interaction.summary}
              </p>
            </div>
          ))
        ) : null}
      </div>
    </div>
  );
}

export default App;