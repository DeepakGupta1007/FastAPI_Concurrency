import asyncio
import aiohttp
import time

BASE_URL = "http://localhost:8000/async-with-blocking-sleep-threadpool"
TOTAL_REQUESTS = 20

async def hit(session, idx):
    start = time.perf_counter()
    async with session.get(BASE_URL) as resp:
        await resp.text()
    end = time.perf_counter()
    return idx, end - start

async def main():
    print("🚀 Testing: async_with_blocking_sleep")
    async with aiohttp.ClientSession() as session:
        start_all = time.perf_counter()
        results = await asyncio.gather(*(hit(session, i) for i in range(TOTAL_REQUESTS)))
        total_time = time.perf_counter() - start_all

    results.sort(key=lambda x: x[0])
    for idx, dur in results:
        print(f"Request {idx+1}: {dur:.2f}s")

    avg = sum(d for _, d in results) / len(results)
    print(f"\n✅ Total: {total_time:.2f}s | Average: {avg:.2f}s per request")

if __name__ == "__main__":
    asyncio.run(main())
