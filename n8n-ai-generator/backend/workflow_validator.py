"""
This module handles validation of N8N workflows.
It provides functionality to check if a workflow JSON is valid
according to the N8N workflow structure requirements.
"""

import json
from n8n_knowledge_enhanced import validate_workflow

class WorkflowValidator:
    """
    Validates N8N workflows and provides error messages for invalid workflows.
    """
    
    @staticmethod
    def validate_json_structure(json_string):
        """
        Validate that the string is valid JSON.
        
        Args:
            json_string (str): JSON string to validate
            
        Returns:
            tuple: (is_valid, parsed_json or error_message)
        """
        try:
            parsed_json = json.loads(json_string)
            return True, parsed_json
        except json.JSONDecodeError as e:
            return False, f"Invalid JSON: {str(e)}"
    
    @staticmethod
    def validate(workflow_json):
        """
        Validate the workflow JSON against N8N workflow requirements.
        
        Args:
            workflow_json (dict): The workflow JSON to validate
            
        Returns:
            dict: Result with 'valid' and 'errors' keys
        """
        # Use the validation function from n8n_knowledge_enhanced
        is_valid, errors = validate_workflow(workflow_json)
        
        if is_valid:
            return {"valid": True, "errors": []}
        else:
            return {"valid": False, "errors": [errors]}
    
    @staticmethod
    def extract_workflow_from_text(text):
        """
        Attempt to extract a JSON workflow from text that might contain
        explanations or other content around the JSON.
        
        Args:
            text (str): Text that might contain JSON workflow
            
        Returns:
            tuple: (success, workflow_json or error_message)
        """
        try:
            # Find JSON within the text
            # Look for common patterns of JSON in LLM output
            json_start_markers = [
                '```json', 
                '```\n{', 
                'Here is the JSON workflow:', 
                'The generated n8n workflow JSON is:'
            ]
            json_end_markers = ['```', '\n\n']
            
            # Find potential JSON content
            extracted_json = text
            
            # Try to find the start of JSON
            for marker in json_start_markers:
                if marker in text:
                    extracted_json = text.split(marker, 1)[1]
                    break
            
            # Try to find the end of JSON
            for marker in json_end_markers:
                if marker in extracted_json:
                    extracted_json = extracted_json.split(marker, 1)[0]
            
            # Clean up the extracted JSON
            extracted_json = extracted_json.strip()
            
            # If it doesn't start with {, it's probably not JSON
            if not extracted_json.startswith('{'):
                return False, "Could not find valid JSON workflow in the text"
            
            # Try to parse the extracted JSON
            parsed_json = json.loads(extracted_json)
            
            # Validate the parsed JSON as a workflow
            is_valid, errors = validate_workflow(parsed_json)
            
            if is_valid:
                return True, parsed_json
            else:
                return False, f"Extracted JSON is not a valid workflow: {errors}"
            
        except Exception as e:
            return False, f"Error extracting workflow: {str(e)}"
