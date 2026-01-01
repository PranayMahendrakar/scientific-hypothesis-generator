from .base import LlamaClient, console
from rich.panel import Panel

class FalsifiabilityChecker:
    def __init__(self):
        self.client = LlamaClient()
    
    def check(self, hypothesis: str) -> str:
        console.print(Panel("✓ Checking Falsifiability", style="red"))
        prompt = f"""Evaluate hypothesis falsifiability:

Hypothesis: {hypothesis}

Assess:
1. Is it falsifiable? (Yes/No with reasoning)
2. What evidence would disprove it?
3. Potential confounds
4. Alternative explanations
5. Suggestions to improve testability
6. Popper criterion compliance"""
        return self.client.generate(prompt)
