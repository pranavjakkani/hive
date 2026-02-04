"""
Tool integration base classes and registry.

This module provides the abstraction layer for tool integrations in the Aden framework.

Usage:
    from aden_tools.tools.base import ToolIntegration, ToolCapability, get_registry
    
    # Define a tool
    class MyTool(ToolIntegration):
        @property
        def metadata(self):
            return ToolMetadata(
                name="my_tool",
                description="Does something useful",
                version="1.0.0",
                author="Your Name",
                category="integration"
            )
        
        def capabilities(self):
            return [
                ToolCapability(
                    name="do_thing",
                    description="Do a thing",
                    action="my_tool.do_thing",
                    input_schema={"param": {"type": "string"}},
                    output_schema={"type": "object"}
                )
            ]
        
        # ... implement other abstract methods
    
    # Register and use
    registry = get_registry()
    registry.register(MyTool())
    result = registry.execute("my_tool", "do_thing", {"param": "value"})
"""

from .tool_base import ToolIntegration, ToolCapability, ToolMetadata
from .tool_registry import ToolRegistry, get_registry

__all__ = [
    "ToolIntegration",
    "ToolCapability",
    "ToolMetadata",
    "ToolRegistry",
    "get_registry",
]