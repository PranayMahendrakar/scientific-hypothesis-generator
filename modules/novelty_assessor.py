from .base import LlamaClient, console
from rich.panel import Panel

class NoveltyAssessor:
    def __init__(self):
        self.client = LlamaClient()
    
    def assess(self, hypothesis: str, field: str) -> str:
        console.print(Panel("⭐ Assessing Novelty", style="yellow"))
        prompt = f"""Assess the novelty of this hypothesis:

Hypothesis: {hypothesis}
Field: {field}

Evaluate:
1. Novelty score (1-10)
2. Similar existing work
3. Unique contributions
4. Theoretical innovation
5. Methodological innovation
6. Potential impact"""
        return self.client.generate(prompt)
