# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6941b6aeb9d646bec48c68b7/practice?questionId=6941b7e8b9d646bec48c68bc

from typing import List, Optional, Tuple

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

    def longest_match(self, text: str, start: int) -> Tuple[Optional[str], int]:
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
    def tokenize(self, text: str, dictionary: List[str]) -> List[str]:
        # Build the trie from entries like "app:10" -> word="app", id="10".
        trie = Trie()
        for entry in dictionary:
            word, _, id = entry.partition(':')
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