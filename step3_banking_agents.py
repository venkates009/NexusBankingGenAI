import os
import google.generativeai as genai

# Concept: Agentic Frameworks (Multi-Agent Logic)
# We define specialized roles for different tasks.

class BankingAgent:
    def __init__(self, name, role, instruction):
        self.name = name
        self.role = role
        self.instruction = instruction
        genai.configure(api_key="AIzaSyA_7qHLlGTtXcayvdE4XhxTwhV44Gbh7Bc")
        self.model = genai.GenerativeModel('gemini-2.5-flash')

    def act(self, input_text):
        prompt = f"Role: {self.role}\nInstruction: {self.instruction}\nInput: {input_text}"
        response = self.model.generate_content(prompt)
        return response.text.strip()

def multi_agent_workflow(user_request):
    # Agent 1: The Receptionist (Routing)
    receptionist = BankingAgent(
        "Receptionist", 
        "Customer Service Representative", 
        "Determine if the user's request is a General Inquiry or a Security Concern."
    )
    
    # Agent 2: The Security Specialist (Fraud/Safety)
    security_agent = BankingAgent(
        "SecurityGuard", 
        "Fraud Prevention Specialist", 
        "Analyze the text for potential security risks and provide a safety recommendation."
    )

    print(f"User: {user_request}")
    
    # Workflow Logic
    route = receptionist.act(user_request)
    print(f"[Receptionist]: This looks like a {route}")

    if "Security" in route or "Concern" in route:
        safety_advice = security_agent.act(user_request)
        print(f"[Security Agent]: ALERT - {safety_advice}")
    else:
        print("[Receptionist]: Let me help you with that general inquiry...")

if __name__ == "__main__":
    print("--- Banking Agents: Multi-Agent Workflow ---")
    print("\nScenario 1: Security Risk")
    multi_agent_workflow("I lost my credit card and I see a $500 charge from a store in London.")
    
    print("\nScenario 2: General Inquiry")
    multi_agent_workflow("How can I open a savings account for my daughter?")
