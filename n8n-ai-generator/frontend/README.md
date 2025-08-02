# N8N Workflow Generator - Frontend Setup Guide

This is a simple React-based frontend for the N8N Workflow Generator. It provides a user interface to interact with the AI-powered backend and visualize the generated workflows.

## Setup Instructions

### Prerequisites

- Node.js 16+ and npm installed
- Backend server running (see backend README.md)

### Installation

1. Install dependencies:

```bash
npm install
```

2. Create `.env` file in the frontend directory:

```
REACT_APP_API_URL=http://localhost:8000
```

3. Start the development server:

```bash
npm start
```

The application will be available at `http://localhost:3000`.

## Features

- Chat interface for interacting with the AI
- Display of generated workflows
- Session management
- Workflow validation

## Project Structure

- `/src/components`: React components
- `/src/services`: API service functions
- `/src/context`: React context for state management
- `/src/pages`: Main application pages
- `/src/utils`: Utility functions

## Extending the Frontend

To extend the frontend with additional features:

1. Add new components in `/src/components`
2. Update API services in `/src/services`
3. Add new pages in `/src/pages`
4. Modify the main App component to include new routes

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.
