# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/689505de3a1d9e6d6042d519/practice?questionId=68961c873a1d9e6d6042d57a

from collections import defaultdict
from typing import List


class InMemoryDB:
    def __init__(self):
        # key -> (field -> value)
        self.db = defaultdict(dict)

    def setData(self, key: str, field: str, value: str) -> None:
        self.db[key][field] = value

    def getData(self, key: str, field: str) -> str:
        return self.db.get(key, {}).get(field, "")

    def deleteData(self, key: str, field: str) -> bool:
        fields = self.db.get(key)
        if not fields or field not in fields:
            return False
        del fields[field]
        if not fields:
            del self.db[key]  # drop empty records
        return True

    def scanData(self, key: str) -> List[str]:  # NEW
        return self.scanDataByPrefix(key, "")

    def scanDataByPrefix(self, key: str, prefix: str) -> List[str]:  # NEW
        fields = self.db.get(key, {})
        return [f"{f}({fields[f]})" for f in sorted(fields) if f.startswith(prefix)]
