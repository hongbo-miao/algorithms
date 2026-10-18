# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/689505de3a1d9e6d6042d519/practice?questionId=689505e73a1d9e6d6042d51a

from collections import defaultdict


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


# 1. Concurrent Reads & Writes
# - Lock Striping / Sharding: Partition keys across N shards (e.g., 16 or 64) using hash(key) % N, each with its own lock (threading.RLock or Reader-Writer lock) to prevent global lock contention.
# - Reader-Writer Locks (RWLock): Allow multiple concurrent getData calls while requiring exclusive access only for setData and deleteData.
# - Atomic Operations: Ensure key-level creation and field modifications occur within the same lock block to prevent race conditions during snapshot creation or deletions.

# 2. Periodic Backup Architecture
# - Write-Ahead Logging (WAL): Log every mutating operation (setData, deleteData) to an append-only file on disk before updating in-memory state for zero-data-loss durability.
# - Copy-on-Write (COW) Snapshots: Use background workers or Unix process forking (os.fork()) to write a point-in-time state to a snapshot file without blocking incoming thread operations.
# - WAL Truncation: Purge old WAL entries up to the timestamp of the latest successful disk snapshot.

# 3. Compressing Storage Footprint (Identical Fields)
# - String Interning / Symbol Dictionary: Map string field names to 2-byte integer IDs in a global lookup table (e.g., "email" \rightarrow 1), storing integers inside record maps instead of repeated string objects.
# - Schema Normalization: For uniform records, define a shared schema ID and store field values in a compact array/tuple (e.g., (schema_id, [val1, val2])) rather than individual dicts.
# - Native C/Rust Data Structures: Store records using PyArrow or Cython memory layouts to eliminate Python dict overhead (~232 bytes base cost per dict).

# 4. Adjustments for Thousands of Fields per Record
# - Column Families: Group related fields into logical subsets (e.g., user:profile, user:settings) so clients retrieve or modify only the necessary sub-dictionaries instead of loading thousands of fields.
# - Sparse Array / Bitmap Indexing: If most fields are optional or null, store non-null values in offset-indexed arrays rather than sparse maps.
# - B-Trees per Record: Replace flat hash maps with B-Trees for individual records to keep fields contiguous in memory, reducing cache misses and enabling field range scans.
