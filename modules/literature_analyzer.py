from .base import LlamaClient, console
from rich.panel import Panel

class LiteratureAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a scientific literature analyst identifying patterns and gaps."
    
    def analyze(self, topic: str, key_papers: str = "") -> str:
        console.print(Panel("📚 Analyzing Literature", style="blue"))
        prompt = f"""Analyze scientific literature on: {topic}

Key Papers/Findings: {key_papers}

Identify:
1. Current state of knowledge
2. Major findings and consensus
3. Contradictions and debates
4. Methodological trends
5. Emerging directions
6. Under-explored areas"""
        return self.client.generate(prompt, self.system)
