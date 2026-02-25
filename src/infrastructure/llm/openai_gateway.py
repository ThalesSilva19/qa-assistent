from langchain_openai import ChatOpenAI
from witch_doctor import WitchDoctor

from domain.llm_gateway import LLMGateway
from infrastructure.llm.prompt_builder import PromptBuilder
from infrastructure.settings import Settings


class OpenAILLMGateway(LLMGateway):
    @WitchDoctor.injection
    def __init__(self, settings: Settings):
        self._client = ChatOpenAI(
            model=settings["openai_model"],
            api_key=settings["openai_api_key"],
        )

    def ask(self, question: str) -> str:
        messages = PromptBuilder.build_question_and_answer_prompt(question)
        response = self._client.invoke(messages)
        return response.content
