from .base import LlamaClient, console
from rich.panel import Panel

class MethodologySuggester:
    def __init__(self):
        self.client = LlamaClient()
    
    def suggest(self, hypothesis: str, field: str, constraints: str = "") -> str:
        console.print(Panel("🔬 Suggesting Methodology", style="magenta"))
        prompt = f"""Suggest research methodology:

Hypothesis: {hypothesis}
Field: {field}
Constraints: {constraints}

Recommend:
1. Research design (experimental, correlational, etc.)
2. Sampling strategy
3. Data collection methods
4. Measurement instruments
5. Analysis approaches
6. Validity considerations"""
        return self.client.generate(prompt)
