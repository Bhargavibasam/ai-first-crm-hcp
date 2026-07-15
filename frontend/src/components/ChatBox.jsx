import { useState } from "react";
import api from "../services/api";

function ChatBox() {
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState(null);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!message.trim()) return;

    setReply(null);
    setLoading(true);

    try {
      const res = await api.post("/chat/agent", {
        message: message,
      });

      setReply(res.data);
      setMessage("");
    } catch (err) {
      console.log(err);
      alert("Something went wrong while logging the interaction.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        maxWidth: "700px",
        margin: "40px auto",
        padding: "20px",
      }}
    >
      <h2>🤖 AI CRM Conversation</h2>

      <textarea
        rows="8"
        style={{
          width: "100%",
          padding: "10px",
          borderRadius: "8px",
        }}
        placeholder="Example: Met Dr. Sharma today at 2 PM. Discussed diabetes treatment..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <br />
      <br />

      <button onClick={sendMessage} disabled={loading}>
    {loading ? "Processing..." : "Send Message"}
</button>

      <br />
      <br />

      {loading && (
        <div
          style={{
            padding: "15px",
            border: "1px solid #ddd",
            borderRadius: "10px",
            background: "#fafafa",
          }}
        >
          🤖 AI is analyzing your interaction...
        </div>
      )}

      {reply && (
        <div
          style={{
            marginTop: "20px",
            padding: "20px",
            borderRadius: "10px",
            border: "1px solid #ccc",
            background: "#f8f9fa",
          }}
        >
          <h3>✅ AI Assistant</h3>

          <p>
            <strong>Action:</strong> {reply.intent}
          </p>

          {reply.interaction_id > 0 && (
            <p>
              <strong>Interaction ID:</strong> {reply.interaction_id}
            </p>
          )}

          <hr />

          {reply.tool_result?.success && (
            <div>
              {reply.tool_result.summary && (
                <>
                  <h4>Summary:</h4>
                  <p>{reply.tool_result.summary}</p>
                </>
              )}

              {reply.tool_result.suggestions && (
                <>
                  <h4>Suggested Follow-ups:</h4>
                  <p>{reply.tool_result.suggestions}</p>
                </>
              )}

              {reply.tool_result.results && (
                <>
                  <h4>Search Results:</h4>

                  {reply.tool_result.results.map((item) => (
                    <div key={item.id}>
                      <p>
                        <strong>HCP:</strong> {item.hcp_name}
                      </p>

                      <p>
                        <strong>Topic:</strong> {item.topics}
                      </p>

                      <p>
                        <strong>Summary:</strong> {item.summary}
                      </p>

                      <hr />
                    </div>
                  ))}
                </>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default ChatBox;