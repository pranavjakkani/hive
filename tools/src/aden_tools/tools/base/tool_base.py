from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from dataclasses import dataclass

@dataclass
class ToolCapability:
    """Represents a single capability offered by a tool."""
    name: str
    description: str
    action: str
    input_schema: Dict[str, Any]
    output_schema: Dict[str, Any]

@dataclass
class ToolMetadata:
    """Metadata for a tool integration."""
    name: str
    description: str
    version: str
    author: str
    category: str

class ToolIntegration(ABC):
    """
    Base class for all tool integrations in the Aden framework.
    
    Tools inherit from this class and implement the abstract methods to:
    - Define capabilities they offer
    - Provide schema for introspection and validation
    - Handle execution of actions
    - Manage lifecycle (initialization, cleanup, validation)
    
    This abstraction enables:
    - Runtime capability discovery for agents
    - Unified error handling and logging
    - Consistent credential management
    - Automated testing and validation
    - Dynamic agent planning based on available capabilities
    """

    @property
    @abstractmethod
    def metadata(self) -> ToolMetadata:
        """
        Return metadata about this tool.
        
        Returns:
            ToolMetadata with name, description, version, author, category
        """
        pass

    @abstractmethod
    def capabilities(self) -> List[ToolCapability]:
        """
        Return list of capabilities this tool provides.
        
        Each capability represents an action agents can invoke.
        
        Returns:
            List of ToolCapability objects
            
        Example:
            return [
                ToolCapability(
                    name="read_page",
                    description="Read content from a Notion page",
                    action="notion.read_page",
                    input_schema={"page_id": {"type": "string"}},
                    output_schema={"type": "object"}
                ),
                ToolCapability(
                    name="update_page",
                    description="Update a Notion page",
                    action="notion.update_page",
                    input_schema={"page_id": {"type": "string"}, "data": {"type": "object"}},
                    output_schema={"type": "object"}
                ),
            ]
        """
        pass

    @abstractmethod
    def schema(self) -> Dict[str, Any]:
        """
        Return JSON Schema for this tool's complete interface.
        
        Used for documentation, validation, and agent planning.
        
        Returns:
            Dict with OpenAPI-like schema defining all inputs/outputs
            
        Example:
            return {
                "type": "object",
                "properties": {
                    "read_page": {
                        "type": "object",
                        "properties": {
                            "page_id": {"type": "string"}
                        },
                        "required": ["page_id"]
                    }
                }
            }
        """
        pass

    @abstractmethod
    def validate_credentials(self) -> tuple[bool, Optional[str]]:
        """
        Validate that all required credentials are available.
        
        Called when agent loads to ensure tool is ready to use.
        
        Returns:
            Tuple of (is_valid, error_message)
            - (True, None) if credentials are valid
            - (False, "error description") if missing/invalid
            
        Example:
            api_key = os.getenv("NOTION_API_KEY")
            if not api_key:
                return False, "NOTION_API_KEY environment variable not set"
            return True, None
        """
        pass

    @abstractmethod
    def execute(self, action: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute an action on this tool.
        
        Args:
            action: The action name (e.g., "read_page", "update_page")
            params: Dictionary of parameters for the action
            
        Returns:
            Dict with result or error:
            - {"success": True, "data": {...}} on success
            - {"success": False, "error": "message"} on failure
            
        Example:
            def execute(self, action: str, params: Dict[str, Any]) -> Dict[str, Any]:
                try:
                    if action == "read_page":
                        return self._read_page(params["page_id"])
                    elif action == "update_page":
                        return self._update_page(params["page_id"], params["data"])
                    else:
                        return {"success": False, "error": f"Unknown action: {action}"}
                except Exception as e:
                    return {"success": False, "error": str(e)}
        """
        pass

    def initialize(self) -> tuple[bool, Optional[str]]:
        """
        Optional: Initialize the tool (e.g., establish connections).
        
        Called once when the tool is loaded. Override if needed.
        
        Returns:
            Tuple of (success, error_message)
        """
        return True, None

    def cleanup(self) -> None:
        """
        Optional: Cleanup the tool (e.g., close connections).
        
        Called when the tool is unloaded. Override if needed.
        """
        pass

    def get_capability(self, capability_name: str) -> Optional[ToolCapability]:
        """Get a specific capability by name."""
        for cap in self.capabilities():
            if cap.name == capability_name:
                return cap
        return None

    def has_capability(self, capability_name: str) -> bool:
        """Check if this tool offers a specific capability."""
        return self.get_capability(capability_name) is not None
