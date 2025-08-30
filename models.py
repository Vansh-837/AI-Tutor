# AI Learning System - Data Models
"""
Data classes and enums for the learning system.
Following the Single Responsibility Principle.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List


class DifficultyLevel(Enum):
    """Learning difficulty levels"""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


@dataclass
class SmartQuestion:
    """Question structure with metadata"""
    id: str
    text: str
    difficulty: str
    category: str
    purpose: str
    expected_keywords: List[str]
    scoring_rubric: Dict[str, str]


@dataclass
class UserResponse:
    """User's answer with evaluation"""
    question_id: str
    answer: str
    score: int
    evaluation_reasoning: str


@dataclass
class Assessment:
    """Complete learning assessment"""
    overall_level: DifficultyLevel
    strengths: List[str]
    weaknesses: List[str]
    confidence_score: float
    detailed_analysis: str
    learning_gaps: List[str]
    recommended_focus_areas: List[str]


@dataclass
class LearningStep:
    """Individual step in learning roadmap"""
    title: str
    description: str
    estimated_time: str
    resources: List[str]
    success_criteria: List[str]
