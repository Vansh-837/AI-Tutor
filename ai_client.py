# AI Learning System - AI Client Implementation
"""
Optimized Llama3 client for RTX 5090 GPU.
Following Single Responsibility Principle - handles only AI communication.
"""
import requests
from base import TimingMixin
from config import SystemConfig


class OptimizedLlama3Client(TimingMixin):
    """High-performance Llama3 client for RTX 5090"""

    def __init__(self, model_endpoint: str = "http://localhost:11434"):
        self.endpoint = model_endpoint
        self.model_name = "llama3:8b"
        self.session = requests.Session()
        self._optimize_for_gpu()
        self._warm_up_model()

    def _optimize_for_gpu(self):
        """Configure GPU settings for optimal performance"""
        self.gpu_options = {
            "num_gpu": -1,
            "num_thread": 8,
            "num_batch": 512,
            "num_ctx": 4096,
            "use_mmap": True,
            "use_mlock": True,
        }
        print("🔥 Optimized for RTX 5090 GPU")

    def _warm_up_model(self):
        """Pre-load model for faster responses"""
        try:
            warmup_payload = {
                "model": self.model_name,
                "prompt": "Ready",
                "stream": False,
                "keep_alive": "1h",
                "options": {**self.gpu_options, "num_predict": 1, "temperature": 0.1},
            }
            response = self.session.post(
                f"{self.endpoint}/api/generate", json=warmup_payload, timeout=SystemConfig.WARMUP_TIMEOUT
            )
            if response.status_code == 200:
                print("🚀 GPU model warmed up and ready!\n")
            else:
                print("⚠️  Check if Ollama is running with GPU support\n")
        except Exception as e:
            print(f"⚠️  Model warmup failed: {e}")

    def generate_response(
        self, prompt: str, temperature: float = SystemConfig.DEFAULT_TEMPERATURE, max_tokens: int = SystemConfig.DEFAULT_MAX_TOKENS
    ) -> str:
        """Generate AI response with GPU optimization"""

        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "keep_alive": "1h",
            "options": {
                **self.gpu_options,
                "temperature": temperature,
                "num_predict": max_tokens,
                "top_p": 0.9,
                "repeat_penalty": 1.1,
                "stop": ["</response>", "---END---"],
            },
        }

        try:
            response = self.session.post(
                f"{self.endpoint}/api/generate", json=payload, timeout=SystemConfig.DEFAULT_TIMEOUT
            )
            if response.status_code == 200:
                result = response.json().get("response", "").strip()
                return result if result else "Generation failed"
            else:
                return f"HTTP Error {response.status_code}"
        except requests.Timeout:
            return "Timeout - model may be busy"
        except Exception as e:
            return f"Error: {str(e)}"
