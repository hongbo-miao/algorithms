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

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]

    def keys_in_lru_order(self):
        return list(self.cache.keys())


class InMemoryFileSystem:
    def __init__(self):
        self.files = {}

    def read_lines(self, file_path):
        if file_path not in self.files:
            return []
        return list(self.files[file_path])

    def append_line(self, file_path, line):
        if file_path not in self.files:
            self.files[file_path] = []
        self.files[file_path].append(line)


class DurableFunctionCallCache:
    def __init__(self, capacity, file_path="", file_system=None):
        self.file_path = file_path
        self.file_system = file_system

        # The in-memory LRU behavior is already provided.
        self.cache = LRUCache(capacity)

        # The durability restore is candidate-owned logic.
        self.restore()

    def create_cache_key(self, func_name, args, kwargs):
        #   json.dumps(["a", "b"])                          -> '["a", "b"]'
        #   json.dumps({"x": 1, "y": 2})                    -> '{"x": 1, "y": 2}'
        #
        # With separators=(",", ":"), the spaces are removed:
        #   json.dumps(["a", "b"], separators=(",", ":"))       -> '["a","b"]'
        #   json.dumps({"x": 1, "y": 2}, separators=(",", ":")) -> '{"x":1,"y":2}'
        args_json = json.dumps(args, sort_keys=True, separators=(",", ":"))
        kwargs_json = json.dumps(kwargs, sort_keys=True, separators=(",", ":"))
        return (func_name, args_json, kwargs_json)

    def call_func(self, func, *args, **kwargs):
        key = self.create_cache_key(func.__name__, list(args), kwargs)

        # This hit/miss and eviction logic represents provided skeleton code.
        if self.cache.contains(key):
            value = self.cache.get(key)
            self.append_log(key, value)
            return value

        value = func(*args, **kwargs)
        self.cache.put(key, value)
        self.append_log(key, value)
        return value

    def keys_in_lru_order(self):
        return self.cache.keys_in_lru_order()

    def restore(self):  # NEW
        if not self.file_path or self.file_system is None:
            return

        for line in self.file_system.read_lines(self.file_path):
            try:
                record = json.loads(line)
                key = tuple(record["key"])
                value = record["value"]
            except Exception:
                continue  # skip corrupt or malformed lines

            if len(key) != 3:
                continue

            self.cache.put(key, value)

    def append_log(self, key, value):  # NEW
        if not self.file_path or self.file_system is None:
            return

        line = json.dumps({"key": list(key), "value": value}, sort_keys=True, separators=(",", ":"))
        self.file_system.append_line(self.file_path, line)


def test1():
    print("===== Test 1 =====")

    file_system = InMemoryFileSystem()
    cache = DurableFunctionCallCache(2, "cache.log", file_system)
    calls = {"search_func_cache_miss_count": 0}

    def search(query, page, limit):
        calls["search_func_cache_miss_count"] += 1
        return {"query": query, "page": page, "limit": limit}

    cache.call_func(search, "book", page=1, limit=10)
    cache.call_func(search, "movie", page=1, limit=10)
    cache.call_func(search, "book", limit=10, page=1)
    cache.call_func(search, "music", page=1, limit=10)

    print(calls["search_func_cache_miss_count"])  # Expected: 3

    file_system.append_line("cache.log", '{"key":["broken"')

    restored1 = DurableFunctionCallCache(2, "cache.log", file_system)
    restored1.call_func(search, "book", page=1, limit=10)
    restored1.call_func(search, "music", page=1, limit=10)
    restored1.call_func(search, "movie", page=1, limit=10)
    print(calls["search_func_cache_miss_count"])  # Expected: 4

    restored2 = DurableFunctionCallCache(2, "not_exists.log", file_system)
    restored2.call_func(search, "book", page=1, limit=10)
    restored2.call_func(search, "music", page=1, limit=10)
    restored2.call_func(search, "movie", page=1, limit=10)
    print(calls["search_func_cache_miss_count"])  # Expected: 7


def test2():
    print("===== Test 2 =====")

    file_system = InMemoryFileSystem()
    cache = DurableFunctionCallCache(2, "cache.log", file_system)
    calls = {
        "first_func_cache_miss_count": 0,
        "second_func_cache_miss_count": 0,
        "third_func_cache_miss_count": 0,
    }

    def first():
        calls["first_func_cache_miss_count"] += 1
        return "one"

    def second():
        calls["second_func_cache_miss_count"] += 1
        return "two"

    def third():
        calls["third_func_cache_miss_count"] += 1
        return "three"

    cache.call_func(first)
    cache.call_func(second)
    cache.call_func(first)
    cache.call_func(third)

    keys = cache.keys_in_lru_order()
    print(len(keys))  # Expected: 2
    print(keys[0][0] == "first")  # Expected: True
    print(keys[1][0] == "third")  # Expected: True

    restored = DurableFunctionCallCache(2, "cache.log", file_system)
    keys = restored.keys_in_lru_order()
    print(len(keys))  # Expected: 2
    print(keys[0][0] == "first")  # Expected: True
    print(keys[1][0] == "third")  # Expected: True

    restored.call_func(first)
    restored.call_func(third)
    restored.call_func(second)
    print(calls["first_func_cache_miss_count"])  # Expected: 1
    print(calls["third_func_cache_miss_count"])  # Expected: 1
    print(calls["second_func_cache_miss_count"])  # Expected: 2


def test3():
    print("===== Test 3 =====")

    file_system = InMemoryFileSystem()
    cache = DurableFunctionCallCache(1, "cache.log", file_system)
    calls = {"first_func_cache_miss_count": 0, "second_func_cache_miss_count": 0}

    def first():
        calls["first_func_cache_miss_count"] += 1
        return "one"

    def second():
        calls["second_func_cache_miss_count"] += 1
        return "two"

    print(cache.call_func(first))  # Expected: "one"
    print(calls["first_func_cache_miss_count"])  # Expected: 1

    file_system.append_line("cache.log", '{"key":["broken"')

    restored = DurableFunctionCallCache(1, "cache.log", file_system)
    print(restored.call_func(first))  # Expected: "one"
    print(calls["first_func_cache_miss_count"])  # Expected: 1

    print(restored.call_func(second))  # Expected: "two"
    print(restored.call_func(first))  # Expected: "one"
    print(calls["second_func_cache_miss_count"])  # Expected: 1
    print(calls["first_func_cache_miss_count"])  # Expected: 2


if __name__ == "__main__":
    test1()
    test2()
    test3()
