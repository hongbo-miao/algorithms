# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69a3c4396e73e4abccc9c14c/practice?questionId=69a3c6546e73e4abccc9c150

import heapq
from typing import List


class Shard:
    def __init__(self, name: str, start: int, end: int):
        self.name = name
        self.start = start
        self.end = end

    def __str__(self):
        return f"{self.name}:{self.start}:{self.end}"


# Time Complexity: O(n log n)
# Space Complexity:O(n)
class Solution:
    def rebalance(self, limit: int, input_shards: List[str]) -> List[str]:
        """
        Rebalances shards so that:
            1. At most `limit` shards overlap at any single key
            2. The full key range (min start → max end) stays continuously covered

        Strategy: process shards left to right. For each shard, slide its start
        forward until it fits within the overlap limit. If sliding pushes it past
        its own end, drop it. Fill any gaps by stretching the previous shard's end.
        """

        if not input_shards:
            return []

        # STEP 1: Parse "name:start:end" strings into Shard objects
        shards = []
        for text in input_shards:
            parts = text.split(":")
            shards.append(Shard(parts[0], int(parts[1]), int(parts[2])))

        # STEP 2: Sort shards left-to-right so we process them in order.
        # Secondary sort by end ensures shorter shards come first when
        # starts are equal, minimising how far later shards get nudged.
        shards.sort(key=lambda shard: (shard.start, shard.end))

        # STEP 3: Walk through each shard and find a valid placement
        #
        # active_ends: min-heap of end values of shards currently overlapping
        # at current_start. Smallest value on top = the shard ending soonest,
        # which tells us the minimum nudge needed when there's too much overlap.
        #
        # current_start: the position we're trying to place the current shard.
        # Acts as a moving floor — it only ever slides right, never left.
        # This ensures no two consecutive shards start at the same position.
        active_ends = []
        current_start = float("-inf")
        accepted_shards = []

        for shard in shards:
            # Never place this shard earlier than where the last shard started.
            current_start = max(current_start, shard.start)

            # Keep nudging current_start right until fewer than `limit`
            # shards are active at this position.
            while len(active_ends) >= limit:
                # Pop the shard that ends the soonest from the active heap.
                # If it already ended before current_start it was expired anyway
                # — discard it silently. If it's still active, jump just past
                # it, since that's the smallest nudge that frees up a slot.
                last_end = heapq.heappop(active_ends)
                if last_end >= current_start:
                    current_start = last_end + 1

            # If nudging pushed current_start past this shard's own end,
            # the shard is completely eclipsed — drop it entirely.
            if shard.end < current_start:
                continue

            # Gap check: if there's a hole between the previous accepted shard's
            # end and current_start, stretch the previous shard to fill it.
            # We only need to look one shard back because we fix gaps as we go.
            if accepted_shards and accepted_shards[-1].end < current_start - 1:
                accepted_shards[-1].end = current_start - 1

            # Lock in this shard at current_start and register it as active.
            shard.start = current_start
            accepted_shards.append(shard)
            heapq.heappush(active_ends, shard.end)

        return [str(shard) for shard in accepted_shards]
 