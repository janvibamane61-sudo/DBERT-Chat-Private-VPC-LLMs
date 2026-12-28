
import unittest
import time

from cache import CacheAside


class TestCacheAside(unittest.TestCase):

    def setUp(self):
        self.cache = CacheAside(ttl_seconds=1)
        self.calls = 0

    def loader(self):
        self.calls += 1
        return {"message": "database result"}

    def test_cache_miss(self):
        result = self.cache.get("item1", self.loader)
        self.assertEqual(result["message"], "database result")
        self.assertEqual(self.calls, 1)

    def test_cache_hit(self):
        first = self.cache.get("item1", self.loader)
        second = self.cache.get("item1", self.loader)

        self.assertEqual(first, second)
        self.assertEqual(self.calls, 1)

    def test_invalidation(self):
        self.cache.get("item1", self.loader)
        self.cache.invalidate("item1")
        self.cache.get("item1", self.loader)

        self.assertEqual(self.calls, 2)

    def test_expiration(self):
        self.cache.get("item1", self.loader)
        time.sleep(1.1)
        self.cache.get("item1", self.loader)

        self.assertEqual(self.calls, 2)

    def test_clear(self):
        self.cache.get("item1", self.loader)
        self.cache.clear()

        self.assertEqual(self.cache.size(), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
