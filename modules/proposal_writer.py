from .base import LlamaClient, console
from datetime import datetime

class ProposalWriter:
    def __init__(self):
        self.client = LlamaClient()
    
    def write(self, components: dict) -> str:
        console.print("[green]📝 Writing Proposal[/green]")
        
        proposal = f"""# Research Proposal

**Generated:** {datetime.now().strftime('%Y-%m-%d')}

"""
        for section, content in components.items():
            proposal += f"## {section.replace('_', ' ').title()}\n\n{content}\n\n---\n\n"
        
        filename = "research_proposal.md"
        with open(filename, "w") as f:
            f.write(proposal)
        
        return f"Proposal saved to {filename}"
