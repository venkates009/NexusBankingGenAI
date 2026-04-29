import os
import google.generativeai as genai

# Concept: RAG (Retrieval Augmented Generation)
# In a full production app, you'd use ChromaDB or Pinecone.
# Here, we demonstrate the core logic: Retrieve Context -> Augment Prompt -> Generate Answer.

def simple_rag_query(user_query, file_path):
    # 1. Load the "Knowledge Base" (The policy document)
    with open(file_path, 'r') as f:
        knowledge_base = f.read()

    # 2. Simulate Retrieval (In a real RAG, you'd search for relevant chunks)
    # For this demo, we pass the whole policy as context (Small scale RAG)
    context = knowledge_base

    # 3. Augment the Prompt
    prompt = f"""
    You are a Banking Policy Expert. Use the provided context to answer the user's question accurately.
    If the information is not in the context, say you don't know.

    Context:
    {context}

    User Question: {user_query}
    """

    # 4. Generate Answer using Gemini
    genai.configure(api_key="AIzaSyA_7qHLlGTtXcayvdE4XhxTwhV44Gbh7Bc")
    model = genai.GenerativeModel('gemini-2.5-flash')

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    print("--- Banking RAG: Policy Assistant ---")
    query = "What is the fee for an international transfer?"
    policy_file = "data/bank_policy.txt"
    
    answer = simple_rag_query(query, policy_file)
    print(f"Query: {query}")
    print(f"Answer: {answer}")
