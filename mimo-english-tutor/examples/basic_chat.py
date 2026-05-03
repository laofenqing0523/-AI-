"""
基础对话示例
演示如何使用 Mimo English Tutor 进行简单对话
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.agent import EnglishTutorAgent


def main():
    # 创建日常对话场景的 Agent
    agent = EnglishTutorAgent(scenario="daily")

    print(f"Agent: {agent}")
    print(f"场景信息：{agent.get_scenario_info()}")
    print("-" * 50)

    print("Tutor:", agent.get_opening_line())
    print()

    # 模拟几轮对话
    conversations = [
        "Hi! I want to practice my English.",
        "That sounds great! What do you like to do in your free time?",
        "I enjoy reading books and playing basketball."
    ]

    for user_input in conversations:
        print(f"You: {user_input}")
        response = agent.chat(user_input)
        print(f"Tutor: {response}")
        print()

    print(f"对话历史：{len(agent.get_history())} 条消息")


if __name__ == "__main__":
    main()