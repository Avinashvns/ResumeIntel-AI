from fastapi import FastAPI

from app.config.settings import get_settings

from app.api.routes.health import router as health_router
from app.api.routes.resumes import router as resumes_router

from app.exceptions.handlers import generic_exception_handler
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.rag import router as rag_router
from app.api.routes.agent import router as agent_router
from app.api.routes.analyze import (
    router as analyze_router,
)
from app.config.exceptions import (
    unhandled_exception_handler,
)
from app.config.logging import (
    configure_logging,
)


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="MCP-Enabled Agentic RAG Resume Intelligence System",
)

configure_logging()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(
    Exception,
    generic_exception_handler,
)


app.include_router(health_router)
app.include_router(resumes_router)
app.include_router(
    rag_router,
    prefix="/api/v1",
)

app.include_router(
    agent_router,
    prefix="/api/v1",
)
app.include_router(
    analyze_router,
    prefix="/api/v1",
)
app.add_exception_handler(
    Exception,
    unhandled_exception_handler,
)