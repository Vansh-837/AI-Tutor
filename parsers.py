# AI Learning System - Parsers
"""
Specialized parsers following Single Responsibility Principle.
Each parser handles a specific type of content parsing.
"""
import re
from typing import List, Optional
from base import BaseParser
from models import SmartQuestion, Assessment, DifficultyLevel
from config import SystemConfig


class QuestionParser(BaseParser):
    """Parser specifically for AI-generated questions"""
    
    def parse(self, response: str, topic: str) -> List[SmartQuestion]:
        """Parse AI response into question objects"""
        questions = []
        question_parts = re.split(r"Q\d+:", response)[1:]

        for i, part in enumerate(question_parts):
            question = self._parse_single_question(part, topic, i)
            if question:
                questions.append(question)

        return questions
    
    def _parse_single_question(self, part: str, topic: str, index: int) -> Optional[SmartQuestion]:
        """Parse a single question part"""
        lines = [line.strip() for line in part.split("\n") if line.strip()]
        
        question_text = ""
        difficulty = "intermediate"
        keywords = []
        purpose = "Assess understanding"

        for line in lines:
            if not line.startswith(("Level:", "Keywords:", "Purpose:")):
                if not question_text:
                    question_text = line
            elif line.startswith("Level:"):
                level_text = line.split(":", 1)[1].strip().lower()
                if level_text in ["beginner", "intermediate", "advanced"]:
                    difficulty = level_text
            elif line.startswith("Keywords:"):
                keywords = [k.strip() for k in line.split(":", 1)[1].split(",")]
            elif line.startswith("Purpose:"):
                purpose = line.split(":", 1)[1].strip()

        if question_text:
            return SmartQuestion(
                id=f"{topic.replace(' ', '_').lower()}_q{index+1}",
                text=question_text,
                difficulty=difficulty,
                category="assessment",
                purpose=purpose,
                expected_keywords=keywords,
                scoring_rubric=SystemConfig.DEFAULT_SCORING_RUBRIC,
            )
        return None


class AssessmentParser(BaseParser):
    """Parser specifically for AI-generated assessments"""
    
    def parse(self, ai_response: str, avg_score: float) -> Assessment:
        """Parse assessment with encouraging defaults"""
        # Default values
        level = DifficultyLevel.INTERMEDIATE
        strengths = ["Shows genuine interest in learning", "Demonstrates effort in responses", "Has potential for growth"]
        weaknesses = ["Could benefit from more practice", "May need additional support with concepts"]
        gaps = ["Would benefit from reviewing fundamentals", "Could use more examples", "Practice applying concepts"]
        focus = ["Review core concepts", "Practice with examples", "Build confidence through repetition"]
        confidence = max(avg_score / 10, 0.1)
        analysis = "You're making a great effort to learn! With some focused practice, you'll see wonderful improvement in your understanding."

        # Parse AI response
        for line in ai_response.split("\n"):
            line = line.strip()

            if line.startswith("LEVEL:"):
                level = self._parse_difficulty_level(line)
            elif line.startswith("STRENGTHS:"):
                parsed_strengths = self._extract_list_field(ai_response, "STRENGTHS")
                if parsed_strengths:
                    strengths = parsed_strengths
            elif line.startswith("WEAKNESSES:"):
                parsed_weaknesses = self._extract_list_field(ai_response, "WEAKNESSES")
                if parsed_weaknesses:
                    weaknesses = parsed_weaknesses
            elif line.startswith("GAPS:"):
                parsed_gaps = self._extract_list_field(ai_response, "GAPS")
                if parsed_gaps:
                    gaps = parsed_gaps
            elif line.startswith("FOCUS:"):
                parsed_focus = self._extract_list_field(ai_response, "FOCUS")
                if parsed_focus:
                    focus = parsed_focus
            elif line.startswith("CONFIDENCE:"):
                confidence = self._parse_confidence_score(line, confidence)
            elif line.startswith("ANALYSIS:"):
                parsed_analysis = self._extract_field_value(ai_response, "ANALYSIS")
                if parsed_analysis:
                    analysis = parsed_analysis

        return Assessment(
            overall_level=level,
            strengths=strengths,
            weaknesses=weaknesses,
            confidence_score=confidence,
            detailed_analysis=analysis,
            learning_gaps=gaps,
            recommended_focus_areas=focus,
        )
    
    def _parse_difficulty_level(self, line: str) -> DifficultyLevel:
        """Parse difficulty level from line"""
        level_text = line.split(":", 1)[1].strip().lower()
        if "beginner" in level_text:
            return DifficultyLevel.BEGINNER
        elif "advanced" in level_text:
            return DifficultyLevel.ADVANCED
        return DifficultyLevel.INTERMEDIATE
    
    def _parse_confidence_score(self, line: str, default: float) -> float:
        """Parse confidence score from line"""
        try:
            conf_text = line.split(":", 1)[1].strip()
            confidence = float(re.findall(r"0?\.\d+|\d+\.\d+", conf_text)[0])
            return min(max(confidence, 0.0), 1.0)
        except:
            return default
