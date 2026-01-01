#!/usr/bin/env python3
"""
Autonomous Infrastructure Resilience Network
Author: Pranay M.

AI system that predicts, prevents, and responds to failures in critical
infrastructure across energy, water, and telecommunications networks.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║          🏗️ AUTONOMOUS INFRASTRUCTURE RESILIENCE NETWORK 🏗️                   ║
║                    Critical Infrastructure Protection System                   ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Failure Predictor", "predict", "Predict infrastructure failures"),
    "2": ("Vulnerability Assessor", "vulnerability", "Assess infrastructure vulnerabilities"),
    "3": ("Cascade Analyzer", "cascade", "Analyze failure cascade patterns"),
    "4": ("Prevention Planner", "prevention", "Plan failure prevention"),
    "5": ("Response Coordinator", "response", "Coordinate failure responses"),
    "6": ("Recovery Optimizer", "recovery", "Optimize recovery operations"),
    "7": ("Interdependency Mapper", "interdependency", "Map infrastructure interdependencies"),
    "8": ("Resilience Designer", "resilience", "Design resilient systems"),
    "9": ("Simulation Engine", "simulation", "Simulate infrastructure scenarios"),
    "10": ("Infrastructure Dashboard", "dashboard", "View infrastructure status dashboard")
}

SYSTEM_PROMPTS = {
    "predict": """You are an expert in infrastructure failure prediction and analysis.

For each failure prediction, analyze:

1. **Risk Indicators**: Warning signs, sensor data, patterns
2. **Failure Modes**: How systems could fail
3. **Probability Assessment**: Likelihood of failures
4. **Timeline Projection**: When failures might occur
5. **Impact Estimation**: Consequences of failures
6. **Prevention Opportunities**: Actions to prevent failure

Predict infrastructure failures before they occur.""",

    "vulnerability": """You are an expert in infrastructure vulnerability assessment.

For each vulnerability assessment, evaluate:

1. **Physical Vulnerabilities**: Structural, environmental, aging
2. **Cyber Vulnerabilities**: Digital attack surfaces
3. **Operational Vulnerabilities**: Process, human factors
4. **Supply Chain Vulnerabilities**: Dependencies, suppliers
5. **Risk Prioritization**: Most critical vulnerabilities
6. **Mitigation Recommendations**: How to address vulnerabilities

Assess infrastructure vulnerabilities comprehensively.""",

    "cascade": """You are an expert in cascading failure analysis.

For each cascade analysis, model:

1. **Trigger Points**: Initial failure sources
2. **Propagation Paths**: How failures spread
3. **Amplification Factors**: What makes cascades worse
4. **Containment Points**: Where cascades can be stopped
5. **System Interactions**: Cross-infrastructure effects
6. **Mitigation Strategies**: Preventing cascade propagation

Analyze and prevent cascading infrastructure failures.""",

    "prevention": """You are an expert in infrastructure protection and prevention.

For each prevention plan, develop:

1. **Threat Assessment**: What could cause failures
2. **Prevention Measures**: Proactive protections
3. **Maintenance Strategy**: Preventive maintenance
4. **Upgrade Priorities**: Critical improvements
5. **Monitoring Requirements**: What to watch
6. **Investment Recommendations**: Where to allocate resources

Plan infrastructure failure prevention.""",

    "response": """You are an expert in emergency response and crisis management.

For each response coordination, provide:

1. **Situation Assessment**: Current failure status
2. **Response Priorities**: Most urgent actions
3. **Resource Deployment**: Personnel, equipment, materials
4. **Communication Plan**: Stakeholder notifications
5. **Coordination Requirements**: Multi-agency coordination
6. **Timeline Management**: Response phases and milestones

Coordinate infrastructure failure responses.""",

    "recovery": """You are an expert in infrastructure recovery operations.

For each recovery optimization, develop:

1. **Damage Assessment**: What needs to be restored
2. **Priority Sequencing**: Restoration order
3. **Resource Optimization**: Efficient resource use
4. **Timeline Acceleration**: Speed up recovery
5. **Quality Assurance**: Ensuring proper restoration
6. **Lessons Integration**: Improving for future

Optimize infrastructure recovery operations.""",

    "interdependency": """You are an expert in infrastructure system interdependencies.

For each interdependency mapping, analyze:

1. **System Connections**: How systems link together
2. **Dependency Types**: Physical, cyber, geographic, logical
3. **Critical Nodes**: Key interdependency points
4. **Vulnerability Chains**: How dependencies create risk
5. **Resilience Gaps**: Weak points in the network
6. **Decoupling Options**: Reducing harmful dependencies

Map infrastructure interdependencies.""",

    "resilience": """You are an expert in resilient infrastructure design.

For each resilience design, develop:

1. **Resilience Goals**: What resilience means for system
2. **Redundancy Design**: Backup systems, alternatives
3. **Flexibility Features**: Adaptive capacity
4. **Robustness Elements**: Resistance to disruption
5. **Recovery Mechanisms**: Quick restoration capabilities
6. **Implementation Roadmap**: Building resilience over time

Design resilient infrastructure systems.""",

    "simulation": """You are an expert in infrastructure simulation and modeling.

For each simulation, model:

1. **Scenario Definition**: What's being simulated
2. **System Model**: How infrastructure is represented
3. **Failure Injection**: Simulated disruptions
4. **Response Modeling**: How systems respond
5. **Outcome Analysis**: Simulation results
6. **Insights Generated**: What simulation reveals

Simulate infrastructure scenarios.""",

    "dashboard": """You are an expert in infrastructure monitoring and analytics.

For each dashboard, generate:

1. **System Status**: Current infrastructure health
2. **Risk Indicators**: Active threats and warnings
3. **Performance Metrics**: Operational performance
4. **Failure History**: Recent incidents and trends
5. **Resilience Score**: Overall resilience assessment
6. **Priority Actions**: Urgent attention items

View infrastructure resilience dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🏗️ Infrastructure Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🏗️ {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🏗️ {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Infrastructure Resilience Network![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
