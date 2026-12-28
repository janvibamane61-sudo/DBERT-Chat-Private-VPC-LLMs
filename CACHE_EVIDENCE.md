

\# Cache-Aside Strategy \& Regression Testing

\## DBERT Engineering Walkthrough – Angle #3



\### 1. Project Overview



This project demonstrates a Cache-Aside caching strategy using Python.



The application checks the in-memory cache before loading data from a simulated database. When data is missing or expired, the loader retrieves the data and stores it in the cache.



\### 2. Implementation



Technology: Python 3.14.7



Components:

\- app/cache.py – Cache implementation.

\- app/test\_cache.py – Regression tests.

\- app/api.py – Local HTTP API.

\- app/benchmark.py – Endpoint benchmark.



Cache features:

\- Cache miss handling.

\- Cache hit handling.

\- Time-to-live (TTL) expiration.

\- Individual key invalidation.

\- Full cache clearing.



\### 3. Regression Test Results



Command:



python -m unittest discover -s app -p "test\_cache.py" -v



Result:



Ran 5 tests in 1.102s



OK



Tests passed:

1\. Cache miss.

2\. Cache hit.

3\. Cache invalidation.

4\. Cache expiration.

5\. Cache clearing.



\### 4. Endpoint Benchmark



Command:



python app\\benchmark.py



Test environment:

\- Local Windows environment.

\- Python 3.14.7.

\- Local HTTP API at 127.0.0.1:8000.

\- 10 HTTP requests.



Actual measured results:



| Metric | Result |

|---|---:|

| Total requests | 10 |

| Average response time | 8.341 ms |

| Minimum response time | 0.683 ms |

| Maximum response time | 73.618 ms |



The API uses a simulated database delay of 50 ms. Repeated requests use the in-memory cache.



These measurements are from a local demonstration, not a production environment.



\### 5. Cache Invalidation Risks and Edge Cases



1\. Stale data:

&#x20;  Cached values can become outdated when the original database changes.



2\. TTL expiration:

&#x20;  Expired entries must not be returned as valid data.



3\. Explicit invalidation:

&#x20;  Updated records should trigger invalidation of the corresponding cache key.



4\. Missing records:

&#x20;  The application should handle missing database records consistently.



5\. Concurrent requests:

&#x20;  Multiple requests for the same uncached key can trigger duplicate database loads.



6\. Memory growth:

&#x20;  A production cache should include capacity limits and eviction policies.



7\. Distributed cache consistency:

&#x20;  Multiple application instances require coordinated invalidation.



\### 6. Reproduction Instructions



Start the API:



python app\\api.py



Run regression tests in another terminal:



python -m unittest discover -s app -p "test\_cache.py" -v



Run benchmark:



python app\\benchmark.py



\### 7. Conclusion



The local demonstration successfully implements the Cache-Aside pattern, TTL expiration, invalidation, and regression testing.



All five regression tests passed. The benchmark completed ten HTTP requests and recorded actual response-time measurements.



This project demonstrates the basic caching workflow and identifies important considerations for production deployment.



