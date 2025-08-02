"""
This module contains the enhanced knowledge base for N8N nodes and workflow structure.
It provides a comprehensive representation of N8N nodes and their properties
that can be used to generate production-ready workflows.
"""

# Enhanced N8N knowledge for better workflow generation
def get_n8n_knowledge():
    """Returns a string containing essential knowledge about N8N workflows and nodes."""
    return """
    N8N WORKFLOW GENERATION GUIDELINES:

    CRITICAL REQUIREMENTS:
    1. ALWAYS include "meta" object in the workflow root
    2. Use correct node types and typeVersions
    3. Ensure proper positioning for visual layout
    4. Include realistic credentials and parameters
    5. Use proper expression syntax for data references
    6. MOST IMPORTANT: ALWAYS create proper connections between ALL nodes

    WORKFLOW STRUCTURE:
    {
      "meta": {
        "instanceId": "n8n-workflow-generator"
      },
      "nodes": [...],
      "connections": {...},
      "active": false,
      "settings": {
        "executionOrder": "v1"
      },
      "staticData": {},
      "name": "Workflow Name",
      "tags": []
    }

    CONNECTIONS CRITICAL RULES:
    1. NEVER leave the connections object empty - this breaks n8n imports
    2. Reference nodes by their NAME property (not ID)
    3. Use "main" key for primary data flow connections
    4. Every node (except final output nodes) must have outgoing connections
    5. Connection structure: "SourceNodeName": { "main": [[{ "node": "TargetNodeName", "type": "main", "index": 0 }]] }

    CORRECT CONNECTION EXAMPLES:
    
    Example 1 - Simple Linear Flow:
    {
      "connections": {
        "Manual Trigger": {
          "main": [
            [
              {
                "node": "HTTP Request",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "HTTP Request": {
          "main": [
            [
              {
                "node": "Set Data",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      }
    }

    Example 2 - Branching Flow (one source to multiple targets):
    {
      "connections": {
        "Webhook": {
          "main": [
            [
              {
                "node": "Validate Data",
                "type": "main",
                "index": 0
              },
              {
                "node": "Log Request",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      }
    }

    Example 3 - Conditional Flow (IF node):
    {
      "connections": {
        "Check Condition": {
          "main": [
            [
              {
                "node": "True Path",
                "type": "main",
                "index": 0
              }
            ],
            [
              {
                "node": "False Path",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      }
    }

    COMMON NODES WITH CORRECT CONFIGURATIONS:

    1. GOOGLE DRIVE TRIGGER:
    {
      "parameters": {
        "resource": "file",
        "operation": "watch",
        "folderId": {
          "__rl": true,
          "value": "",
          "mode": "list"
        },
        "simple": false,
        "updateFields": {},
        "options": {}
      },
      "name": "Google Drive Trigger",
      "type": "n8n-nodes-base.googleDriveTrigger",
      "typeVersion": 1,
      "position": [300, 400],
      "id": "google-drive-trigger",
      "credentials": {
        "googleDriveOAuth2Api": {
          "id": "google-drive-oauth",
          "name": "Google Drive OAuth2"
        }
      }
    }

    2. GMAIL SEND:
    {
      "parameters": {
        "resource": "message",
        "operation": "send",
        "message": {
          "to": "recipient@example.com",
          "subject": "Subject",
          "body": "Email body with expressions like {{ $json.fileName }}"
        },
        "options": {}
      },
      "name": "Send Email",
      "type": "n8n-nodes-base.gmail",
      "typeVersion": 1,
      "position": [600, 400],
      "id": "gmail-send",
      "credentials": {
        "gmailOAuth2": {
          "id": "gmail-oauth",
          "name": "Gmail OAuth2"
        }
      }
    }

    3. HTTP REQUEST:
    {
      "parameters": {
        "method": "GET",
        "url": "https://api.example.com/data",
        "authentication": "none",
        "options": {
          "timeout": 10000
        }
      },
      "name": "HTTP Request",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [400, 400],
      "id": "http-request"
    }

    4. SET NODE:
    {
      "parameters": {
        "mode": "manual",
        "duplicateItem": false,
        "assignments": {
          "assignments": [
            {
              "id": "uuid-here",
              "name": "propertyName",
              "value": "propertyValue",
              "type": "string"
            }
          ]
        },
        "options": {}
      },
      "name": "Set Values",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [400, 400],
      "id": "set-node"
    }

    5. IF NODE:
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict"
          },
          "conditions": [
            {
              "id": "condition-uuid",
              "leftValue": "={{ $json.status }}",
              "rightValue": "success",
              "operator": {
                "type": "string",
                "operation": "equals"
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "name": "Check Condition",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.1,
      "position": [400, 400],
      "id": "if-node"
    }

    6. WEBHOOK TRIGGER:
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "webhook-path",
        "responseMode": "onReceived",
        "options": {}
      },
      "name": "Webhook",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "position": [300, 400],
      "id": "webhook-trigger",
      "webhookId": "webhook-uuid"
    }

    7. SLACK NODE:
    {
      "parameters": {
        "resource": "message",
        "operation": "post",
        "channel": "#general",
        "text": "Message text with {{ $json.data }}",
        "otherOptions": {}
      },
      "name": "Send Slack Message",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2.1,
      "position": [600, 400],
      "id": "slack-send",
      "credentials": {
        "slackOAuth2Api": {
          "id": "slack-oauth",
          "name": "Slack OAuth2"
        }
      }
    }

    POSITIONING GUIDELINES:
    - Start nodes: position [300, 400]
    - Subsequent nodes: increment X by 300 (600, 900, 1200...)
    - Parallel branches: adjust Y coordinates (300, 500, 700...)

    EXPRESSION SYNTAX:
    - Use {{ $json.propertyName }} for accessing data
    - Use {{ $node["NodeName"].json.property }} for specific node data
    - Use {{ $workflow.name }} for workflow properties

    CREDENTIALS:
    - Always include credentials object for nodes that require authentication
    - Use realistic credential names and IDs
    - Include proper credential types for each service

    CONNECTIONS STRUCTURE:
    CRITICAL: ALL NODES MUST BE PROPERLY CONNECTED! Empty connection arrays will break the workflow.

    COMPLETE WORKING WORKFLOW EXAMPLES:

    Example 1 - Simple Email Automation:
    {
      "meta": {
        "instanceId": "email-automation"
      },
      "nodes": [
        {
          "name": "Manual Trigger",
          "type": "n8n-nodes-base.manualTrigger",
          "typeVersion": 1,
          "position": [300, 400],
          "parameters": {}
        },
        {
          "name": "Get User Data",
          "type": "n8n-nodes-base.httpRequest",
          "typeVersion": 4.1,
          "position": [600, 400],
          "parameters": {
            "url": "https://jsonplaceholder.typicode.com/users/1",
            "method": "GET"
          }
        },
        {
          "name": "Send Email",
          "type": "n8n-nodes-base.emailSend",
          "typeVersion": 2,
          "position": [900, 400],
          "parameters": {
            "fromEmail": "noreply@example.com",
            "toEmail": "{{ $json.email }}",
            "subject": "Welcome {{ $json.name }}",
            "text": "Hello {{ $json.name }}, welcome!"
          },
          "credentials": {
            "smtp": {
              "id": "smtp-creds",
              "name": "SMTP"
            }
          }
        }
      ],
      "connections": {
        "Manual Trigger": {
          "main": [
            [
              {
                "node": "Get User Data",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Get User Data": {
          "main": [
            [
              {
                "node": "Send Email",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      },
      "active": false,
      "settings": {
        "executionOrder": "v1"
      },
      "staticData": {},
      "name": "Email Automation",
      "tags": []
    }

    Example 2 - Webhook with Conditional Logic:
    {
      "meta": {
        "instanceId": "webhook-conditional"
      },
      "nodes": [
        {
          "name": "Webhook",
          "type": "n8n-nodes-base.webhook",
          "typeVersion": 2,
          "position": [300, 400],
          "parameters": {
            "httpMethod": "POST",
            "path": "automation",
            "responseMode": "onReceived"
          },
          "webhookId": "webhook-automation"
        },
        {
          "name": "Check Type",
          "type": "n8n-nodes-base.if",
          "typeVersion": 2,
          "position": [600, 400],
          "parameters": {
            "conditions": {
              "options": {
                "caseSensitive": true,
                "leftValue": "",
                "typeValidation": "strict"
              },
              "conditions": [
                {
                  "leftValue": "={{ $json.type }}",
                  "rightValue": "urgent",
                  "operator": {
                    "type": "string",
                    "operation": "equals"
                  }
                }
              ],
              "combinator": "and"
            }
          }
        },
        {
          "name": "Send Urgent Notification",
          "type": "n8n-nodes-base.slack",
          "typeVersion": 2.1,
          "position": [900, 300],
          "parameters": {
            "resource": "message",
            "operation": "post",
            "channel": "#alerts",
            "text": "🚨 URGENT: {{ $json.message }}"
          },
          "credentials": {
            "slackOAuth2Api": {
              "id": "slack-oauth",
              "name": "Slack OAuth2"
            }
          }
        },
        {
          "name": "Log Normal Request",
          "type": "n8n-nodes-base.set",
          "typeVersion": 3.2,
          "position": [900, 500],
          "parameters": {
            "assignments": {
              "assignments": [
                {
                  "id": "log-entry",
                  "name": "log_entry",
                  "value": "Normal request: {{ $json.message }}",
                  "type": "string"
                }
              ]
            }
          }
        }
      ],
      "connections": {
        "Webhook": {
          "main": [
            [
              {
                "node": "Check Type",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Check Type": {
          "main": [
            [
              {
                "node": "Send Urgent Notification",
                "type": "main",
                "index": 0
              }
            ],
            [
              {
                "node": "Log Normal Request",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      },
      "active": false,
      "settings": {
        "executionOrder": "v1"
      },
      "staticData": {},
      "name": "Webhook Conditional",
      "tags": []
    }
    
    "connections": {
      "sourceNodeName": {
        "main": [
          [
            {
              "node": "targetNodeName",
              "type": "main",
              "index": 0
            }
          ]
        ]
      }
    }

    COMPLETE CONNECTION EXAMPLES:

    SIMPLE LINEAR FLOW:
    "connections": {
      "Webhook Trigger": {
        "main": [
          [
            {
              "node": "Process Data",
              "type": "main",
              "index": 0
            }
          ]
        ]
      },
      "Process Data": {
        "main": [
          [
            {
              "node": "Send Email",
              "type": "main",
              "index": 0
            }
          ]
        ]
      }
    }

    PARALLEL FLOW (ONE NODE TO MULTIPLE):
    "connections": {
      "Extract Customer Data": {
        "main": [
          [
            {
              "node": "Add to HubSpot CRM",
              "type": "main",
              "index": 0
            },
            {
              "node": "Get HTML Template",
              "type": "main",
              "index": 0
            },
            {
              "node": "Check Plan Type",
              "type": "main",
              "index": 0
            }
          ]
        ]
      }
    }

    CONDITIONAL FLOW (IF NODE WITH TRUE/FALSE BRANCHES):
    "connections": {
      "Check Plan Type": {
        "main": [
          [
            {
              "node": "Send Premium Email",
              "type": "main",
              "index": 0
            }
          ],
          [
            {
              "node": "Send Basic Email",
              "type": "main",
              "index": 0
            }
          ]
        ]
      }
    }

    CONVERGING FLOW (MULTIPLE NODES TO ONE):
    "connections": {
      "Send Premium Email": {
        "main": [
          [
            {
              "node": "Send Slack Notification",
              "type": "main",
              "index": 0
            }
          ]
        ]
      },
      "Send Basic Email": {
        "main": [
          [
            {
              "node": "Send Slack Notification",
              "type": "main",
              "index": 0
            }
          ]
        ]
      }
    }

    CONNECTION RULES:
    1. Use NODE NAMES (not IDs) in connections
    2. First array element [0] = TRUE path for IF nodes
    3. Second array element [1] = FALSE path for IF nodes
    4. All processing nodes MUST have outgoing connections
    5. Only terminal nodes (email, slack, notifications) can have no outgoing connections
    6. Each connection object must have: "node", "type": "main", "index": 0

    IMPORTANT NOTES:
    - typeVersion should match the latest version for each node type
    - All nodes need unique IDs (use descriptive kebab-case)
    - Parameters should match the actual n8n node requirements
    - Include proper error handling where applicable
    - Set active to false by default for safety
    - Include meta object with instanceId
    - Use proper settings structure
    - NEVER leave connection arrays empty - this breaks the workflow!

    COMPLETE WORKFLOW EXAMPLE WITH PROPER CONNECTIONS:

    {
      "meta": {
        "instanceId": "customer-onboarding-example"
      },
      "nodes": [
        {
          "name": "Webhook Trigger",
          "type": "n8n-nodes-base.webhook",
          "typeVersion": 2,
          "position": [300, 400],
          "parameters": {
            "httpMethod": "POST",
            "path": "new-signup",
            "responseMode": "onReceived"
          }
        },
        {
          "name": "Extract Customer Data",
          "type": "n8n-nodes-base.set",
          "typeVersion": 3.4,
          "position": [600, 400],
          "parameters": {
            "mode": "manual",
            "assignments": {
              "assignments": [
                {
                  "id": "uuid1",
                  "name": "firstName",
                  "value": "={{ $json.userData.firstName }}",
                  "type": "string"
                }
              ]
            }
          }
        },
        {
          "name": "Check Plan Type",
          "type": "n8n-nodes-base.if",
          "typeVersion": 2.1,
          "position": [900, 400],
          "parameters": {
            "conditions": {
              "conditions": [
                {
                  "leftValue": "={{ $json.planType }}",
                  "rightValue": "premium",
                  "operator": {
                    "type": "string",
                    "operation": "equals"
                  }
                }
              ]
            }
          }
        },
        {
          "name": "Send Premium Email",
          "type": "n8n-nodes-base.sendGrid",
          "typeVersion": 1.1,
          "position": [1200, 300],
          "parameters": {
            "to": "={{ $json.email }}",
            "subject": "Welcome Premium Customer!"
          }
        },
        {
          "name": "Send Basic Email",
          "type": "n8n-nodes-base.sendGrid",
          "typeVersion": 1.1,
          "position": [1200, 500],
          "parameters": {
            "to": "={{ $json.email }}",
            "subject": "Welcome!"
          }
        }
      ],
      "connections": {
        "Webhook Trigger": {
          "main": [
            [
              {
                "node": "Extract Customer Data",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Extract Customer Data": {
          "main": [
            [
              {
                "node": "Check Plan Type",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Check Plan Type": {
          "main": [
            [
              {
                "node": "Send Premium Email",
                "type": "main",
                "index": 0
              }
            ],
            [
              {
                "node": "Send Basic Email",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      },
      "active": false,
      "settings": {
        "executionOrder": "v1"
      },
      "staticData": {},
      "name": "Customer Onboarding Example",
      "tags": []
    }
    """

