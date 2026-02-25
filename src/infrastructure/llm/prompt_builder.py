from langchain_core.messages import HumanMessage, SystemMessage

from infrastructure.llm.system_prompt import SYSTEM_PROMPT


class PromptBuilder:
    @staticmethod
    def build_question_and_answer_prompt(question: str):
        return [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=question),
        ]
