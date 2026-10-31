# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/689505de3a1d9e6d6042d519/practice?questionId=689641c83a1d9e6d6042d585

from collections import defaultdict
from typing import List


class InMemoryDB:
    def __init__(self):
        # key -> (field -> (value, expires_at))
        self.db = defaultdict(dict)

    # ---------- timestamped operations ----------
    def setDataAt(self, key: str, field: str, value: str, timestamp: int) -> None:  # NEW
        self.db[key][field] = (value, float("inf"))

    def setDataAtWithTtl(self, key: str, field: str, value: str, timestamp: int, ttl: int) -> None:  # NEW
        self.db[key][field] = (value, timestamp + ttl)

    def getDataAt(self, key: str, field: str, timestamp: int) -> str:  # NEW
        entry = self.db.get(key, {}).get(field)
        return entry[0] if entry and entry[1] > timestamp else ""

    def deleteDataAt(self, key: str, field: str, timestamp: int) -> bool:  # NEW
        fields = self.db.get(key, {})
        entry = fields.get(field)
        if not entry or entry[1] <= timestamp:  # missing or expired
            return False
        del fields[field]
        if not fields:
            del self.db[key]  # drop empty records
        return True

    def scanDataAt(self, key: str, timestamp: int) -> List[str]:
        return self.scanDataByPrefixAt(key, "", timestamp)

    def scanDataByPrefixAt(self, key: str, prefix: str, timestamp: int) -> List[str]:
        fields = self.db.get(key, {})
        return [
            f"{f}({fields[f][0]})"
            for f in sorted(fields)
            if f.startswith(prefix) and fields[f][1] > timestamp
        ]

    # ---------- original operations (no timestamp) ----------
    def setData(self, key: str, field: str, value: str) -> None:
        self.setDataAt(key, field, value, 0)

    def getData(self, key: str, field: str) -> str:
        return self.getDataAt(key, field, 0)

    def deleteData(self, key: str, field: str) -> bool:
        return self.deleteDataAt(key, field, 0)

    def scanData(self, key: str) -> List[str]:
        return self.scanDataAt(key, 0)

    def scanDataByPrefix(self, key: str, prefix: str) -> List[str]:
        return self.scanDataByPrefixAt(key, prefix, 0)