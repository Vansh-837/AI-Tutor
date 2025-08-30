# AI Learning System - Core Learning System
"""
Main AI-powered learning system following SOLID principles.
Orchestrates all components using dependency injection.
"""
import os
import re
import time
from typing import List, Optional, Tuple
from dotenv import load_dotenv

from protocols import AIClientProtocol
from models import SmartQuestion, UserResponse, Assessment, LearningStep, DifficultyLevel
from ai_client import OptimizedLlama3Client
from services import QuestionGenerator
from parsers import QuestionParser, AssessmentParser
from utils import ScoreExtractor, FeedbackExtractor, ResourceFetcher


class FullyAILearningSystem:
    """Main AI-powered learning system following SOLID principles"""

    def __init__(self, ai_client: Optional[AIClientProtocol] = None):
        self.ai_client = ai_client or OptimizedLlama3Client()
        self.question_generator = QuestionGenerator(self.ai_client, QuestionParser())
        self.assessment_parser = AssessmentParser()
        self.score_extractor = ScoreExtractor()
        self.feedback_extractor = FeedbackExtractor()
        print("🧠 AI Learning System initialized - everything powered by Llama3!\n")

    def generate_smart_questions(
        self, topic: str, num_questions: int = 4
    ) -> List[SmartQuestion]:
        """Generate assessment questions using AI"""
        return self.question_generator.generate_questions(topic, num_questions)

    @staticmethod
    def fetch_tavily_links(query: str, api_key: str, num_results: int = 5) -> List[str]:
        """Fetch educational resources from Tavily API"""
        return ResourceFetcher.fetch_tavily_links(query, api_key, num_results)

    def evaluate_answer_ai(
        self, question: SmartQuestion, answer: str
    ) -> Tuple[int, str]:
        """AI-powered answer evaluation with detailed feedback"""

        # Evaluation prompt with structured format
        eval_prompt = f"""Please evaluate this student's answer with kindness and encouragement:

Question: {question.text}
Student's Answer: {answer}

Please consider:
- What the student got right (be encouraging!)
- Areas for improvement (be constructive)
- Overall understanding demonstrated
- Suggestions for learning

Provide feedback in this format:
SCORE: X/10
POSITIVE: What they did well
IMPROVE: What could be better
SUGGESTION: One helpful tip for learning

Be encouraging and supportive - remember this is a learning experience!"""

        print("🔍 AI thoughtfully evaluating your response...")
        start_time = time.time()

        evaluation = self.ai_client.generate_response(
            eval_prompt, temperature=0.3, max_tokens=300
        )

        eval_time = time.time() - start_time
        print(f"✅ Evaluation complete in {eval_time:.1f}s")

        # Extract score and reasoning using dedicated extractors
        score = self.score_extractor.extract_score(evaluation, answer)
        reasoning = self.feedback_extractor.extract_detailed_reasoning(evaluation)

        return score, reasoning

    def generate_assessment_ai(
        self, responses: List[UserResponse], topic: str
    ) -> Assessment:
        """AI-generated comprehensive assessment"""

        if not responses:
            return self._default_assessment()

        # Prepare response summary
        response_summary = []
        total_score = 0

        for i, resp in enumerate(responses, 1):
            response_summary.append(
                f"Question {i}: Score {resp.score}/10\nStudent answered: \"{resp.answer[:80]}{'...' if len(resp.answer) > 80 else ''}\"\nFeedback: {resp.evaluation_reasoning[:100]}{'...' if len(resp.evaluation_reasoning) > 100 else ''}"
            )
            total_score += resp.score

        avg_score = total_score / len(responses)

        # Assessment prompt
        assessment_prompt = f"""As a caring and experienced teacher, please provide a comprehensive assessment of this student's understanding of {topic}:

STUDENT PERFORMANCE SUMMARY:
{chr(10).join(response_summary)}

Overall Average Score: {avg_score:.1f}/10

Please provide a thoughtful, encouraging assessment:

LEVEL: beginner/intermediate/advanced (based on their demonstrated understanding)
STRENGTHS: List 3 specific strengths you observed | separated by |
WEAKNESSES: List 2-3 areas needing improvement (be constructive) | separated by |
GAPS: Identify 3 specific knowledge gaps to address | separated by |
FOCUS: Recommend 3 priority learning areas | separated by |
CONFIDENCE: Rate their confidence level 0.0-1.0 based on responses
ANALYSIS: Write 2-3 encouraging sentences about their current level and potential, acknowledging their effort and providing motivation for continued learning

Be supportive, specific, and helpful - remember this student is trying their best to learn!"""

        print("🧠 Your caring AI teacher is analyzing your responses...")
        start_time = time.time()

        ai_assessment = self.ai_client.generate_response(
            assessment_prompt, temperature=0.3, max_tokens=600
        )

        assess_time = time.time() - start_time
        print(f"📊 Thoughtful assessment completed in {assess_time:.1f}s")

        return self.assessment_parser.parse(ai_assessment, avg_score)

    def _default_assessment(self) -> Assessment:
        """Default assessment for edge cases"""
        return Assessment(
            overall_level=DifficultyLevel.BEGINNER,
            strengths=["Ready to learn"],
            weaknesses=["Needs to start learning"],
            confidence_score=0.0,
            detailed_analysis="No responses to assess",
            learning_gaps=["Complete topic coverage"],
            recommended_focus_areas=["Start with basics"],
        )

    def generate_roadmap_ai(
        self, topic: str, assessment: Assessment
    ) -> List[LearningStep]:
        """AI-generated detailed and encouraging learning roadmap"""

        # Comprehensive roadmap generation prompt
        roadmap_prompt = f"""As an experienced and caring educator, please create a detailed, personalized learning roadmap for this student studying {topic}:

STUDENT PROFILE:
- Current Level: {assessment.overall_level.value}
- Confidence Level: {assessment.confidence_score:.1f}/1.0
- Key Strengths: {' | '.join(assessment.strengths)}
- Areas for Growth: {' | '.join(assessment.weaknesses)}
- Learning Gaps: {' | '.join(assessment.learning_gaps)}
- Priority Focus: {' | '.join(assessment.recommended_focus_areas)}
- Teacher's Analysis: {assessment.detailed_analysis}

Please create 4-5 detailed learning steps that:
1. Build on their existing strengths
2. Address their specific learning gaps
3. Are appropriate for their current level
4. Include encouraging, specific guidance
5. Provide clear success measures

Format each step as:

STEP 1: [Encouraging, specific title]
DESC: [Detailed description of what they'll learn and why it's important for them specifically - 2-3 sentences]
TIME: [Realistic time estimate considering their level]
RESOURCES: [3-4 keywords or titles for useful videos/articles/books/sites] | [separated by |]
SUCCESS: [2-3 clear, achievable success criteria] | [separated by |]

STEP 2: [Next step title]
DESC: [Detailed description for step 2]
TIME: [Time estimate]
RESOURCES: [3-4 keywords or titles for useful videos/articles/books/sites] | [separated by |]
SUCCESS: [Clear success criteria] | [separated by |]

Continue for all steps. Make this roadmap feel personal, achievable, and encouraging!"""

        print(
            "🗺️  Your dedicated AI teacher is crafting your personalized learning roadmap..."
        )
        start_time = time.time()

        ai_roadmap = self.ai_client.generate_response(
            roadmap_prompt, temperature=0.4, max_tokens=1000
        )

        roadmap_time = time.time() - start_time
        print(f"🛣️  Detailed roadmap crafted with care in {roadmap_time:.1f}s")

        return self._parse_roadmap_detailed(ai_roadmap, topic)

    def _parse_roadmap_detailed(
        self, ai_response: str, topic: str
    ) -> List[LearningStep]:
        """Parse roadmap with encouraging defaults"""
        steps = []

        # Split by STEP X:
        step_blocks = re.split(r"STEP \d+:", ai_response)[1:]

        for i, block in enumerate(step_blocks):
            lines = [line.strip() for line in block.split("\n") if line.strip()]

            title = f"Learning Step {i+1}"
            description = (
                "Continue building your understanding with focused practice and review."
            )
            time_est = "1-2 weeks"

            # Create search query for educational resources
            search_query = f"{topic} tutorial guide learning resources"
            if i == 0:
                search_query = f"{topic} basics fundamentals beginner guide"
            elif i == 1:
                search_query = f"{topic} practice exercises examples"
            elif i == 2:
                search_query = f"{topic} advanced concepts detailed study"
            
            # Get tavily key from env
            load_dotenv()
            tavily_api_key = os.getenv("TAVILY_API_KEY")
            # Fetch educational resources from Tavily
            tavily_resources = FullyAILearningSystem.fetch_tavily_links(
                search_query, str(tavily_api_key), 4
            )

            # Fallback resources if Tavily fails
            fallback_resources = self._get_fallback_resources(topic)
            
            # Use Tavily results if available, otherwise fallback
            resources = tavily_resources if tavily_resources else fallback_resources

            success = [
                "Complete all practice exercises",
                "Demonstrate understanding of key concepts",
                "Feel confident explaining the topic",
            ]

            # Parse AI response for step details
            for line in lines:
                if not line.startswith(("DESC:", "TIME:", "RESOURCES:", "SUCCESS:")):
                    if not title or title.startswith("Learning Step"):
                        title = line
                elif line.startswith("DESC:"):
                    desc_text = line.split(":", 1)[1].strip()
                    if desc_text:
                        description = desc_text
                elif line.startswith("TIME:"):
                    time_text = line.split(":", 1)[1].strip()
                    if time_text:
                        time_est = time_text
                elif line.startswith("RESOURCES:"):
                    # Only use AI-generated resources if Tavily returned nothing
                    if not tavily_resources:
                        parsed_resources = [
                            r.strip()
                            for r in line.split(":", 1)[1].split("|")
                            if r.strip()
                        ]
                        if parsed_resources:
                            resources = parsed_resources
                elif line.startswith("SUCCESS:"):
                    parsed_success = [
                        s.strip() for s in line.split(":", 1)[1].split("|") if s.strip()
                    ]
                    if parsed_success:
                        success = parsed_success

            steps.append(
                LearningStep(
                    title=title,
                    description=description,
                    estimated_time=time_est,
                    resources=resources,
                    success_criteria=success,
                )
            )

        # Ensure we have at least some steps
        if len(steps) < 2:
            steps.extend(self._create_encouraging_fallback_steps())

        return steps[:5]

    def _get_fallback_resources(self, topic: str) -> List[str]:
        """Get fallback resources based on topic (DRY principle)"""
        topic_lower = topic.lower()
        if "independence" in topic_lower or "history" in topic_lower:
            return [
                "Khan Academy - Indian History Course",
                "NCERT History Textbooks - Class 7-8",
                "YouTube - CrashCourse World History",
                "Wikipedia - Indian Independence Movement",
            ]
        elif "science" in topic_lower or "evolution" in topic_lower:
            return [
                "Khan Academy - Biology Evolution Course",
                "YouTube - Crash Course Biology Evolution",
                "NCERT Science Textbook explanations",
                "Wikipedia - Evolution educational articles",
            ]
        elif "math" in topic_lower or "algebra" in topic_lower:
            return [
                "Khan Academy - Math courses",
                "YouTube - Professor Leonard Math",
                "NCERT Math Textbook solutions",
                "Wikipedia - Mathematical concepts",
            ]
        else:
            return [
                f"Khan Academy - {topic} Course",
                f"YouTube - {topic} Tutorial Videos",
                f"Wikipedia - {topic} Educational Articles",
                f"Online {topic} Study Guides and Practice",
            ]

    def _create_encouraging_fallback_steps(self) -> List[LearningStep]:
        """Create fallback learning steps"""
        return [
            LearningStep(
                title="🌱 Build Your Strong Foundation",
                description="Start by mastering the fundamental concepts that will support all your future learning. This step focuses on building confidence while ensuring you have solid basics to work from.",
                estimated_time="1-2 weeks",
                resources=[
                    "Interactive beginner tutorials",
                    "Visual learning guides",
                    "Practice quizzes with immediate feedback",
                    "Concept summary sheets",
                ],
                success_criteria=[
                    "Confidently explain basic concepts to someone else",
                    "Score 80% or higher on practice quizzes",
                    "Feel comfortable with key terminology",
                ],
            ),
            LearningStep(
                title="🚀 Apply and Practice Your Knowledge",
                description="Now that you have the basics, it's time to put your knowledge into action! This step helps you see how concepts work in real situations and builds your practical skills.",
                estimated_time="2-3 weeks",
                resources=[
                    "Hands-on practice problems",
                    "Real-world case studies",
                    "Interactive simulations",
                    "Step-by-step solution guides",
                ],
                success_criteria=[
                    "Successfully complete practice problems independently",
                    "Explain how concepts apply to real situations",
                    "Build confidence in problem-solving",
                ],
            ),
            LearningStep(
                title="🎯 Master Advanced Applications",
                description="You're ready to tackle more challenging aspects! This step will help you develop deeper understanding and connect ideas in new ways.",
                estimated_time="2-4 weeks",
                resources=[
                    "Advanced tutorials",
                    "Complex practice scenarios",
                    "Peer discussion forums",
                    "Expert explanation videos",
                ],
                success_criteria=[
                    "Handle complex scenarios with confidence",
                    "Make connections between different concepts",
                    "Help others understand the material",
                ],
            ),
        ]
