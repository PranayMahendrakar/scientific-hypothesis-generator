from .base import LlamaClient, console
from rich.panel import Panel

class HypothesisGenerator:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a scientific hypothesis generation expert."
    
    def generate(self, gap: str, context: str, approach: str = "deductive") -> str:
        console.print(Panel("💡 Generating Hypotheses", style="green"))
        prompt = f"""Generate scientific hypotheses for this research gap:

Gap: {gap}
Context: {context}
Approach: {approach}

For each hypothesis provide:
1. Clear statement (if-then or null/alternative)
2. Theoretical basis
3. Key variables
4. Expected relationships
5. Testability assessment
6. Potential significance"""
        return self.client.generate(prompt, self.system)
