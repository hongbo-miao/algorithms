from dataclasses import dataclass, field


# Tree node: a file (no children) or a directory (children: name -> Node)
@dataclass
class Node:
    is_file: bool = False
    children: dict = field(default_factory=dict)


class InMemoryUnixFileSystem:
    def __init__(self):
        self.root = Node()
        self.cwd = []  # [] means "/" (needed for Part 3)

    # ---------- helpers ----------

    def _parts(self, path: str) -> list:
        """Turn a path into clean parts: handles '//', trailing '/', '.', '..'."""
        if not path:
            raise ValueError("empty path")
        # Absolute path starts at root; relative path starts at cwd
        parts = [] if path.startswith("/") else list(self.cwd)
        for p in path.split("/"):
            if p == "" or p == ".":
                continue
            if p == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(p)
        return parts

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
        if parts[-1] in parent.children:
            raise FileExistsError("already exists")
        parent.children[parts[-1]] = Node()

    def ls(self, path: str = ".") -> list:
        """List a directory's children (sorted), or just the name for a file."""
        parts = self._parts(path)
        node = self._find(parts)
        if node is None:
            raise FileNotFoundError(path)
        if node.is_file:
            return [parts[-1]]
        return sorted(node.children)

    # ---------- Part 2 ----------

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
        if not parts or parts == self.cwd:  # never remove / or the cwd
            return False
        node = self._find(parts)
        if node is None or node.is_file or node.children:  # must be an empty dir
            return False
        # Delete by removing the name from the parent's children
        parent = self._find(parts[:-1])
        name = parts[-1]
        del parent.children[name]
        return True

    # ---------- Part 3 ----------

    def cd(self, path: str = "/") -> None:
        """Change the current directory. The target must be a directory."""
        parts = self._parts(path)
        node = self._find(parts)
        if node is None:
            raise FileNotFoundError(path)
        if node.is_file:
            raise NotADirectoryError(path)
        self.cwd = parts

    def pwd(self) -> str:
        """Return the current directory as a path string, e.g. '/a/b'."""
        return "/" + "/".join(self.cwd)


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
    assert _raises(FileNotFoundError, fs.mkdir, "/workspace/src")  # no -p
    fs.mkdir("/workspace")
    fs.mkdir("/workspace/src")
    assert _raises(FileExistsError, fs.mkdir, "/workspace/src")
    assert _raises(FileExistsError, fs.mkdir, "/")
    fs.touch("/workspace/src/app.py")
    fs.touch("/workspace/README.md")
    assert fs.ls("/") == ["workspace"]
    assert fs.ls("/workspace") == ["README.md", "src"]
    assert fs.ls("/workspace/src") == ["app.py"]
    assert fs.ls("/workspace/src/app.py") == ["app.py"]
    assert fs.ls("//workspace//src/") == ["app.py"]
    assert _raises(IsADirectoryError, fs.touch, "/")
    assert _raises(FileNotFoundError, fs.touch, "/nope/x.txt")
    assert _raises(FileExistsError, fs.mkdir, "/workspace/README.md")
    assert _raises(IsADirectoryError, fs.touch, "/workspace/src")
    assert _raises(FileNotFoundError, fs.touch, "/workspace/README.md/x")

    # Part 2
    assert fs.rm("/workspace/src/app.py") is True
    assert fs.ls("/workspace/src") == []
    assert fs.rmdir("/workspace/src") is True
    assert fs.ls("/workspace") == ["README.md"]
    assert fs.rmdir("/workspace") is False
    assert fs.rm("/workspace") is False
    assert fs.rm("/workspace/README.md") is True
    assert fs.rmdir("/workspace") is True
    assert fs.rmdir("/") is False
    assert fs.rm("/missing") is False
    assert fs.ls("/") == []

    # Part 3
    fs = InMemoryUnixFileSystem()
    fs.mkdir("/home")
    fs.mkdir("/home/hongbo")
    fs.mkdir("/home/hongbo/projects")
    fs.cd("/home/hongbo")
    assert fs.pwd() == "/home/hongbo"
    fs.touch("notes.txt")
    fs.mkdir("./tmp")
    assert fs.ls() == ["notes.txt", "projects", "tmp"]
    fs.cd("projects")
    assert fs.ls("..") == ["notes.txt", "projects", "tmp"]
    assert fs.ls("../notes.txt") == ["notes.txt"]
    fs.cd("../../..")
    assert fs.pwd() == "/"
    fs.cd("..")
    assert fs.pwd() == "/"
    fs.cd("home/./hongbo//tmp/")
    assert fs.pwd() == "/home/hongbo/tmp"
    assert fs.rmdir(".") is False
    assert _raises(FileNotFoundError, fs.cd, "missing")
    assert _raises(NotADirectoryError, fs.cd, "../notes.txt")
    assert fs.pwd() == "/home/hongbo/tmp"
    fs.cd("..")
    assert fs.rmdir("tmp") is True
    assert fs.rm("notes.txt") is True
    assert fs.ls() == ["projects"]

    print("all tests passed")


if __name__ == "__main__":
    run_tests()
