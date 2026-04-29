import os
import google.generativeai as genai

# Setup Gemini API Key (User needs to set this in their environment)
# os.environ["GOOGLE_API_KEY"] = "YOUR_API_KEY"

def classify_transaction(description):
    """
    Concept: Foundations - Prompt Engineering.
    Using a system prompt to guide the LLM to behave as a banking classifier.
    """
    
    # Configure the model
    genai.configure(api_key="AIzaSyA_7qHLlGTtXcayvdE4XhxTwhV44Gbh7Bc")
    model = genai.GenerativeModel('gemini-2.5-flash')

    # System Instruction / Prompt Engineering
    prompt = f"""
    You are an AI Banking Assistant. Your task is to classify the following transaction description into one of these categories:
    Categories: [Food & Dining, Shopping, Travel, Bills & Utilities, Salary, Transfer, Entertainment, Health]
    
    Transaction: "{description}"
    
    Return only the category name. If unsure, return "Uncategorized".
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {e} (Please ensure your GOOGLE_API_KEY is set)"

if __name__ == "__main__":
    print("--- Banking Foundation: Transaction Classifier ---")
    sample_txs = [
        "Starbucks Coffee Seattle",
        "Amazon.com Order #1234",
        "Delta Airlines Flight NYC to LAX",
        "Verizon Wireless Monthly Bill"
    ]
    
    for tx in sample_txs:
        category = classify_transaction(tx)
        print(f"Transaction: {tx} -> Category: {category}")
