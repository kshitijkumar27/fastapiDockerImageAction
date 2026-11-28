from fastapi import FastAPI, Request
import uvicorn
import logging
import json
import time

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fastapi-app")


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    response = await call_next(request)

    duration = round((time.time() - start_time) * 1000, 2)

    log_data = {
        "method": request.method,
        "path": request.url.path,
        "status": response.status_code,
        "duration_ms": duration
    }

    logger.info(json.dumps(log_data))

    return response


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)