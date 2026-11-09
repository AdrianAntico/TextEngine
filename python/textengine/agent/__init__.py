"""Bounded agent access to the existing TextEngine public implementation.
No MCP dependency is imported by this module or by textengine itself.
"""
from .interface import capabilities, parameters, example, explain_error, construct, Workspace
__all__ = ["capabilities", "parameters", "example", "explain_error", "construct", "Workspace"]
