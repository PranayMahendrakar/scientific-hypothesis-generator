from .base import LlamaClient, console
from rich.panel import Panel

class GapIdentifier:
    def __init__(self):
        self.client = LlamaClient()
    
    def identify(self, field: str, current_knowledge: str) -> str:
        console.print(Panel("🔍 Identifying Research Gaps", style="yellow"))
        prompt = f"""Identify research gaps in: {field}

Current Knowledge:
{current_knowledge}

Find:
1. Unanswered questions
2. Unexplored populations/conditions
3. Methodological limitations
4. Theoretical gaps
5. Application gaps
6. Cross-disciplinary opportunities"""
        return self.client.generate(prompt)
