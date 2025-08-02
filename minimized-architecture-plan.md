# Minimized N8N Workflow Generation System - Technical Architecture

## System Overview

The system will be an AI-powered workflow generation platform that takes natural language requirements, asks clarifying questions, and produces n8n workflows in JSON format.

## Minimized Architecture Diagram

```mermaid
graph TD
    A[User] --> B(Conversational AI Interface - Frontend);
    B --> C(AI Orchestrator - Backend);
    C --> D[LLM - Large Language Model];
    D -- "Queries/Context" --> E[N8N Node & Schema Knowledge];
    D -- "Generated Workflow JSON" --> C;
    C -- "Validation" --> F(Basic Workflow Validator);
    F -- "Valid Workflow JSON" --> B;
    F -- "Invalid/Feedback" --> C;
    C -- "Clarifying Questions" --> B;
```

## Detailed Plan for Implementation

### Phase 1: Core Conversational Workflow Generation (Weeks 1-4)

1.  **Setup Basic Project Structure:**
    - Initialize a backend project (e.g., Python with FastAPI/Flask) and a frontend project (e.g., React/Vue).
    - Set up basic API endpoints for conversation.
2.  **Integrate LLM:**
    - Choose an LLM Gemini.
    - Implement API calls to the LLM for text generation.
3.  **Initial N8N Knowledge Base (Simplified):**
    - Manually curate a small set of common n8n node definitions (e.g., HTTP Request, Set, If, Webhook, Email) and their basic parameters.
    - Store this as structured data (e.g., JSON files or simple Python dictionaries) that can be injected into the LLM's context.
    - Provide the LLM with a simplified n8n workflow JSON schema.
4.  **Implement Conversational Flow:**
    - **User Input:** Frontend sends user's initial request to the backend.
    - **Requirements Analysis (LLM):** LLM analyzes the request and identifies missing information.
    - **Question Generation (LLM):** LLM generates clarifying questions based on missing information and the n8n knowledge.
    - **Interactive Loop:** Backend sends questions to the frontend. Frontend displays questions, user responds. This loop continues until the LLM deems it has enough information.
5.  **JSON Workflow Generation (LLM):**
    - Once sufficient information is gathered, the LLM generates the n8n workflow JSON based on the conversation history and its n8n knowledge.
6.  **Basic Workflow Validation:**
    - Implement a simple Python function to validate the generated JSON against a minimal n8n workflow structure (e.g., checks for `nodes` array, `connections` array, basic node properties). This is a structural validation, not a functional one.
7.  **Display Result:**
    - Frontend displays the generated n8n workflow JSON to the user.

### Phase 2: Incremental Enhancements (Post-MVP)

1.  **Enhanced N8N Knowledge Base:**
    - Implement a basic web scraper for n8n documentation to automatically gather node information.
    - Use a simple vector database (e.g., ChromaDB, FAISS) for RAG to provide more comprehensive context to the LLM.
2.  **Improved Validation:**
    - Integrate with n8n's own schema validation if available, or build more robust custom validators.
3.  **Error Handling & Feedback:**
    - If validation fails, provide specific feedback to the LLM to attempt correction.
4.  **User Authentication/Session Management:**
    - Implement basic user sessions to maintain conversation history.
