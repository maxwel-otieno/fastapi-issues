from fastapi import FastAPI
from app.routers.issues import router as issues_router
from app.middleware.timer import timing_middleware
from app.middleware.logging import LoggingMiddleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.middleware("http")(timing_middleware)
app.add_middleware(LoggingMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["0.0.0.0"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(issues_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}