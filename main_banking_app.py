import os
from step1_transaction_classifier import classify_transaction
from step2_policy_rag import simple_rag_query
from step3_banking_agents import multi_agent_workflow

def main():
    print("========================================")
    print("   NEXUS BANKING GENAI STUDIO          ")
    print("========================================\n")
    
    print("Choose a feature to test:")
    print("1. Transaction Classification (Foundations)")
    print("2. Policy Policy Q&A (RAG)")
    print("3. Customer Support Agent (Agents)")
    print("4. Exit")
    
    choice = input("\nEnter choice (1-4): ")
    
    if choice == "1":
        tx = input("Enter transaction description (e.g., Starbucks): ")
        print(f"Classified as: {classify_transaction(tx)}")
    
    elif choice == "2":
        query = input("Ask a policy question: ")
        print(f"Answer: {simple_rag_query(query, 'data/bank_policy.txt')}")
    
    elif choice == "3":
        request = input("Describe your issue: ")
        multi_agent_workflow(request)
    
    elif choice == "4":
        print("Exiting...")
    
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
