import time
import uuid
from fastapi import FastAPI,Request

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

ALLOWED_ORIGIN = "https://dash-ffl44n.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_custom_headers(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time

    response.headers["X-Request-ID"] = str(uuid.uuid4())
    response.headers["X-Process-Time"] = f"{process_time:.6f}"

    return response

@app.get("/")
def read_root():
    return {"message": "API is running"}

@app.get("/stats")
def get_stats(values: str):
    nums = [int(x) for x in values.split(",")]
    count = len(nums)
    total = sum(nums)
    mean = total / count

    return {
        "email": "23f1001032@ds.study.iitm.ac.in",
        "count": count,
        "sum": total,
        "min": min(nums),
        "max": max(nums),
        "mean": mean
    }