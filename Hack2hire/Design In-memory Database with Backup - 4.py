# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/689505de3a1d9e6d6042d519/practice?questionId=689bb2061126a03aace65e39

from collections import defaultdict
from typing import List


class InMemoryDB:
    def __init__(self):
        # key -> (field -> (value, expires_at))
        self.db = defaultdict(dict)
        self.backups = []  # [(timestamp, snapshot)], timestamps strictly increase

    # ---------- timestamped operations ----------
    def setDataAt(self, key: str, field: str, value: str, timestamp: int) -> None:
        self.db[key][field] = (value, float("inf"))

    def setDataAtWithTtl(self, key: str, field: str, value: str, timestamp: int, ttl: int) -> None:
        self.db[key][field] = (value, timestamp + ttl)

    def getDataAt(self, key: str, field: str, timestamp: int) -> str:
        entry = self.db.get(key, {}).get(field)
        return entry[0] if entry and entry[1] > timestamp else ""

    def deleteDataAt(self, key: str, field: str, timestamp: int) -> bool:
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

    # ---------- backup / restore ----------
    def backup(self, timestamp: int) -> int:  # NEW
        snapshot = {}

        for key, fields in self.db.items():
            live_fields = {}
            for field, (value, expires_at) in fields.items():
                if expires_at > timestamp:  # still alive
                    remaining_ttl = expires_at - timestamp
                    live_fields[field] = (value, remaining_ttl)

            if live_fields:  # skip records with no live fields
                snapshot[key] = live_fields

        self.backups.append((timestamp, snapshot))
        return len(snapshot)

    def restore(self, timestamp: int, timestampToRestore: int) -> None:  # NEW
        # Find the latest backup at or before timestampToRestore
        snapshot = None
        for backup_ts, backup_snapshot in self.backups:
            if backup_ts <= timestampToRestore:
                snapshot = backup_snapshot  # later backups overwrite earlier ones
            else:
                break  # timestamps increase, so no need to look further

        # Rebuild the DB with fresh dicts so the saved snapshot is never modified
        self.db = defaultdict(dict)
        for key, fields in snapshot.items():
            for field, (value, remaining_ttl) in fields.items():
                self.db[key][field] = (value, timestamp + remaining_ttl)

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