
import { useState, useRef } from "react";
import "./App.css";
import Avatar from "./Avatar";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const avatarRef = useRef(null);
  const voiceBusyRef = useRef(false);

  async function sendMessage() {
    const userQuestion = question.trim();

    if (!userQuestion || loading) return;

    // Display user's question immediately
    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        text: userQuestion
      }
    ]);

    setQuestion("");
    setLoading(true);

    try {
      // STEP 1: Get answer from RAG chatbot
      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            question: userQuestion
          })
        }
      );

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const data = await response.json();

      // STEP 2: Display answer immediately
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: data.answer,
          sources: data.sources || []
        }
      ]);

      // Allow the user to continue using chat
      setLoading(false);

      // STEP 3: Prepare streaming audio URL
      const audioUrl =
        "http://127.0.0.1:8000/tts-stream?text=" +
        encodeURIComponent(data.answer);

      // STEP 4: Start avatar speech
      if (avatarRef.current) {
        try {
          // Stop previous speech if necessary
          if (voiceBusyRef.current) {
            avatarRef.current.stopSpeaking();
          }

          voiceBusyRef.current = true;

          avatarRef.current.setStatus("speaking");

          // Pass URL directly instead of downloading a Blob
          await avatarRef.current.speak(audioUrl);

        } catch (voiceError) {
          console.error(
            "FinBot avatar speech error:",
            voiceError
          );
        } finally {
          voiceBusyRef.current = false;

          if (avatarRef.current) {
            avatarRef.current.setStatus("listening");
          }
        }
      }

    } catch (error) {
      console.error("FinBot error:", error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text:
            "Sorry, I couldn't connect to FinBot. " +
            "Please check whether the Python backend is running."
        }
      ]);

      setLoading(false);
    }
  }

  return (
    <div className="finbot-app">

      {/* NAVIGATION */}
      <header className="navbar">

        <div className="brand">
          <div className="brand-icon">F</div>

          <div>
            <h2>FinBot</h2>
            <span>YOUR AI FINANCIAL ASSISTANT</span>
          </div>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          AI ASSISTANT
        </div>

      </header>

      {/* MAIN LAYOUT */}
      <main className="main-layout">

        {/* AVATAR SECTION */}
        <section className="avatar-section">

          <div className="avatar-heading">
            <span>YOUR PERSONAL FINANCIAL ADVISOR</span>

            <h1>Meet FinBot.</h1>

            <p>
              Intelligent conversations. Smarter financial knowledge.
            </p>
          </div>

          <div className="avatar-stage">

            <div className="avatar-glow"></div>

            <div className="avatar-model">
              <Avatar ref={avatarRef} />
            </div>

            <div className="avatar-caption">
              <span className="status-dot"></span>
              READY TO ASSIST
            </div>

          </div>

        </section>

        {/* CHAT SECTION */}
        <section className="chat-section">

          <div className="chat-header">

            <div>
              <h2>Conversation</h2>
              <p>Ask me anything about finance.</p>
            </div>

            <span className="online-label">
              ONLINE
            </span>

          </div>

          {/* CHAT MESSAGES */}
          <div className="messages">

            {messages.length === 0 ? (

              <div className="welcome-message">

                <div className="welcome-icon">✦</div>

                <h3>Hello! I'm FinBot.</h3>

                <p>
                  I can help you understand credit scores,
                  loans, deposit insurance and income tax.
                  What would you like to know?
                </p>

              </div>

            ) : (

              messages.map((message, index) => (

                <div
                  className={
                    message.role === "user"
                      ? "user-message"
                      : "assistant-message"
                  }
                  key={index}
                >

                  {message.text}

                  {message.sources?.length > 0 && (

                    <div className="message-sources">

                      <strong>Sources:</strong>

                      {message.sources.map(
                        (source, sourceIndex) => (

                          <div key={sourceIndex}>
                            {source.source} — Page {source.page}
                          </div>

                        )
                      )}

                    </div>

                  )}

                </div>

              ))

            )}

            {loading && (

              <div className="assistant-message">
                FinBot is thinking...
              </div>

            )}

          </div>

          {/* CHAT INPUT */}
          <div className="chat-input-area">

            <input
              type="text"
              placeholder="Ask FinBot a financial question..."
              value={question}
              disabled={loading}
              onChange={(event) =>
                setQuestion(event.target.value)
              }
              onKeyDown={(event) => {
                if (event.key === "Enter") {
                  sendMessage();
                }
              }}
            />

            <button
              onClick={sendMessage}
              disabled={loading || !question.trim()}
              aria-label="Send message"
            >
              ↑
            </button>

          </div>

          <p className="disclaimer">
            FinBot provides financial information, not personalised
            financial or investment advice.
          </p>

        </section>

      </main>

    </div>
  );
}

export default App;
