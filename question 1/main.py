import time
import uuid
from fastapi import FastAPI , Query , Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

ALLOWED_ORIGIN ="https://dash-4vuuso.example.com"
EMAIL = "23f2002469@ds.study.iitm.ac.in"

app= FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=False,
    allow_methods=["GET","OPTIONS"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_required_headers(request:Request , call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter()-start

    response.headers["X-Request-ID"] = str(uuid.uuid4())
    response.headers["X-Process-Time"] = f"{duration:.6f}"
    return response


@app.get("/stats")
def stats(values: str = Query(...)):
      nums = [int(v.strip()) for v in values.split(",") if v.strip()]

      return {
          "email": EMAIL,
          "count": len(nums),
          "sum": sum(nums),
          "min": min(nums),
          "max": max(nums),
          "mean": sum(nums) / len(nums),
      }

