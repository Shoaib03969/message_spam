from fastapi import FastAPI

from app.api.routes.messages import router as message_router
from app.api.routes.health import router as health_router


app = FastAPI(
    title="Professional Spam Detection",
    version="1.0.0"
)

app.include_router(message_router, prefix="/api/v1")
app.include_router(health_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "message": "Professional Spam Detection Running"
    }