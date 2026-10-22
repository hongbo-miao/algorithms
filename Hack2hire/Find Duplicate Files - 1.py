# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6934db5e5f306485cc5f08b9/practice?questionId=6934e59f5f306485cc5f08be

import hashlib
from io import BytesIO
from typing import List, Optional

#
# Node representing either a directory or file in the simulated file system
#
class FSNode:
    def __init__(self, isDir=None, content=None):
        if content is not None:
            self.isDir = False
            self.content = content
        else:
            self.isDir = isDir if isDir is not None else True
            if self.isDir:
                self.children = {}

#
# In-memory file system implementation
#
class FileSystem:
    def __init__(self):
        self.root = FSNode(True)

    # Add a file from string content
    def addFile(self, path: str, content: str):
        self.addFileBytes(path, content.encode())

    # Add a file from raw bytes
    def addFileBytes(self, path: str, content: bytes):
        parts = self.splitPath(path)
        curr = self.root

        for i in range(len(parts) - 1):
            part = parts[i]
            if part not in curr.children:
                curr.children[part] = FSNode(True)
            curr = curr.children[part]
        fileName = parts[len(parts) - 1]
        curr.children[fileName] = FSNode(content=content)

    def listFiles(self, path: str) -> List[str]:
        node = self.getNode(path)
        if node is None or not node.isDir:
            return []
        result = []
        prefix = path if path.endswith("/") else path + "/"
        for name in node.children.keys():
            result.append(prefix + name)
        return result

    def isDirectory(self, path: str) -> bool:
        node = self.getNode(path)
        return node is not None and node.isDir

    def getFileSize(self, path: str) -> int:
        node = self.getNode(path)
        if node is None or node.isDir:
            return 0
        return len(node.content)

    def openStream(self, path: str):
        node = self.getNode(path)
        if node is None or node.isDir:
            return BytesIO(b'')
        return BytesIO(node.content)

    def getNode(self, path: str) -> Optional[FSNode]:
        if path == "/":
            return self.root
        parts = self.splitPath(path)
        curr = self.root
        for part in parts:
            if curr is None or not curr.isDir or part not in curr.children:
                return None
            curr = curr.children[part]
        return curr

    def splitPath(self, path: str) -> List[str]:
        cleaned = path
        if cleaned.startswith("/"):
            cleaned = cleaned[1:]
        if cleaned.endswith("/"):
            cleaned = cleaned[:-1]
        if not cleaned:
            return []
        return cleaned.split("/")

class DuplicateFileFinder:
    def __init__(self, fs: FileSystem):
        self.fs = fs

    def findDuplicateFiles(self, limit: int) -> List[List[str]]:
        # Collect all file paths via iterative DFS (template with seen)
        allFilePaths = []
        st = ["/"]
        seen = {"/"}

        while st:
            u = st.pop()
            if not self.fs.isDirectory(u):
                allFilePaths.append(u)  # visit action
                continue                # no early return, we want every file
            for v in self.fs.listFiles(u):
                if v not in seen:
                    st.append(v)
                    seen.add(v)

        # Group files by size (only same-size files can be duplicates)
        sizeMap = {}
        for path in allFilePaths:
            size = self.fs.getFileSize(path)
            if size not in sizeMap:
                sizeMap[size] = []
            sizeMap[size].append(path)

        # For each size group with 2+ files, compute hash and group by hash
        result = []
        for paths in sizeMap.values():
            if len(paths) < 2:
                continue
            hashMap = {}
            for path in paths:
                h = self.computeHash(path, limit)   # pass limit
                if h not in hashMap:
                    hashMap[h] = []
                hashMap[h].append(path)
            # Collect groups with 2+ files
            for sameHashPaths in hashMap.values():
                if len(sameHashPaths) >= 2:
                    result.append(sorted(sameHashPaths))

        return result

    def computeHash(self, path: str, limit: int) -> str:
        m = hashlib.sha256()
        with self.fs.openStream(path) as stream:
            for chunk in iter(lambda: stream.read(limit), b""):  # never reads more than limit
                m.update(chunk)
        return m.hexdigest()

class Solution:
    @staticmethod
    def main():
        Solution.test1()
        Solution.test2()
        Solution.test3()

    @staticmethod
    def test1():
        print("===== Test 1 =====")
        fs = FileSystem()
        fs.addFile("/a/x.txt", "hello world")
        fs.addFile("/c/y.txt", "hello world")
        fs.addFile("/b/z.txt", "unique content")

        finder = DuplicateFileFinder(fs)
        limit = 5
        print(finder.findDuplicateFiles(limit))
        # Expected: [["/a/x.txt", "/b/z.txt", "/c/y.txt"]] or [["/a/x.txt", "/c/y.txt"]]

    @staticmethod
    def test2():
        print("===== Test 2 =====")

        fs = FileSystem()

        # Create large content (simulating multi-chunk files)
        sb = []
        for i in range(100):
            sb.append(f"This is line number {i} of the large file content.\n")
        largeContent = "".join(sb)

        fs.addFile("/data/big1.bin", largeContent)
        fs.addFile("/backup/big2.bin", largeContent)

        # Same prefix but different ending
        differentEnding = largeContent[:-10] + "DIFFERENT!"
        fs.addFile("/other/big3.bin", differentEnding)

        fs.addFile("/dir1/a.txt", "content A")
        fs.addFile("/dir2/b.txt", "content A")
        fs.addFile("/dir3/c.txt", "content A")

        finder = DuplicateFileFinder(fs)
        limit = 128  # much smaller than large files
        print(finder.findDuplicateFiles(limit))
        # Expected: [["/backup/big2.bin", "/data/big1.bin"], ["/dir1/a.txt", /dir2/b.txt", "/dir3/c.txt"]]

    @staticmethod
    def test3():
        print("===== Test 3 =====")
        fs = FileSystem()

        fs.addFile("/empty/a.txt", "")
        fs.addFile("/empty/b.txt", "")
        fs.addFile("/empty/c.txt", "")
        fs.addFile("/long/a.txt", "abcdefghij")
        fs.addFile("/long/b.txt", "abcdefghij")
        fs.addFile("/same_size/x.txt", "abc")
        fs.addFile("/same_size/y.txt", "xyz")
        fs.addFile("/same_size/z.txt", "123")
        fs.addFile("/solo/only.txt", "I am alone")

        finder = DuplicateFileFinder(fs)
        limit = 3
        print(finder.findDuplicateFiles(limit))
        # Expected: [["/empty/a.txt", "/empty/b.txt", "/empty/c.txt"], ["/long/a.txt", "/long/b.txt"]]

if __name__ == "__main__":
    Solution.main()
