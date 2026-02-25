from fastapi import FastAPI
from witch_doctor import WitchDoctor

from api.router import router
from infrastructure.container import ContainerDefault
from infrastructure.settings import settings


def create_app(settings) -> FastAPI:
    ContainerDefault.create_ioc_container(settings)
    WitchDoctor.load_container("prod")

    app = FastAPI(
        title="Pet Sales Assistant API",
        version="1.0.0",
    )

    app.include_router(router)

    return app


app = create_app(settings)
