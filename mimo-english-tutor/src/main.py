"""
Mimo English Tutor 主程序
交互式英语口语陪练
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from src.agent import EnglishTutorAgent
from src.prompts import SCENARIO_CONFIG

console = Console()


def print_welcome():
    console.clear()
    console.print(Panel.fit(
        "[bold blue]Mimo English Tutor[/bold blue]\n"
        "基于大模型的智能英语口语陪练",
        title="Welcome!",
        border_style="blue"
    ))
    console.print()


def select_scenario() -> str:
    console.print("[bold]请选择对话场景:[/bold]")
    for i, (key, info) in enumerate(SCENARIO_CONFIG.items(), 1):
        console.print(f"  {i}. [cyan]{info['name']}[/cyan] - {info['description']}")
    console.print()

    choice = Prompt.ask(
        "选择场景",
        choices=["1", "2", "3", "4"],
        default="1"
    )

    scenarios = list(SCENARIO_CONFIG.keys())
    return scenarios[int(choice) - 1]


def interactive_chat(agent: EnglishTutorAgent):
    info = agent.get_scenario_info()
    console.print(f"\n[bold green]当前场景：{info['name']}[/bold green]")
    console.print(f"[dim]难度：{info['difficulty']} | 输入 'quit' 退出，'reset' 重置对话[/dim]\n")

    opening = agent.get_opening_line()
    console.print(f"[bold blue]Tutor:[/bold blue] {opening}\n")

    while True:
        try:
            user_input = Prompt.ask("[bold green]You[/bold green]")

            if user_input.lower() in ["quit", "exit", "q"]:
                console.print("\n[yellow]感谢使用 Mimo English Tutor! 再见![/yellow]")
                break

            if user_input.lower() == "reset":
                agent.reset()
                console.print("[dim]对话已重置[/dim]")
                opening = agent.get_opening_line()
                console.print(f"\n[bold blue]Tutor:[/bold blue] {opening}\n")
                continue

            if not user_input.strip():
                continue

            with console.status("[bold blue]思考中...[/bold blue]"):
                response = agent.chat(user_input)

            console.print(f"\n[bold blue]Tutor:[/bold blue]")
            console.print(Markdown(response))
            console.print()

        except KeyboardInterrupt:
            console.print("\n[yellow]已退出[/yellow]")
            break
        except Exception as e:
            console.print(f"[red]错误：{e}[/red]")


def main():
    print_welcome()
    scenario = select_scenario()

    try:
        agent = EnglishTutorAgent(scenario=scenario)
        console.print(f"[green]Agent创建成功：{agent}[/green]\n")
    except Exception as e:
        console.print(f"[red]Agent创建失败：{e}[/red]")
        sys.exit(1)

    interactive_chat(agent)


if __name__ == "__main__":
    main()