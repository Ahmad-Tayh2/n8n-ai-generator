# N8N Workflow Generator

An AI-powered system that generates n8n workflows from natural language requirements using Google's Gemini 2.5 Flash LLM.

## System Architecture

The system consists of two main components:

1. **Backend (FastAPI)**: Handles API requests, interacts with the Gemini 2.5 Flash LLM, validates workflows, and manages sessions.
2. **Frontend (React)**: Provides a user-friendly interface for interacting with the AI and visualizing the generated workflows.

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 16+
- Gemini API key (get from [Google AI Studio](https://aistudio.google.com/))

### Running the Backend

1. Navigate to the backend directory:

```bash
cd n8n-ai-generator/backend
```

2. Run the setup script:

```bash
./run_server.sh
```

3. Edit the `.env` file to add your Gemini API key if prompted.

The backend server will be available at `http://localhost:8000`.

### Running the Frontend

1. Navigate to the frontend directory:

```bash
cd n8n-ai-generator/frontend
```

2. Install dependencies:

```bash
npm install
```

3. Create a `.env` file:

```
REACT_APP_API_URL=http://localhost:8000
```

4. Start the development server:

```bash
npm start
```

The frontend will be available at `http://localhost:3000`.

## Using the System

1. Open the frontend in your browser at `http://localhost:3000`.
2. Enter a description of the workflow you want to create.
3. Answer the AI's clarifying questions to provide more details.
4. The system will generate an n8n workflow that you can download and import into n8n.

## Features

- Conversational interface for workflow generation
- Real-time validation of generated workflows
- Session management for maintaining conversation context
- Support for various n8n node types

## Development

See the READMEs in the `frontend` and `backend` directories for detailed development information.

## License

This project is licensed under the MIT License.
