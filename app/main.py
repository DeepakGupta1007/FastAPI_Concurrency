from fastapi import FastAPI
import asyncio
import time

from concurrent.futures import ThreadPoolExecutor


app = FastAPI()
executor = ThreadPoolExecutor(max_workers=10)


@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}

# 1️⃣ Async endpoint but with blocking (sync) sleep
@app.get("/async-with-blocking-sleep")
async def async_with_blocking_sleep():
    time.sleep(3)  # ❌ blocks the event loop
    return {"type": "async + blocking sleep", "message": "Finished after 3s blocking sleep"}

def blocking_task():
    time.sleep(3)
    print("Finished background sleep")

@app.get("/async-with-blocking-sleep-threadpool")
async def async_with_blocking_sleep():
    loop = asyncio.get_running_loop()
    await loop.run_in_executor(executor, blocking_task)
    return {"type": "async + background thread sleep", "message": "Task started in background"}


# 2️⃣ Proper async endpoint with asyncio.sleep
@app.get("/async-with-async-sleep")
async def async_with_async_sleep():
    await asyncio.sleep(3)  # ✅ non-blocking
    return {"type": "async + await sleep", "message": "Finished after 3s non-blocking sleep"}


# 3️⃣ Pure sync endpoint
@app.get("/sync-with-blocking-sleep")
def sync_with_blocking_sleep():
    time.sleep(3)  # ❌ blocks the worker thread
    return {"type": "sync + blocking sleep", "message": "Finished after 3s blocking sleep"}
