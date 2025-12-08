from fastapi import FastAPI
from app.api.routes import health, drbd

app = FastAPI(
    title="Open Metro Storage API",
    version="0.1.0"
)

app.include_router(health.router)
app.include_router(drbd.router)

@app.get("/")
def root():
    return {
        "product": "Open Metro Storage",
        "status": "running"
    }

