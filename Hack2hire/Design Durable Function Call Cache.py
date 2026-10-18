# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6a2db6215117d1b543565e12/practice?questionId=6a2db7bc5117d1b543565e24

import json
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return None

        value = self.cache[key]
        self.cache.move_to_end(key)
        return value

    def put(self, key, value):
        self.cache[key] = value
        self.cache.move_to_end(key)

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def contains(self, key):
        return key in self.cache

    def keys_in_lru_order(self):
        return list(self.cache.keys())


class FunctionCallCache:
    def __init__(self, capacity):
        # The in-memory LRU behavior is already provided.
        self.cache = LRUCache(capacity)

    def create_cache_key(self, func_name, args, kwargs):
        # TODO: Implement create_cache_key logic.
        # 
        # Serialize positional args to a compact, deterministic JSON string.
        #
        # separators=(item_separator, key_separator) controls the punctuation
        # json.dumps puts between elements:
        #   - 1st value: goes between items (list elements, or dict pairs)
        #   - 2nd value: goes between a dict key and its value
        #
        # Default is (", ", ": "), which adds a space after each:
        #   json.dumps(["a", "b"])                          -> '["a", "b"]'
        #   json.dumps({"x": 1, "y": 2})                    -> '{"x": 1, "y": 2}'
        #
        # With separators=(",", ":"), the spaces are removed:
        #   json.dumps(["a", "b"], separators=(",", ":"))       -> '["a","b"]'
        #   json.dumps({"x": 1, "y": 2}, separators=(",", ":")) -> '{"x":1,"y":2}'
        #
        # Either format works as a cache key. The compact one is just shorter,
        # and test3's substring check (a","b) is written against it.
        args_json = json.dumps(args, sort_keys=True, separators=(",", ":"))

        # Serialize keyword args the same way. sort_keys=True sorts dict keys
        # (including nested dicts), so argument order doesn't matter.
        #   kwargs = {"page": 1, "limit": 10}  -> '{"limit":10,"page":1}'
        #   kwargs = {"limit": 10, "page": 1}  -> '{"limit":10,"page":1}'  (same)
        kwargs_json = json.dumps(kwargs, sort_keys=True, separators=(",", ":"))

        # Combine into a hashable tuple. Including func_name keeps different
        # functions called with identical arguments from sharing a cache entry.
        #   search("book", page=1, limit=10)
        #   -> ("search", '["book"]', '{"limit":10,"page":1}')
        return (func_name, args_json, kwargs_json)

    def call_func(self, func, *args, **kwargs):
        key = self.create_cache_key(func.__name__, list(args), kwargs)

        # This hit/miss and eviction logic represents provided skeleton code.
        if self.cache.contains(key):
            return self.cache.get(key)

        value = func(*args, **kwargs)
        self.cache.put(key, value)
        return value

    def keys_in_lru_order(self):
        return self.cache.keys_in_lru_order()


def test1():
    print("===== Test 1 =====")

    cache = FunctionCallCache(2)
    calls = {"cache_miss_count": 0}

    def search(query, page, limit):
        calls["cache_miss_count"] += 1
        return {"query": query, "page": page, "limit": limit}

    res1 = cache.call_func(search, "book", page=1, limit=10)
    print(res1)  # Expected: {"query": "book", "page": 1, "limit": 10}

    res2 = cache.call_func(search, "book", limit=10, page=1)
    print(res2)  # Expected: {"query": "book", "page": 1, "limit": 10}

    res3 = cache.call_func(search, "movie", page=1, limit=10)
    print(res3)  # Expected: {"query": "movie", "page": 1, "limit": 10}

    res4 = cache.call_func(search, "music", page=1, limit=10)
    print(res4)  # Expected: {"query": "music", "page": 1, "limit": 10}

    res5 = cache.call_func(search, "book", page=1, limit=10)
    print(res5)  # Expected: {"query": "book", "page": 1, "limit": 10}

    print(res1 == res2)  # Expected: True
    print(calls["cache_miss_count"])  # Expected: 4

    keys = cache.keys_in_lru_order()
    print(len(cache.keys_in_lru_order()))  # Expected: 2
    print("movie" not in keys[0][1])  # Expected: True
    print("music" in keys[0][1])  # Expected: True
    print("book" in keys[1][1])  # Expected: True


def test2():
    print("===== Test 2 =====")

    cache = FunctionCallCache(3)
    calls = {
        "normalize_func_cache_miss_count": 0,
        "summarize_func_cache_miss_count": 0,
    }

    def normalize(payload):
        calls["normalize_func_cache_miss_count"] += 1
        return sorted(payload["items"])

    def summarize(payload):
        calls["summarize_func_cache_miss_count"] += 1
        return len(payload["items"])

    payload1 = {
        "filters": {"region": "us", "options": {"b": 2, "a": 1}},
        "items": [3, 1, 2],
    }
    payload2 = {
        "items": [3, 1, 2],
        "filters": {"options": {"a": 1, "b": 2}, "region": "us"},
    }

    res1 = cache.call_func(normalize, payload1)
    print(res1)  # Expected: [1, 2, 3]

    res2 = cache.call_func(normalize, payload2)
    print(res2)  # Expected: [1, 2, 3]

    res3 = cache.call_func(summarize, payload2)
    print(res3)  # Expected: 3

    res4 = cache.call_func(normalize, payload1)
    print(res4)  # Expected: [1, 2, 3]

    print(calls["normalize_func_cache_miss_count"])  # Expected: 1
    print(calls["summarize_func_cache_miss_count"])  # Expected: 1
    print(len(cache.keys_in_lru_order()))  # Expected: 2


def test3():
    print("===== Test 3 =====")

    cache = FunctionCallCache(2)
    calls = {"join_words_func_cache_miss_count": 0}

    def join_words(left, right, sep):
        calls["join_words_func_cache_miss_count"] += 1
        return f"{left}{sep}{right}"

    res1 = cache.call_func(join_words, "a", "b", "-")
    print(res1)  # Expected: "a-b"

    res2 = cache.call_func(join_words, "a", "b", "-")
    print(res2)  # Expected: "a-b"

    res3 = cache.call_func(join_words, "b", "a", "-")
    print(res3)  # Expected: "b-a"

    res4 = cache.call_func(join_words, "a", "b", "-")
    print(res4)  # Expected: "a-b"

    res5 = cache.call_func(join_words, "c", "d", "-")
    print(res5)  # Expected: "c-d"

    res6 = cache.call_func(join_words, "b", "a", "-")
    print(res6)  # Expected: "b-a"

    keys = cache.keys_in_lru_order()

    print(calls["join_words_func_cache_miss_count"])  # Expected: 4
    print(len(keys))  # Expected: 2
    print('a","b' not in keys[0][1])  # Expected: True
    print('c","d' in keys[0][1])  # Expected: True
    print('b","a' in keys[1][1])  # Expected: True


if __name__ == "__main__":
    test1()
    test2()
    test3()
