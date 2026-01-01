from .base import LlamaClient, console
from rich.panel import Panel

class VariableMapper:
    def __init__(self):
        self.client = LlamaClient()
    
    def map(self, hypothesis: str) -> str:
        console.print(Panel("🗺️ Mapping Variables", style="cyan"))
        prompt = f"""Map variables for this hypothesis:

Hypothesis: {hypothesis}

Identify:
1. Independent variables (manipulated/predictor)
2. Dependent variables (measured/outcome)
3. Control variables
4. Confounding variables to address
5. Moderating variables
6. Mediating variables
7. Operational definitions for each"""
        return self.client.generate(prompt)
