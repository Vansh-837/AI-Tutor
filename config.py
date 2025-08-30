# AI Learning System - Configuration Module
"""
System-wide configuration constants and settings.
Following DRY principle by centralizing all constants.
"""


class SystemConfig:
    """System-wide configuration constants"""
    DEFAULT_TEMPERATURE = 0.7
    DEFAULT_MAX_TOKENS = 800
    DEFAULT_TIMEOUT = 25
    WARMUP_TIMEOUT = 15
    TAVILY_TIMEOUT = 15
    
    # Scoring patterns (reused across multiple methods)
    SCORE_PATTERNS = [
        r"SCORE:\s*(\d+)",
        r"(\d+)/10",
        r"(\d+)\s*out\s*of\s*10", 
        r"Rate.*?(\d+)",
        r"Score.*?(\d+)",
    ]
    
    # Common scoring rubric
    DEFAULT_SCORING_RUBRIC = {
        "excellent": "Comprehensive understanding with key concepts",
        "good": "Good grasp with minor gaps", 
        "fair": "Basic understanding",
        "poor": "Limited or incorrect understanding",
    }
