# AI Learning System - Utility Classes
"""
Utility classes for specific tasks following Single Responsibility Principle.
Each class handles one specific type of extraction or processing.
"""
import re
from typing import List
from config import SystemConfig


class ScoreExtractor:
    """Utility class for extracting scores from text (Single Responsibility)"""
    
    @staticmethod
    def extract_score(evaluation: str, fallback_answer: str = "") -> int:
        """Extract score from evaluation with fallbacks"""
        for pattern in SystemConfig.SCORE_PATTERNS:
            matches = re.findall(pattern, evaluation, re.IGNORECASE)
            if matches:
                try:
                    score = int(matches[0])
                    return min(max(score, 0), 10)
                except:
                    continue

        # Fallback scoring based on answer length
        answer_len = len(fallback_answer.strip())
        if answer_len > 100:
            return 6
        elif answer_len > 30:
            return 5
        else:
            return 3


class FeedbackExtractor:
    """Utility class for extracting feedback from evaluations (Single Responsibility)"""
    
    @staticmethod
    def extract_detailed_reasoning(evaluation: str) -> str:
        """Extract detailed reasoning from evaluation"""
        reasoning_parts = []

        # Look for structured feedback
        for line in evaluation.split("\n"):
            line = line.strip()
            if line.startswith("POSITIVE:"):
                reasoning_parts.append(f"✨ Strengths: {line.split(':', 1)[1].strip()}")
            elif line.startswith("IMPROVE:"):
                reasoning_parts.append(f"📈 Growth areas: {line.split(':', 1)[1].strip()}")
            elif line.startswith("SUGGESTION:"):
                reasoning_parts.append(f"💡 Tip: {line.split(':', 1)[1].strip()}")

        if reasoning_parts:
            return " | ".join(reasoning_parts)

        # Fallback to extract any meaningful feedback
        if "SCORE:" in evaluation:
            parts = evaluation.split("SCORE:", 1)
            if len(parts) > 1:
                feedback = parts[1].replace("-", "").strip()
                return f"Feedback: {feedback}"

        # Last resort fallback
        sentences = [s.strip() for s in evaluation.split(".") if s.strip()]
        if sentences:
            return f"Assessment: {sentences[0]}"

        return "Thank you for your response! Keep learning and improving! 🌟"


class ResourceFetcher:
    """Service for fetching educational resources (Single Responsibility)"""
    
    @staticmethod
    def fetch_tavily_links(query: str, api_key: str, num_results: int = 5) -> List[str]:
        """Fetch educational resources from Tavily API"""
        import requests
        from config import SystemConfig
        
        url = "https://api.tavily.com/search"
        payload = {
            "api_key": api_key,
            "query": query,
            "search_depth": "basic",
            "include_answer": False,
            "include_raw_content": False,
            "max_results": num_results,
        }

        try:
            response = requests.post(url, json=payload, timeout=SystemConfig.TAVILY_TIMEOUT)
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                links = []

                for result in results:
                    url_link = result.get("url", "")
                    title = result.get("title", "")
                    if url_link and title:
                        links.append(f"{title} - {url_link}")

                return links
            else:
                print(f"⚠️ Tavily Error: HTTP {response.status_code} - {response.text}")
                return []
        except Exception as e:
            print(f"⚠️ Tavily API call failed: {e}")
            return []
