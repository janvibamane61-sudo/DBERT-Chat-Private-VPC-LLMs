
import statistics
import time
import urllib.request
import json

URL = "http://127.0.0.1:8000/1"
TOTAL_REQUESTS = 10


def make_request():
    start = time.perf_counter()

    with urllib.request.urlopen(URL) as response:
        result = json.loads(response.read().decode("utf-8"))

    elapsed_ms = (time.perf_counter() - start) * 1000
    return elapsed_ms, result


if __name__ == "__main__":
    timings = []

    print("Cache-Aside API Benchmark")
    print("-" * 40)

    for number in range(1, TOTAL_REQUESTS + 1):
        elapsed, result = make_request()
        timings.append(elapsed)

        print(
            f"Request {number:02d}: "
            f"{elapsed:.3f} ms | "
            f"API time: {result['response_time_ms']} ms"
        )

    print("-" * 40)
    print(f"Total requests: {len(timings)}")
    print(f"Average: {statistics.mean(timings):.3f} ms")
    print(f"Minimum: {min(timings):.3f} ms")
    print(f"Maximum: {max(timings):.3f} ms")
