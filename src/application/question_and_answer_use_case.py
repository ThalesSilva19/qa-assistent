from witch_doctor import WitchDoctor

from domain.llm_gateway import LLMGateway


class QuestionAndAnswerUseCase:
    @WitchDoctor.injection
    def __init__(self, llm_gateway: LLMGateway):
        self._llm_gateway = llm_gateway

    def execute(self, question: str) -> str:
        return self._llm_gateway.ask(question)