# Get more detailed information about a specific node type
def get_node_details(node_type):
    """
    Returns detailed information about a specific node type.
    """
    node_details = {
        "httpRequest": {
            "description": "Make an HTTP request to any URL/API.",
            "parameters": {
                "url": "The URL to make the request to",
                "method": "HTTP method (GET, POST, PUT, DELETE, etc.)",
                "headers": "HTTP headers to include",
                "query": "Query parameters",
                "body": "Request body for POST/PUT requests",
                "authentication": "Authentication method",
                "options": "Additional options"
            }
        },
        "webhook": {
            "description": "Creates a webhook which can trigger a workflow on incoming HTTP requests.",
            "parameters": {
                "path": "The path for the webhook URL",
                "httpMethod": "HTTP method to listen for",
                "responseMode": "When to respond (immediately or after workflow execution)",
                "responseCode": "HTTP status code to return",
                "responseData": "Data to return in the response"
            }
        },
        "set": {
            "description": "Sets values on items.",
            "parameters": {
                "values": "The values to set on the item (key-value pairs)",
                "options": "Additional options like 'dotNotation' to use dot notation for keys"
            }
        },
        "if": {
            "description": "Conditionally routes workflow execution based on comparison operations.",
            "parameters": {
                "conditions": "The conditions to evaluate (value1, operation, value2)",
                "combineOperation": "How to combine multiple conditions (AND/OR)"
            }
        },
        "function": {
            "description": "Runs custom JavaScript code.",
            "parameters": {
                "functionCode": "The JavaScript code to execute"
            }
        }
    }
    
    return node_details.get(node_type, {"description": "Node details not available", "parameters": {}})

