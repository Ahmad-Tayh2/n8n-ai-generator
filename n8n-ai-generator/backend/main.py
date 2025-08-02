from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any, Union
from dotenv import load_dotenv
import os
import json
import google.generativeai as genai
import logging
from datetime import datetime

# Import custom modules
from session_manager import SessionManager
from workflow_validator import WorkflowValidator
from n8n_knowledge_enhanced import get_n8n_knowledge, get_node_details

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("n8n-ai-generator")

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="N8N Workflow Generator",
    description="AI-powered N8N workflow generator using Gemini Pro",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update this with your frontend URL for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure Gemini API key
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    logger.error("GEMINI_API_KEY environment variable not set")
    raise ValueError("GEMINI_API_KEY environment variable not set")

genai.configure(api_key=gemini_api_key)

# Initialize session manager
session_manager = SessionManager()

# Define Pydantic models for request/response validation
class UserMessage(BaseModel):
    message: str
    session_id: Optional[str] = None

class Message(BaseModel):
    role: str
    content: str
    timestamp: Optional[str] = None

class SessionInfo(BaseModel):
    session_id: str
    created_at: str
    last_activity: str
    message_count: int

class WorkflowResponse(BaseModel):
    type: str
    content: Union[Dict[str, Any], str]
    session_id: str
    messages: List[Message]

class ErrorResponse(BaseModel):
    detail: str

# Helper dependency to get and validate session
async def get_session(request: Request, session_id: Optional[str] = None):
    if session_id is None:
        # Create a new session if none provided
        session_id = session_manager.create_session()
        logger.info(f"Created new session: {session_id}")
        return session_id
        
    # Get existing session
    session = session_manager.get_session(session_id)
    if session is None:
        # Create a new session if the provided one doesn't exist
        session_id = session_manager.create_session()
        logger.info(f"Created new session to replace invalid session: {session_id}")
    
    return session_id

