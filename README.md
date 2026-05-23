# 🏦 Bank FAQ Chatbot

A command-line AI chatbot that answers Indian banking queries using
Groq (Llama 3.3 70B). Built to explore LLM API integration and
conversational AI fundamentals in the banking domain.

## What this project demonstrates
- Calling a production LLM API (Groq) from Python
- System prompts to constrain AI behaviour for a specific domain
- Conversation memory using message history
- Secure API key management using .env files

## Tech Stack
- Python 3.11+
- [Groq API](https://console.groq.com) — free LLM platform
- Llama 3.3 70B — open source model by Meta
- python-dotenv — environment variable management

## Problem Statement
Bank customer service teams handle thousands of repetitive FAQ
queries daily — account types, loan eligibility, transfer limits,
KYC requirements. This chatbot demonstrates how an LLM can handle
Tier-1 queries instantly, freeing human agents for complex cases.

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/bank-faq-chatbot
cd bank-faq-chatbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your API key
```bash
cp .env.example .env
# Open .env and paste your Groq API key from console.groq.com
```

### 4. Run
```bash
python chatbot.py
```

## Sample Conversation
```
You: What is the current RBI repo rate?
Chatbot: The RBI repo rate is the rate at which the Reserve Bank
of India lends money to commercial banks...

You: What documents do I need for a home loan?
Chatbot: For a home loan in India, you typically need...

You: What is the weather today?
Chatbot: I can only help with banking related questions.
```

## Key Concepts Learned
- **System Prompt** — instructions that shape AI behaviour for a domain
- **Conversation History** — how LLMs maintain context across turns
- **Temperature** — controlling response creativity vs. factual accuracy
- **API Key Security** — using .env files, never hardcoding secrets

## Limitations of this version
- Knowledge is limited to what the LLM was trained on
- No real-time data (RBI rates, current policies)
- No actual documents loaded — answers from model training only

These limitations are intentionally solved in the next project
using RAG (Retrieval Augmented Generation).

## Next Project
[Project 2 — RBI Policy RAG Assistant](../02-rbi-policy-rag)
Answers questions from actual RBI PDF documents with source citations.

---
*Part of an AI engineering learning series*
