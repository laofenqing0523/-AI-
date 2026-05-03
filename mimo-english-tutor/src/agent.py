"""
英语陪练Agent核心逻辑
整合提示词管理和多轮对话，实现智能口语陪练
"""

from typing import Optional, Generator
from .prompts import get_system_prompt, get_scenario_info, OPENING_LINES, ScenarioType


class EnglishTutorAgent:
    """英语口语陪练Agent"""

    def __init__(
        self,
        scenario: ScenarioType = "daily",
        max_history: int = 10,
        temperature: float = 0.7
    ):
        self.scenario = scenario
        self.max_history = max_history
        self.temperature = temperature
        self.messages: list[dict] = []
        self._init_system_prompt()

    def _init_system_prompt(self):
        system_prompt = get_system_prompt(self.scenario)
        self.messages = [{"role": "system", "content": system_prompt}]

    def chat(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})
        response = self._generate_response()
        self.messages.append({"role": "assistant", "content": response})
        self._trim_history()
        return response

    def _generate_response(self) -> str:
        """生成模型响应（此处为模拟）"""
        # 实际使用时可以调用大模型API
        import random
        responses = [
            f"That's interesting! Tell me more about that.",
            "I see. How does that make you feel?",
            "Great point! Let's explore that further.",
            "Could you elaborate on that? I'd love to hear more.",
            "That's a good question. Let me think..."
        ]
        return random.choice(responses)

    def chat_stream(self, user_input: str):
        self.messages.append({"role": "user", "content": user_input})
        full_response = ""
        for chunk in self._stream_response():
            full_response += chunk
            yield chunk
        self.messages.append({"role": "assistant", "content": full_response})
        self._trim_history()

    def _stream_response(self):
        """流式响应模拟"""
        response = self._generate_response()
        for char in response:
            yield char

    def _trim_history(self):
        if len(self.messages) > self.max_history * 2 + 1:
            system_msg = self.messages[0]
            self.messages = [system_msg] + self.messages[-(self.max_history * 2):]

    def reset(self, scenario: Optional[ScenarioType] = None):
        if scenario:
            self.scenario = scenario
        self._init_system_prompt()

    def get_opening_line(self) -> str:
        import random
        return random.choice(OPENING_LINES.get(self.scenario, OPENING_LINES["daily"]))

    def get_scenario_info(self) -> dict:
        return get_scenario_info(self.scenario)

    def get_history(self) -> list[dict]:
        return self.messages[1:]

    def __repr__(self) -> str:
        info = self.get_scenario_info()
        return f"EnglishTutorAgent(scenario={info['name']}, history={len(self.get_history())} turns)"


def create_agent_from_config(config_path: str) -> EnglishTutorAgent:
    import yaml
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return EnglishTutorAgent(
        scenario=config.get("scenario", "daily"),
        max_history=config.get("max_history", 10),
        temperature=config.get("temperature", 0.7)
    )