from .base import LlamaClient, console
from rich.panel import Panel

class PredictionMaker:
    def __init__(self):
        self.client = LlamaClient()
    
    def predict(self, hypothesis: str, methodology: str) -> str:
        console.print(Panel("🔮 Making Predictions", style="blue"))
        prompt = f"""Generate testable predictions:

Hypothesis: {hypothesis}
Methodology: {methodology}

Create:
1. Specific, measurable predictions
2. Expected effect sizes
3. Direction of effects
4. Boundary conditions
5. What would confirm hypothesis
6. What would falsify hypothesis"""
        return self.client.generate(prompt)
