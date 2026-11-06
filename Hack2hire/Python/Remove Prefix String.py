# https://www.hack2hire.com/question-bank/questions/coding-questions/68ac4e241bf7d2097f647ef4/practice?questionId=68ac50961bf7d2097f647ef5&collectionKey=hack2hire-50-picks

from typing import List

class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            # Method 1
            # if c not in node:
            #     node[c] = {}
            # node = node[c]

            # Method 2
            node = node.setdefault(c, {})
        node["isWord"] = True

    def traverse(self, word):
        node = self.root
        for c in word:
            if c not in node:
                return None
            node = node[c]
        return node


class Solution:
    def removePrefix(self, words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.insert(word)

        res = []
        for word in words:
            node = trie.traverse(word)
            # Only the "isWord" marker means no longer word passes through here
            # 
            # Example with words = ["a", "abc"]:
            # - For "a", node = {"isWord": True, "b": {...}}, so len(node) > 1.
            #   Because "b" exists, "a" is a prefix of a longer word ("abc").
            # - For "abc", node = {"isWord": True}, so len(node) == 1.
            #   Only "isWord" remains, meaning no longer word extends past "abc".
            #
            # Note: We cannot check `node["isWord"]` here because both "a" and "abc" 
            # have `isWord = True`. Checking `len(node) == 1` confirms zero child branches.
            if len(node) == 1:
                res.append(word)
        return res
