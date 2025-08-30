# AI Learning System - Protocols and Interfaces
"""
Protocol definitions following Interface Segregation Principle.
These define contracts that implementations must follow.
"""
from typing import Protocol, Dict, List


class AIClientProtocol(Protocol):
    """Protocol defining AI client interface"""
    def generate_response(self, prompt: str, temperature: float = 0.7, max_tokens: int = 800) -> str:
        """Generate AI response"""
        ...


class ResourceFetcherProtocol(Protocol):
    """Protocol for resource fetching services"""
    def fetch_links(self, query: str, num_results: int = 5) -> List[str]:
        """Fetch educational resources"""
        ...


class TextParserProtocol(Protocol):
    """Protocol for text parsing services"""
    def parse_structured_response(self, text: str, **kwargs) -> Dict:
        """Parse structured text response"""
        ...
