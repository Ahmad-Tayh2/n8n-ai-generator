"""
This module handles session management for the N8N workflow generator.
It provides functionality to store and retrieve conversation history.
"""

from datetime import datetime
import uuid

class SessionManager:
    """
    Manages sessions for conversation history.
    This is a simple in-memory implementation that could be replaced
    with a database-backed implementation for production use.
    """
    
    def __init__(self):
        """Initialize the session manager with an empty sessions dictionary."""
        self.sessions = {}
    
    def create_session(self):
        """
        Create a new session with a unique ID.
        
        Returns:
            str: The session ID
        """
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            "created_at": datetime.now(),
            "last_activity": datetime.now(),
            "conversation_history": []
        }
        return session_id
    
    def get_session(self, session_id):
        """
        Get a session by ID.
        
        Args:
            session_id (str): The session ID
            
        Returns:
            dict or None: The session data or None if not found
        """
        return self.sessions.get(session_id)
    
    def add_message(self, session_id, role, content):
        """
        Add a message to a session's conversation history.
        
        Args:
            session_id (str): The session ID
            role (str): The role of the sender ('user' or 'assistant')
            content (str): The message content
            
        Returns:
            bool: True if successful, False if session not found
        """
        session = self.get_session(session_id)
        if not session:
            return False
        
        session["conversation_history"].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        session["last_activity"] = datetime.now()
        return True
    
    def get_conversation_history(self, session_id):
        """
        Get the conversation history for a session.
        
        Args:
            session_id (str): The session ID
            
        Returns:
            list or None: The conversation history or None if session not found
        """
        session = self.get_session(session_id)
        if not session:
            return None
        
        # Update last activity time
        session["last_activity"] = datetime.now()
        
        # Return conversation history in a format compatible with the LLM API
        return [
            {"role": msg["role"], "content": msg["content"]}
            for msg in session["conversation_history"]
        ]
    
    def clear_session(self, session_id):
        """
        Clear a session's conversation history.
        
        Args:
            session_id (str): The session ID
            
        Returns:
            bool: True if successful, False if session not found
        """
        session = self.get_session(session_id)
        if not session:
            return False
        
        session["conversation_history"] = []
        session["last_activity"] = datetime.now()
        return True
    
    def delete_session(self, session_id):
        """
        Delete a session.
        
        Args:
            session_id (str): The session ID
            
        Returns:
            bool: True if successful, False if session not found
        """
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False
    
    def cleanup_old_sessions(self, max_age_hours=24):
        """
        Remove sessions older than the specified age.
        
        Args:
            max_age_hours (int): Maximum age in hours
            
        Returns:
            int: Number of sessions removed
        """
        now = datetime.now()
        sessions_to_remove = []
        
        for session_id, session in self.sessions.items():
            age = now - session["last_activity"]
            if age.total_seconds() > max_age_hours * 3600:
                sessions_to_remove.append(session_id)
        
        for session_id in sessions_to_remove:
            self.delete_session(session_id)
        
        return len(sessions_to_remove)