# Validate workflow structure
def validate_workflow(workflow_json):
    """
    Validates the structure of a workflow JSON.
    Returns (is_valid, error_message)
    """
    try:
        # Check if it's a dictionary
        if not isinstance(workflow_json, dict):
            return False, "Workflow must be a JSON object"
        
        # Check for required top-level keys
        if "nodes" not in workflow_json:
            return False, "Workflow must contain 'nodes' array"
        
        if "connections" not in workflow_json:
            return False, "Workflow must contain 'connections' object"
        
        # Check nodes structure
        if not isinstance(workflow_json["nodes"], list):
            return False, "'nodes' must be an array"
        
        # Check each node for required fields
        node_ids = set()
        for node in workflow_json["nodes"]:
            if not isinstance(node, dict):
                return False, "Each node must be an object"
            
            # Check required node properties
            for prop in ["name", "type"]:
                if prop not in node:
                    return False, f"Node missing required property: {prop}"
            
            # Check for duplicate names (connections use names not IDs)
            if node["name"] in node_ids:
                return False, f"Duplicate node name: {node['name']}"
            
            node_ids.add(node["name"])
            
            # Check parameters
            if "parameters" not in node:
                return False, f"Node {node['name']} missing 'parameters' object"
            
            if not isinstance(node["parameters"], dict):
                return False, f"Node {node['name']} 'parameters' must be an object"
        
        # Check connections structure
        if not isinstance(workflow_json["connections"], dict):
            return False, "'connections' must be an object"
        
        # Track nodes with outgoing connections to verify flow completeness
        nodes_with_outgoing_connections = set()
        target_nodes = set()
        
        # Validate connections reference existing nodes
        for source_name, connections in workflow_json["connections"].items():
            if source_name not in node_ids:
                return False, f"Connection references non-existent source node: {source_name}"
            
            if not isinstance(connections, dict):
                return False, f"Connections for node {source_name} must be an object"
            
            # Check 'main' connections
            if "main" in connections:
                if not isinstance(connections["main"], list):
                    return False, f"'main' connections for node {source_name} must be an array"
                
                # Check for empty main connections list - common error
                if len(connections["main"]) == 0:
                    return False, f"Node '{source_name}' has empty connections array. All nodes must be properly connected."
                
                has_valid_connection = False
                
                for i, outputs in enumerate(connections["main"]):
                    if not isinstance(outputs, list):
                        return False, f"Outputs at index {i} for node {source_name} must be an array"
                    
                    # Check for empty output connections
                    if len(outputs) == 0:
                        return False, f"Node '{source_name}' has empty output connection at index {i}. All outputs must connect to at least one node."
                    
                    for output in outputs:
                        if not isinstance(output, dict):
                            return False, f"Each output connection must be an object"
                        
                        if "node" not in output:
                            return False, f"Output connection missing 'node' property"
                        
                        if output["node"] not in node_ids:
                            return False, f"Connection references non-existent target node: {output['node']}"
                        
                        # Valid connection found
                        has_valid_connection = True
                        target_nodes.add(output["node"])
                
                if has_valid_connection:
                    nodes_with_outgoing_connections.add(source_name)
        
        # Check for disconnected nodes (except for terminal nodes)
        start_nodes = set(node["name"] for node in workflow_json["nodes"] 
                          if node["type"].endswith("Trigger") or node["type"].endswith("webhook"))
        
        # All nodes except terminal output nodes should have outgoing connections
        for node in workflow_json["nodes"]:
            node_name = node["name"]
            # Skip checking output nodes (e.g., email senders, slack notifications) - they don't need outgoing connections
            if any(term in node_name.lower() for term in ["email", "slack", "notification", "send"]):
                continue
            
            if node_name not in nodes_with_outgoing_connections and node_name not in target_nodes:
                return False, f"Node '{node_name}' is disconnected. Every node must be part of the workflow."
        
        return True, ""
        
    except Exception as e:
        return False, f"Validation error: {str(e)}"
