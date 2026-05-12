"""Load test script to validate concurrent request handling.

Sends concurrent POST requests to the /analyze endpoint and reports
throughput, latency, and success rate.

Usage:
    python scripts/load_test.py --url http://localhost:8000 --concurrency 50
"""

import argparse
import asyncio
import statistics
import time

import httpx

SAMPLE_PAYLOAD = {
    "resume_text": (
        "Experienced software engineer with 5 years of experience in Python, "
        "FastAPI, AWS Lambda, Docker, Kubernetes, React, and PostgreSQL. "
        "Built distributed systems and ML pipelines at scale."
    ),
    "job_description": (
        "Looking for a senior software engineer with experience in Python, "
        "AWS, Docker, Kubernetes, CI/CD, React, PostgreSQL, and machine learning."
    ),
}


async def send_request(client: httpx.AsyncClient, url: str) -> dict:
    start = time.perf_counter()
    try:
        response = await client.post(
            f"{url}/analyze",
            json=SAMPLE_PAYLOAD,
            timeout=120.0,
        )
        elapsed = time.perf_counter() - start
        return {
            "status": response.status_code,
            "latency": elapsed,
            "success": response.status_code == 200,
        }
    except Exception as e:
        elapsed = time.perf_counter() - start
        return {"status": 0, "latency": elapsed, "success": False, "error": str(e)}


async def run_load_test(url: str, concurrency: int) -> None:
    print(f"Running load test: {concurrency} concurrent requests to {url}/analyze")
    print("-" * 60)

    async with httpx.AsyncClient() as client:
        start = time.perf_counter()
        tasks = [send_request(client, url) for _ in range(concurrency)]
        results = await asyncio.gather(*tasks)
        total_time = time.perf_counter() - start

    successes = [r for r in results if r["success"]]
    failures = [r for r in results if not r["success"]]
    latencies = [r["latency"] for r in results]

    print(f"Total requests:    {len(results)}")
    print(f"Successful:        {len(successes)}")
    print(f"Failed:            {len(failures)}")
    print(f"Total time:        {total_time:.2f}s")
    print(f"Throughput:        {len(results) / total_time:.1f} req/s")
    print(f"Avg latency:       {statistics.mean(latencies):.2f}s")
    print(f"P50 latency:       {statistics.median(latencies):.2f}s")
    print(f"P95 latency:       {sorted(latencies)[int(len(latencies) * 0.95)]:.2f}s")
    print(f"Max latency:       {max(latencies):.2f}s")

    if failures:
        print(f"\nFailure details:")
        for f in failures[:5]:
            print(f"  Status {f['status']}: {f.get('error', 'unknown')}")

    success_rate = len(successes) / len(results) * 100
    print(f"\nSuccess rate: {success_rate:.1f}%")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Load test for AI Resume Analyzer")
    parser.add_argument("--url", default="http://localhost:8000", help="Base URL")
    parser.add_argument("--concurrency", type=int, default=50, help="Concurrent requests")
    args = parser.parse_args()

    asyncio.run(run_load_test(args.url, args.concurrency))
