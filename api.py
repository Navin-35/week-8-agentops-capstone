from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(
    title="AgentOps API",
    description=(
        "Multi-agent AI research and "
        "action system"
    ),
    version="1.0.0",
)


app.include_router(
    router,
    prefix="/api"
)


@app.get("/")
def root():

    return {
        "name": "AgentOps",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }