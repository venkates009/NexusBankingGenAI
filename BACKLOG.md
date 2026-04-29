# Product Backlog: Nexus Banking GenAI

This backlog tracks the upcoming industry-standard features required to upgrade the project for a GenAI job portfolio.

## 📌 To-Do / Future Enhancements

### 1. Advanced RAG (Retrieval-Augmented Generation)
- [ ] Replace simple text reading with **Chunking Strategies** (Recursive Character Splitter, etc.).
- [ ] Implement **Embeddings** (e.g., text-embedding-004 or OpenAI embeddings).
- [ ] Integrate a **Vector Database** (ChromaDB or Pinecone) for storing and retrieving document chunks.

### 2. Agentic Frameworks
- [ ] Upgrade the custom Python agents to use **LangChain** or **CrewAI**.
- [ ] Implement **Tool Use (Function Calling)** so the agents can query the internet or external databases.

### 3. Memory & Chat History
- [ ] Add **ConversationBufferMemory** so the AI remembers previous questions within the session.
- [ ] Implement persistent chat history (SQLite or JSON).

### 4. UI/UX Polishing
- [ ] Convert the Streamlit UI into a full React/Vite Glassmorphic frontend (Nexus AI Studio).
- [ ] Add streaming text responses (typewriter effect) for a better UX.
