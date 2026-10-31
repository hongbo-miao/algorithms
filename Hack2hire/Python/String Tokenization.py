# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6941b6aeb9d646bec48c68b7/practice?questionId=6941b7e8b9d646bec48c68bc


# e.g.
# Input: text = "applepiepear", dictionary = ["app:10", "apple:20", "pie:30"]
# Output: ["20", "30", "p", "e", "a", "r"]
# Explanation: At the start, "apple" is matched instead of the shorter "app". Then "pie" is matched. The remaining characters do not match any token and are kept as literals.


class Trie:
    def __init__(self):
        # After inserting "app" -> 10, "apple" -> 20, "pie" -> 30, root looks like:
        # {
        #   "a": {"p": {"p": {"id": "10",
        #                     "l": {"e": {"id": "20"}}}}},
        #   "p": {"i": {"e": {"id": "30"}}},
        # }
        # A node with an "id" key marks the end of a dictionary word.
        self.root = {}

    def insert(self, word: str, id: str) -> None:
        # e.g. word="apple", id="20": walk a -> p -> p -> l -> e,
        # creating any missing nodes (a -> p -> p already exists from "app").
        node = self.root
        for c in word:
            node = node.setdefault(c, {})
        node["id"] = id  # last wins on duplicate words

    def longest_match(self, text: str, start: int) -> tuple[str | None, int]:
        """Return (id, end) of the longest word starting at `start`, or (None, start)."""
        # e.g. text="applepiepear", start=0:
        #   j=0 'a' -> node a,       no id
        #   j=1 'p' -> node ap,      no id
        #   j=2 'p' -> node app,     has id "10" -> best_id="10", best_end=3
        #   j=3 'l' -> node appl,    no id
        #   j=4 'e' -> node apple,   has id "20" -> best_id="20", best_end=5
        #   j=5 'p' -> "apple" has no 'p' child -> node is None -> break
        # Returns ("20", 5): "apple" beats the shorter "app".
        node = self.root
        best_id = None
        best_end = start  # end is exclusive: text[start:best_end] is the matched word
        for j in range(start, len(text)):
            node = node.get(text[j])
            if node is None:
                break  # no dictionary word continues with this character
            if "id" in node:
                # Reached the end of a word. Remember it, but keep going in case
                # a longer word (like "apple" after "app") also matches.
                best_id, best_end = node["id"], j + 1
        return best_id, best_end


class Solution:
    def tokenize(self, text: str, dictionary: list[str]) -> list[str]:
        # Build the trie from entries like "app:10" -> word="app", id="10".
        trie = Trie()
        for entry in dictionary:
            word, _, id = entry.partition(":")
            trie.insert(word, id)

        # Walk through text, at each position taking the longest match if any.
        # text = "applepiepear"
        #   start=0  -> ("20", 5)   "apple" matched    -> result ["20"],           start=5
        #   start=5  -> ("30", 8)   "pie" matched      -> result ["20","30"],      start=8
        #   start=8  -> (None, 8)   'p' starts "pie" but "pe" breaks it
        #                           -> literal "p"     -> result [..., "p"],       start=9
        #   start=9  -> (None, 9)   'e' not in root    -> literal "e",             start=10
        #   start=10 -> (None, 10)  'a' starts "app" but "ar" breaks it
        #                           -> literal "a",                                start=11
        #   start=11 -> (None, 11)  'r' not in root    -> literal "r",             start=12
        # Final: ["20", "30", "p", "e", "a", "r"]
        result = []
        start = 0
        while start < len(text):
            id, end = trie.longest_match(text, start)
            if id is None:
                # No complete word starts here (even a partial prefix like "p" or "a"
                # doesn't count), so emit one literal character and move on.
                result.append(text[start])
                start += 1
            else:
                # Emit the id and jump past the matched word.
                result.append(id)
                start = end
        return result


# 1. Extremely large dictionary stored externally
# **Bottleneck:** the trie no longer fits in memory, and every external lookup costs a network or disk round trip.
# - **Bound the lookups.** A match can't be longer than L, the longest key. At each position, fetch candidates for `text[start:start+L]` in one batched multi-get instead of one call per character. Then pick the longest prefix that exists.
# - **Use a store with prefix locality.** Keep the keys in a sorted store (B-tree, LSM tree such as RocksDB) so prefix lookups are range scans. If you shard, shard by key *prefix*, not by hash of the whole key, or prefixes of the same word land on different machines.
# - **Cache hot prefixes.** Key frequency is usually skewed, so an LRU cache of hot trie nodes or prefixes in front of the store removes most round trips.
# - **Add a Bloom filter** over the keys to skip lookups for prefixes that definitely don't exist. This matters because most positions in the text don't match anything.
# - **Compact it for memory-mapping.** An FST (finite state transducer, like Lucene uses) serializes the whole dictionary into a compact, memory-mappable structure, often making "external" unnecessary.
# **Trade-off:** latency and complexity versus memory. If the dictionary is static, build the compact structure offline. If it changes often, you need versioning or incremental updates.

# 2. Fuzzy or partial matching
# **First, ask what "fuzzy" means.** It could be prefix or autocomplete, typos within k edits, or phonetic matching. The answer differs for each.
# - **Partial / prefix match:** walk to the prefix node, then DFS to collect everything below it. This is the `search` / `get_sentences` pattern from your earlier Tries.
# - **Edit-distance matching:** do a DFS over the trie while carrying one row of the Levenshtein DP table down each path. Prune a branch as soon as the row's minimum exceeds k. This visits far fewer nodes than comparing against every key.
# - **Alternatives:** a BK-tree, a Levenshtein automaton, or a deletion-neighborhood index (SymSpell) trades space for faster lookups.
# **What breaks:** "longest match wins" is no longer well-defined, because a longer match with 2 edits may be worse than a shorter exact one. You need a scoring rule, such as lowest edit distance first, then longest, and you need to think about false positives. Fuzzy matching is also much costlier per position, so keep k small and try exact matching first.

# 3. Optimizing space when keys share prefixes
# A trie already shares prefixes, so go one level further:
# - **Radix / Patricia tree:** collapse chains of single-child nodes into one edge labeled with a string. Node count drops from the number of characters to roughly the number of keys. (Note that the `"id"` marker trick from earlier needs a sentinel like `None` here, since edge labels can now be multi-character.)
# - **DAWG / minimal automaton:** also merges shared *suffixes*. It helps less here because each key maps to a different id, unless ids are stored on edges, which is what an FST does.
# - **Cheaper node representation:** in Python, a dict per node is heavy. Use arrays when the alphabet is small (26 letters), sorted child arrays, or a double-array trie. For maximum compression, use a succinct trie (LOUDS), which stores the shape in bits.
# **Trade-off:** less memory, but more complex code and often slower or harder inserts. Compressed structures are best when the dictionary is static and built once.