# API Routes
@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint returning API info"""
    return {
        "name": "N8N Workflow Generator API",
        "version": "1.0.0",
        "status": "operational"
    }

@app.post("/chat", response_model=WorkflowResponse)
async def chat_with_ai(user_message: UserMessage, session_id: str = Depends(get_session)):
    """
    Chat with the AI to generate N8N workflows
    
    This endpoint accepts a user message and returns either:
    - A clarifying question (type: "text")
    - A generated N8N workflow (type: "workflow")
    """
    try:
        # Get or create the session
        actual_session_id = user_message.session_id or session_id
        
        # Add user message to conversation history
        session_manager.add_message(actual_session_id, "user", user_message.message)
        
        # Get conversation history
        conversation_history = session_manager.get_conversation_history(actual_session_id)
        
        # If conversation_history is None (session not found), create a new session
        if conversation_history is None:
            logger.warning(f"Session {actual_session_id} not found, creating a new one")
            actual_session_id = session_manager.create_session()
            session_manager.add_message(actual_session_id, "user", user_message.message)
            conversation_history = session_manager.get_conversation_history(actual_session_id)
        
        # Get N8N knowledge
        n8n_knowledge = get_n8n_knowledge()
        
        # Format messages for Gemini
        messages = []
        
        # Initial system prompt
        system_prompt = f"""
        You are an AI assistant specialized in generating PRODUCTION-READY n8n workflows that work perfectly when imported.
        
        Your task is to:
        1. Ask clarifying questions to understand the user's automation requirements
        2. Once you have sufficient information, generate a complete, functional n8n workflow JSON
        
        When asking questions:
        - Be specific about what information you need (data sources, triggers, outputs, credentials)
        - Focus on technical requirements, input data structure, and desired outcomes
        - Ask about error handling and edge cases
        - Ask one focused question at a time
        
        When generating the workflow JSON:
        - ALWAYS include complete "meta" object with instanceId
        - Use EXACT node types from n8n (n8n-nodes-base.xxx)
        - Ensure typeVersion is a NUMBER, not a string (e.g., 2.1 not "2.1")
        - Position must be an array of two numbers [x, y]
        - Provide ALL required parameters for each node
        - Use proper positioning with 300px spacing between nodes
        - CRITICAL: Create valid connections structure referencing node NAMES (not IDs)
        - NEVER leave connections empty - this breaks n8n imports
        - Every node except final output nodes MUST have outgoing connections
        - Include realistic credential configurations
        - Use proper n8n expression syntax ({{{{ $json.field }}}})
        - Set active: false by default for safety
        - Include complete settings object
        
        CONNECTION RULES (CRITICAL):
        1. NEVER create empty connection arrays
        2. Reference nodes by their NAME property exactly
        3. Use structure: "SourceName": {{"main": [[[{{"node": "TargetName", "type": "main", "index": 0}}]]}}
        4. Connect ALL nodes in the workflow flow
        5. For IF nodes, use two output arrays for true/false paths
        
        CRITICAL: The generated workflow must be importable to n8n without any modifications.
        
        Use this knowledge base for reference:
        {n8n_knowledge}
        """
        
        messages.append({"role": "user", "parts": [{"text": system_prompt}]})
        messages.append({"role": "user", "parts": [{"text": n8n_knowledge}]})
        
        # Convert conversation history to Gemini format
        for msg in conversation_history:
            gemini_role = "user" if msg["role"] in ["user", "system"] else "model"
            messages.append({"role": gemini_role, "parts": [{"text": msg["content"]}]})

        # Call Gemini API
        model = genai.GenerativeModel('gemini-2.5-flash-preview-05-20')
        response = model.generate_content(
            contents=messages,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=8000,  # Increased for larger production workflows
                temperature=0.2,  # Lower temperature for more precise output
            )
        )

        # Extract response content
        ai_response_content = response.candidates[0].content.parts[0].text.strip()
        
        # Add assistant response to conversation history
        session_manager.add_message(actual_session_id, "assistant", ai_response_content)
        
        # Get updated conversation history
        updated_history = session_manager.get_conversation_history(actual_session_id)
        
        # Try to extract workflow JSON if present
        success, result = WorkflowValidator.extract_workflow_from_text(ai_response_content)
        
        if success:
            # Validate the extracted workflow
            validation_result = WorkflowValidator.validate(result)
            
            if validation_result["valid"]:
                logger.info(f"Generated valid workflow for session {actual_session_id}")
                return {
                    "type": "workflow",
                    "content": result,
                    "session_id": actual_session_id,
                    "messages": updated_history
                }
            else:
                # If validation fails due to connection issues, provide helpful feedback
                error_msg = validation_result['errors'][0] if validation_result['errors'] else "Unknown validation error"
                
                if "empty connections" in error_msg.lower() or "disconnected" in error_msg.lower():
                    feedback_msg = f"""
The generated workflow has connection issues: {error_msg}

Please note that in n8n workflows:
1. Every node (except final output nodes) must have outgoing connections
2. The connections object cannot be empty
3. Node connections reference the exact node names

Could you provide more details about the workflow flow so I can generate proper connections?
"""
                    return {
                        "type": "text", 
                        "content": feedback_msg,
                        "session_id": actual_session_id,
                        "messages": updated_history
                    }
                else:
                    logger.warning(f"Generated invalid workflow: {validation_result['errors']}")
                    return {
                        "type": "text",
                        "content": f"I generated a workflow but it has validation issues: {error_msg}. Let me refine the requirements. {ai_response_content}",
                        "session_id": actual_session_id,
                        "messages": updated_history
                    }
        else:
            # If no workflow was found, return the text response
            return {
                "type": "text",
                "content": ai_response_content,
                "session_id": actual_session_id,
                "messages": updated_history
            }
            
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.get("/sessions/{session_id}", response_model=Dict[str, Any])
async def get_session_info(session_id: str):
    """Get information about a specific session"""
    session = session_manager.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")
    
    return {
        "session_id": session_id,
        "created_at": session["created_at"].isoformat(),
        "last_activity": session["last_activity"].isoformat(),
        "message_count": len(session["conversation_history"])
    }

@app.get("/sessions", response_model=List[SessionInfo])
async def list_sessions():
    """List all active sessions"""
    result = []
    for session_id, session in session_manager.sessions.items():
        result.append({
            "session_id": session_id,
            "created_at": session["created_at"].isoformat(),
            "last_activity": session["last_activity"].isoformat(),
            "message_count": len(session["conversation_history"])
        })
    return result

@app.delete("/sessions/{session_id}", response_model=Dict[str, bool])
async def delete_session(session_id: str):
    """Delete a session"""
    success = session_manager.delete_session(session_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")
    
    return {"success": True}

@app.post("/validate", response_model=Dict[str, Any])
async def validate_workflow_json(workflow: Dict[str, Any]):
    """Validate an N8N workflow JSON"""
    result = WorkflowValidator.validate(workflow)
    return result

@app.get("/nodes/{node_type}", response_model=Dict[str, Any])
async def get_node_info(node_type: str):
    """Get information about a specific N8N node type"""
    node_info = get_node_details(node_type)
    if not node_info:
        raise HTTPException(status_code=404, detail=f"Node type {node_type} not found")
    
    return node_info

@app.get("/cleanup", response_model=Dict[str, int])
async def cleanup_sessions(max_age_hours: int = 24):
    """Cleanup old sessions"""
    removed_count = session_manager.cleanup_old_sessions(max_age_hours)
    return {"removed_sessions": removed_count}

# Error handlers
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"}
    )

# Startup event
@app.on_event("startup")
async def startup_event():
    logger.info("N8N Workflow Generator API starting up")
    # Cleanup old sessions on startup
    session_manager.cleanup_old_sessions()

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("N8N Workflow Generator API shutting down")