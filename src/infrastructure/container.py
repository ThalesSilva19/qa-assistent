from typing import Optional

from witch_doctor import InjectionType, WitchDoctor

from domain.llm_gateway import LLMGateway
from infrastructure.llm.openai_gateway import OpenAILLMGateway
from infrastructure.settings import Settings, settings


class ContainerDefault:
    @classmethod
    def create_ioc_container(cls, settings: Optional[Settings] = None):
        container = cls()
        if settings is not None:
            container(settings)
        else:
            container()

    def __call__(self, *args, **kwargs):
        container = WitchDoctor.container("prod")
        settings_obj: Settings = args[0] if args else settings

        container(
            LLMGateway,
            OpenAILLMGateway,
            InjectionType.SINGLETON,
            args=[
                {
                    "openai_api_key": settings_obj.openai_api_key,
                    "openai_model": settings_obj.openai_model,
                },
            ],
        )
