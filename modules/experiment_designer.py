from .base import LlamaClient, console
from rich.panel import Panel

class ExperimentDesigner:
    def __init__(self):
        self.client = LlamaClient()
    
    def design(self, hypothesis: str, resources: str = "") -> str:
        console.print(Panel("🧪 Designing Experiment", style="green"))
        prompt = f"""Design experiment to test:

Hypothesis: {hypothesis}
Available Resources: {resources}

Create:
1. Experimental design type
2. Sample size recommendation
3. Control conditions
4. Procedure steps
5. Timeline
6. Materials needed
7. Statistical analysis plan"""
        return self.client.generate(prompt)
