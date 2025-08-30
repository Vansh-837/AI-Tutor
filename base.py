# AI Learning System - Base Classes and Mixins
"""
Base classes and mixins providing common functionality.
Following DRY principle and Single Responsibility Principle.
"""
import time
from abc import ABC, abstractmethod
from typing import List, Any


class BaseParser(ABC):
    """Abstract base class for all parsers"""
    
    @abstractmethod
    def parse(self, text: str, **kwargs) -> Any:
        """Parse text into structured format"""
        pass
    
    def _extract_field_value(self, text: str, field_name: str, separator: str = ":") -> str:
        """Common method to extract field values from text"""
        for line in text.split("\n"):
            line = line.strip()
            if line.startswith(f"{field_name}{separator}"):
                return line.split(separator, 1)[1].strip()
        return ""
    
    def _extract_list_field(self, text: str, field_name: str, delimiter: str = "|") -> List[str]:
        """Common method to extract list fields from text"""
        field_value = self._extract_field_value(text, field_name)
        if field_value:
            return [item.strip() for item in field_value.split(delimiter) if item.strip()]
        return []


class TimingMixin:
    """Mixin for timing operations (DRY principle)"""
    
    def time_operation(self, operation_name: str, operation_func, *args, **kwargs):
        """Time an operation and print results"""
        print(f"🔄 {operation_name}...")
        start_time = time.time()
        result = operation_func(*args, **kwargs)
        duration = time.time() - start_time
        print(f"⚡ {operation_name} completed in {duration:.1f}s")
        return result
