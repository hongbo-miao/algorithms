# Tree node: a file (no children) or a directory (children: name -> Node)


class Node:
    def __init__(self, is_file=False):
        self.is_file = is_file
        self.children = {}  # new dict per node, never share a default {}


class InMemoryUnixFileSystem:
    def __init__(self):
        self.root = Node()

    # ---------- helpers ----------
    def _parts(self, path: str) -> list:
        """Split a path into names, dropping empties: '/a//b/' -> ['a', 'b']."""
        return [p for p in path.split("/") if p]

    def _find(self, parts: list):
        """Return the node at parts, or None if it doesn't exist."""
        node = self.root
        for p in parts:  # walk down from root one name at a time
            if node.is_file or p not in node.children:
                return None
            node = node.children[p]
        return node

    def _parent(self, parts: list):
        """Return the parent directory node, or raise if it's missing."""
        parent = self._find(parts[:-1])
        if parent is None or parent.is_file:
            raise FileNotFoundError("parent directory does not exist")
        return parent

    # ---------- Part 1 ----------
    def touch(self, path: str) -> None:
        """Create an empty file. Do nothing if the file already exists."""
        parts = self._parts(path)
        if not parts:
            raise IsADirectoryError("cannot touch /")
        parent = self._parent(parts)
        name = parts[-1]
        if name not in parent.children:  # new file
            parent.children[name] = Node(is_file=True)
        elif not parent.children[name].is_file:
            raise IsADirectoryError("a directory has that name")

    def mkdir(self, path: str) -> None:
        """Create a directory. Not mkdir -p: the parent must already exist."""
        parts = self._parts(path)
        if not parts:
            raise FileExistsError("/ already exists")
        parent = self._parent(parts)
        name = parts[-1]
        if name in parent.children:  # file or dir with that name
            raise FileExistsError("already exists")
        parent.children[name] = Node()

    def ls(self, path: str) -> list:
        """List a directory's children (sorted), or just the name for a file."""
        parts = self._parts(path)
        node = self._find(parts)
        if node is None:
            raise FileNotFoundError(path)
        if node.is_file:
            return [parts[-1]]
        return sorted(node.children)

    def rm(self, path: str) -> bool:
        """Delete a file. Return False if it's missing or a directory."""
        parts = self._parts(path)
        node = self._find(parts)
        if node is None or not node.is_file:
            return False
        # Delete by removing the name from the parent's children
        parent = self._find(parts[:-1])
        name = parts[-1]
        del parent.children[name]
        return True

    def rmdir(self, path: str) -> bool:
        """Delete an empty directory. Return False if not allowed."""
        parts = self._parts(path)
        if not parts:  # never remove /
            return False
        node = self._find(parts)
        if node is None or node.is_file or node.children:  # must be an empty dir
            return False
        # Delete by removing the name from the parent's children
        parent = self._find(parts[:-1])
        name = parts[-1]
        del parent.children[name]
        return True


# ---------- tests ----------
def _raises(exc, fn, *args):
    try:
        fn(*args)
    except exc:
        return True
    return False


def run_tests():
    # Part 1
    fs = InMemoryUnixFileSystem()
    assert _raises(FileNotFoundError, fs.mkdir, "/workspace/src")  # not -p
    fs.mkdir("/workspace")
    fs.mkdir("/workspace/src")
    assert _raises(FileExistsError, fs.mkdir, "/workspace/src")
    assert _raises(FileExistsError, fs.mkdir, "/")
    fs.touch("/workspace/src/app.py")
    fs.touch("/workspace/README.md")
    fs.touch("/workspace/README.md")  # already exists: no-op
    assert fs.ls("/") == ["workspace"]
    assert fs.ls("/workspace") == ["README.md", "src"]
    assert fs.ls("/workspace/src") == ["app.py"]
    assert fs.ls("/workspace/src/app.py") == ["app.py"]
    assert fs.ls("//workspace//src/") == ["app.py"]
    assert _raises(FileNotFoundError, fs.ls, "/missing")
    assert _raises(IsADirectoryError, fs.touch, "/")
    assert _raises(FileNotFoundError, fs.touch, "/nope/x.txt")
    assert _raises(FileExistsError, fs.mkdir, "/workspace/README.md")
    assert _raises(FileNotFoundError, fs.mkdir, "/workspace/README.md/x")
    assert _raises(IsADirectoryError, fs.touch, "/workspace/src")
    assert _raises(FileNotFoundError, fs.touch, "/workspace/README.md/x")

    # Part 2
    assert fs.rm("/workspace/src/app.py") is True
    assert fs.ls("/workspace/src") == []
    assert fs.rmdir("/workspace/src") is True
    assert fs.ls("/workspace") == ["README.md"]
    assert fs.rmdir("/workspace") is False  # still contains README.md
    assert fs.rm("/workspace") is False  # is a directory
    assert fs.rm("/workspace/README.md") is True
    assert fs.rmdir("/workspace") is True
    assert fs.rmdir("/") is False
    assert fs.rm("/missing") is False
    assert fs.rmdir("/missing") is False
    assert fs.ls("/") == []

    print("all tests passed")


if __name__ == "__main__":
    run_tests()
