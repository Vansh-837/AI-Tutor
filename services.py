# AI Learning System - Services
"""
Business logic services following Single Responsibility Principle.
Each service handles a specific domain functionality.
"""
import re
import time
from typing import List
from protocols import AIClientProtocol
from parsers import QuestionParser
from models import SmartQuestion
from config import SystemConfig


class QuestionGenerator:
    """Service for generating questions (Single Responsibility)"""
    
    def __init__(self, ai_client: AIClientProtocol, parser: QuestionParser):
        self.ai_client = ai_client
        self.parser = parser
    
    def generate_questions(self, topic: str, num_questions: int = 4) -> List[SmartQuestion]:
        """Generate assessment questions using AI"""
        prompt = self._create_question_prompt(topic, num_questions)
        
        print(f"🔄 Generating {num_questions} questions for {topic}...")
        start_time = time.time()

        ai_response = self.ai_client.generate_response(prompt, temperature=0.4, max_tokens=600)
        
        gen_time = time.time() - start_time
        print(f"⚡ Generated in {gen_time:.1f}s")

        questions = self.parser.parse(ai_response, topic)

        if len(questions) < 2:
            print("🔄 Retrying with backup generation...")
            questions = self._generate_backup_questions(topic, num_questions)

        return questions[:num_questions]
    
    def _create_question_prompt(self, topic: str, num_questions: int) -> str:
        """Create standardized question generation prompt"""
        return f"""Generate {num_questions} assessment questions for: {topic}

Make each question test different aspects and difficulty levels.Dont give any multiple chocice or select questions.alwyas 1-2 line answer questions. no questions like "Which of the following..".  Format:

Q1: [question text]
Level: beginner/intermediate/advanced
Keywords: word1, word2, word3
Purpose: what this tests

Q2: [question text]  
Level: beginner/intermediate/advanced
Keywords: word1, word2, word3
Purpose: what this tests

Continue for all {num_questions} questions. Keep questions clear and practical."""
    
    def _generate_backup_questions(self, topic: str, num_questions: int) -> List[SmartQuestion]:
        """Generate backup questions with simpler approach"""
        backup_prompt = f"""Create {num_questions} questions about {topic}:

1. What are the key concepts in {topic}?
2. How is {topic} used in practice?
3. What are common challenges in {topic}?
4. What should beginners know about {topic}?

Answer with just the questions, one per line."""

        response = self.ai_client.generate_response(backup_prompt, temperature=0.3, max_tokens=300)

        questions = []
        for i, line in enumerate(response.split("\n")):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith("Q")):
                question_text = re.sub(r"^\d+\.?\s*", "", line)
                question_text = re.sub(r"^Q\d+:?\s*", "", question_text)

                if question_text:
                    questions.append(SmartQuestion(
                        id=f"{topic.replace(' ', '_').lower()}_backup_q{i+1}",
                        text=question_text,
                        difficulty="intermediate",
                        category="general",
                        purpose="Assess general knowledge",
                        expected_keywords=[topic.lower(), "understanding", "concept"],
                        scoring_rubric=SystemConfig.DEFAULT_SCORING_RUBRIC,
                    ))

        return questions
