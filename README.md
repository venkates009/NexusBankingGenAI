# 🏦 Nexus Banking GenAI Studio

**Nexus Banking GenAI Studio** is a state-of-the-art Generative AI demonstration application for retail banking. It showcases Prompt Engineering, Retrieval-Augmented Generation (RAG), and Multi-Agent Collaboration to automate banking tasks.

---

## 🎨 Interface Preview

Below is a preview of the banking agent dashboard interface:

![Banking Agent Preview](assets/banking_preview.png)

---

## 🌟 Key Features

1. **💳 Transaction Classification**: Automatically categorizes transactions (e.g. Starbucks, Netflix, Salary) into budget categories using strict Prompt Engineering templates.
2. **📄 Bank Policy Q&A (RAG)**: Connects to bank policy text files and uses simple retrieval to answer questions about international fees, ATM limits, etc.
3. **🤖 Customer Support Agent (Multi-Agent)**: Implements a workflow routing customer inquiries, handling escalations, and triggering alerts for security-related items (e.g., lost credit cards).

---

## 🛠️ Technology Stack

* **Frontend Framework**: Streamlit
* **AI Model**: Google Gemini 2.5 Flash
* **Vector Embeddings & Retrieval**: Standard TF-IDF and Cosine Similarity RAG
* **Agentic Workflows**: Python Custom Agent routing

---

## 🚀 Getting Started

1. **Clone the Repository**:
   `ash
   git clone https://github.com/venkates009/NexusBankingGenAI.git
   cd NexusBankingGenAI
   `
2. **Install Dependencies**:
   `ash
   pip install streamlit google-generativeai python-dotenv
   `
3. **Set your API Key**:
   Create a .env file containing your Gemini API key:
   `env
   GEMINI_API_KEY='your_gemini_api_key'
   `
4. **Run the App**:
   `ash
   streamlit run app_ui.py
   `
