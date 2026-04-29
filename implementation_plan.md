# Implementation Plan: NexusBankingAI

This plan outlines the step-by-step creation of a Generative AI project for the banking sector, following the roadmap concepts (Foundations, RAG, Agents).

## Project Goal
Build a "NexusBankingAI" suite that demonstrates:
1. **Automated Transaction Classification** (Foundations & Prompt Engineering)
2. **Policy Search Engine** (RAG - Retrieval Augmented Generation)
3. **Banking Assistant Agents** (Multi-Agent Workflows)

## Steps

### Step 1: Foundations - Transaction Classifier
- **File**: `step1_transaction_classifier.py`
- **Concept**: Prompt Engineering & System Instructions.
- **Task**: Categorize banking transactions into "Food", "Travel", "Bills", etc.

### Step 2: RAG - Banking Policy Assistant
- **File**: `step2_policy_rag.py`
- **Concept**: Chunking, Embeddings, and Vector Storage.
- **Task**: Load a "Bank Policy" text file and answer questions based on it.

### Step 3: Agents - Multi-Agent Banking Support
- **File**: `step3_banking_agents.py`
- **Concept**: Agentic Workflows.
- **Task**: One agent handles general queries, another checks for "suspicious" activity keywords.

### Step 4: Final Integration
- **File**: `main_banking_app.py`
- **Concept**: Unified Interface and Gemini API usage.

## Folder Structure
```text
BankingGenAI/
├── data/
│   └── bank_policy.txt
├── step1_transaction_classifier.py
├── step2_policy_rag.py
├── step3_banking_agents.py
└── main_banking_app.py
```
