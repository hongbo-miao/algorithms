# https://www.hack2hire.com/question-bank/companies/xai/coding-questions/695d647b68e2c0dd046c4af1/practice?questionId=695d73139c1c1f40daea737f


class CacheNode:
    """Represents a node in the RadixCache tree.

    Each node stores an edge segment (a list of integer tokens leading to it)
    and maps child branch keys (first token of child segment) to child nodes.
    """

    def __init__(self, segment: list[int]):
        self.segment: list[int] = segment  # Token sequence on the incoming edge
        # Map: first token of child -> child CacheNode
        self.children: dict[int, CacheNode] = {}
        # True if an inserted sequence terminates at this node
        self.is_end: bool = False


def common_prefix_length(seq1: list[int], seq2: list[int]) -> int:
    """Calculates the length of the longest common prefix between two sequence slices."""
    match_len = 0
    max_len = min(len(seq1), len(seq2))
    while match_len < max_len and seq1[match_len] == seq2[match_len]:
        match_len += 1
    return match_len


class RadixCache:
    """A compressed prefix tree (Radix Tree) optimized for storing and querying

    integer sequences with shared prefixes.
    """

    def __init__(self):
        self.root = CacheNode([])

    def insert(self, sequence: list[int]) -> None:
        """Inserts a sequence of integers into the cache."""
        if not sequence:
            return

        curr_node = self.root
        remaining = sequence  # Unmatched portion of the input sequence

        while remaining:
            first_token = remaining[0]
            child_node = curr_node.children.get(first_token)

            # Case 1: No outgoing edge starts with this token. Create a new leaf.
            if child_node is None:
                leaf_node = CacheNode(remaining)
                leaf_node.is_end = True
                curr_node.children[first_token] = leaf_node
                return

            match_len = common_prefix_length(child_node.segment, remaining)

            # Case 2: Partial edge match. Split the existing edge at the mismatch point.
            if match_len < len(child_node.segment):
                child_node = self._split_edge(
                    parent_node=curr_node, child_node=child_node, split_index=match_len
                )

            # Move down the tree and strip off matched prefix
            curr_node = child_node
            remaining = remaining[match_len:]

        # Mark the final node as a valid terminal sequence point
        curr_node.is_end = True

    def exists(self, sequence: list[int]) -> bool:
        """Checks whether the exact sequence was previously inserted.
        Returns True only if the sequence fully matches and ends at a terminal node.

        e.g., Execution Trace for exists([1, 2, 3]):
        ------------------------------------------------
        Tree Structure in Cache:
            Root
            └── [1, 2]  (is_end = False)
                └── [3] (is_end = True)

        Step-by-step traversal using 'while remaining':
        1. Initial State:
            curr_node = Root, remaining = [1, 2, 3]

        2. Iteration 1 (remaining = [1, 2, 3]):
            - first_token = 1 -> finds child Node([1, 2])
            - common_prefix_length([1, 2], [1, 2, 3]) = 2 (matches full edge [1, 2])
            - Advances: curr_node = Node([1, 2]), remaining = [3]

        3. Iteration 2 (remaining = [3]):
            - first_token = 3 -> finds child Node([3])
            - common_prefix_length([3], [3]) = 1 (matches full edge [3])
            - Advances: curr_node = Node([3]), remaining = []

        4. Loop Exit & Final Check (remaining = []):
            - Loop terminates because remaining is empty.
            - Returns curr_node.is_end (Node([3]).is_end == True) -> True.
        """
        if not sequence:
            return False

        curr_node = self.root
        remaining = sequence

        while remaining:
            first_token = remaining[0]
            child_node = curr_node.children.get(first_token)

            # No branch found for the next token
            if child_node is None:
                return False

            # The entire edge segment must match the remaining sequence prefix
            match_len = common_prefix_length(child_node.segment, remaining)
            if match_len < len(child_node.segment):
                return False

            # Advance down the tree
            curr_node = child_node
            remaining = remaining[len(child_node.segment) :]

        # Only return True if an exact sequence was completed here (not just a prefix)
        return curr_node.is_end

    def _split_edge(
        self, parent_node: CacheNode, child_node: CacheNode, split_index: int
    ) -> CacheNode:
        """Splits an edge between parent_node and child_node at split_index.

        Transformation:
            parent --[abcd]--> child
        becomes:
            parent --[ab]--> mid --[cd]--> child

        Returns:
            The newly created middle node (`mid`).
        """
        # Create middle node with the shared prefix
        mid_node = CacheNode(child_node.segment[:split_index])

        # Trim child node's segment to retain only the suffix after the split point
        child_node.segment = child_node.segment[split_index:]

        # Re-link nodes
        parent_node.children[mid_node.segment[0]] = mid_node
        mid_node.children[child_node.segment[0]] = child_node

        return mid_node
