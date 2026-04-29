import streamlit as st
from step1_transaction_classifier import classify_transaction
from step2_policy_rag import simple_rag_query
from step3_banking_agents import multi_agent_workflow
import io
import sys

# Custom CSS for Premium Look
st.markdown("""
<style>
    /* Premium App Background */
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: #ffffff;
    }
    /* Fix Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0f2027 !important;
    }
    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    
    /* Hide top header bar of Streamlit */
    header {visibility: hidden;}

    /* Fix Input Fields */
    .stTextInput input, .stTextArea textarea, .stTextInput div[data-baseweb="input"], .stTextArea div[data-baseweb="textarea"] {
        background-color: rgba(0, 0, 0, 0.5) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        -webkit-text-fill-color: white !important;
    }
    
    /* Fix Label Text Color */
    label, p {
        color: #e2e8f0 !important;
    }
    
    /* Premium Gradient Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #00C9FF 0%, #92FE9D 100%);
        color: #091e25 !important;
        font-weight: 800;
        border-radius: 20px;
        border: none;
        padding: 0.5rem 2rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 201, 255, 0.3);
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 201, 255, 0.5);
    }
    
    /* Typography */
    h1 {
        color: #ffffff;
        text-align: center;
        text-shadow: 0 2px 10px rgba(0,0,0,0.5);
    }
    h3 {
        color: #92FE9D !important;
    }
    
    /* Subtitle styling */
    .header-text {
        font-size: 1.2rem;
        color: rgba(255,255,255,0.8);
        text-align: center;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("🏦 Nexus Banking GenAI Studio")
st.markdown('<div class="header-text">Experience the future of AI-powered banking</div>', unsafe_allow_html=True)

# Sidebar for Navigation
st.sidebar.title("Navigation")
feature = st.sidebar.radio("Select a Feature:", 
    ["Transaction Classification", "Policy Q&A (RAG)", "Customer Support Agent"]
)

if feature == "Transaction Classification":
    st.subheader("💳 Transaction Classification (Foundations)")
    st.write("Automatically categorize your banking transactions using Prompt Engineering.")
    tx_input = st.text_input("Enter Transaction Description", placeholder="e.g., Starbucks Coffee or Netflix Subscription")
    if st.button("Classify"):
        if tx_input:
            with st.spinner("Classifying..."):
                result = classify_transaction(tx_input)
                st.success(f"**Category:** {result}")
        else:
            st.warning("Please enter a transaction.")

elif feature == "Policy Q&A (RAG)":
    st.subheader("📄 Bank Policy Q&A (RAG)")
    st.write("Ask questions about banking policies (fees, limits, etc.).")
    query_input = st.text_input("Ask a Policy Question", placeholder="e.g., What is the fee for an international transfer?")
    if st.button("Get Answer"):
        if query_input:
            with st.spinner("Searching knowledge base..."):
                result = simple_rag_query(query_input, 'data/bank_policy.txt')
                st.info(f"**Answer:** {result}")
        else:
            st.warning("Please enter a question.")

elif feature == "Customer Support Agent":
    st.subheader("🤖 Customer Support Agent")
    st.write("A multi-agent system that routes general inquiries and escalates security concerns.")
    issue_input = st.text_area("Describe your issue", placeholder="e.g., I lost my credit card!")
    if st.button("Submit Issue"):
        if issue_input:
            with st.spinner("Agent thinking..."):
                # Redirect stdout to capture print statements from the agent script
                old_stdout = sys.stdout
                new_stdout = io.StringIO()
                sys.stdout = new_stdout
                
                multi_agent_workflow(issue_input)
                
                sys.stdout = old_stdout
                agent_output = new_stdout.getvalue()
                
                st.markdown(f"```text\n{agent_output}\n```")
        else:
            st.warning("Please describe your issue.")
