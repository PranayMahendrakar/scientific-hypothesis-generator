#!/usr/bin/env python3
"""
Scientific Hypothesis Generator
Suggests novel research hypotheses based on existing literature.
Author: Pranay M
"""

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from modules import *

console = Console()

def main():
    console.print(Panel.fit(
        "[bold cyan]🔬 Scientific Hypothesis Generator[/bold cyan]\n"
        "[dim]Discover novel research directions[/dim]",
        border_style="cyan"
    ))
    
    literature = LiteratureAnalyzer()
    gaps = GapIdentifier()
    hypotheses = HypothesisGenerator()
    variables = VariableMapper()
    methodology = MethodologySuggester()
    predictions = PredictionMaker()
    falsifiability = FalsifiabilityChecker()
    novelty = NoveltyAssessor()
    experiment = ExperimentDesigner()
    proposal = ProposalWriter()
    
    components = {}
    
    console.print("\n[yellow]Let's generate a research hypothesis![/yellow]\n")
    
    field = Prompt.ask("Research field")
    topic = Prompt.ask("Specific topic")
    knowledge = Prompt.ask("Key findings (brief)")
    
    components["literature_review"] = literature.analyze(topic, knowledge)
    components["research_gaps"] = gaps.identify(field, knowledge)
    
    gap = Prompt.ask("Which gap to address?")
    components["hypothesis"] = hypotheses.generate(gap, topic)
    
    hyp = Prompt.ask("Refine hypothesis statement")
    components["variables"] = variables.map(hyp)
    components["methodology"] = methodology.suggest(hyp, field)
    components["predictions"] = predictions.predict(hyp, "")
    components["falsifiability"] = falsifiability.check(hyp)
    components["novelty"] = novelty.assess(hyp, field)
    components["experiment_design"] = experiment.design(hyp)
    
    proposal.write(components)
    console.print("\n[green]✅ Research proposal generated![/green]")

if __name__ == "__main__":
    main()
