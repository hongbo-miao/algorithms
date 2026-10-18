# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69308191cd79766b0b310224/practice?questionId=69308197cd79766b0b310225


class Solution:
    def stackEvents(self, samples: list[str]) -> list[str]:
        # e.g., ["5:main", "10:main->foo", "15:main->foo->bar", "20:main"]
        # Sample	        prev	            curr	            same prefix	 events
        # 5:main	        []	                [main]	            0	        start:5:main
        # 10:main->foo	    [main]	            [main, foo]	        1	        start:10:foo
        # 15:main->foo->bar	[main, foo]	        [main, foo, bar]	2	        start:15:bar
        # 20:main	        [main, foo, bar]	[main]	            1	        end:20:bar

        # Time Complexity: O(N × D) overall, where N is the number of samples and D is the maximum stack depth. For each sample, comparing stacks and generating events both require at most O(D) time.
        # - `partition` and `split` take time proportional to the sample’s length, which is at most O(D) frames (times the frame-name length).
        # - The `zip` loop compares at most min(len(prev), len(curr)) ≤ D frames.
        # - The two list comprehensions produce at most len(prev) + len(curr) ≤ 2D events.
        # Space Complexity: O(D) for storing the current and previous stack, in addition to the space needed to store the result events.
        # - `prev` and `curr` each hold at most D frames.
        # - The events list is the output, which can be O(N × D) in the worst case, and already says it is excluded.
        events = []
        prev = []  # stack from the previous sample

        for sample in samples:
            # partition(":") splits the string at the FIRST ":" and always returns 3 parts: (text before ":", the ":" itself, text after ":")
            # "10:main->foo".partition(":")  ->  ("10", ":", "main->foo")
            #                                      time  _     trace
            # The middle part is the separator. We don't need it, so we store it in `_` (a common name for "ignore this value").
            # If there is no ":" in the string, the last two parts are empty strings:
            # "10".partition(":")            ->  ("10", "", "")
            # "0:".partition(":")            ->  ("0", ":", "")

            # "10:main->foo" -> time = "10", trace = "main->foo"
            time, _, trace = sample.partition(":")

            # "main->foo" -> ["main", "foo"]   ("" -> [])
            curr = trace.split("->") if trace else []

            # How many frames at the start are the same as before?
            # zip pairs up prev and curr frame by frame, and stops at the shorter one.
            #
            # Example: sample "20:main"
            #   prev = [main, foo, bar]
            #   curr = [main]
            #   zip(prev, curr) -> (main, main)      same -> prefix = 1
            #   (zip stops here because curr has no more frames)
            #   prefix = 1
            #
            # Example: sample "10:main->foo"
            #   prev = [main]
            #   curr = [main, foo]
            #   zip(prev, curr) -> (main, main)      same -> prefix = 1
            #   prefix = 1
            #
            # Example where frames differ: prev = [main, foo], curr = [main, bar]
            #   (main, main) same -> prefix = 1
            #   (foo, bar)   different -> break
            #   prefix = 1
            prefix = 0
            for a, b in zip(prev, curr):
                if a != b:
                    break
                prefix += 1

            # Old frames that are gone -> end (innermost first)
            # prev[prefix:] = the frames in prev AFTER the shared part.
            # reversed() makes the last (innermost) frame end first.
            #
            # Example: sample "20:main"
            #   prev = [main, foo, bar], prefix = 1
            #   prev[1:]           -> [foo, bar]
            #   reversed(...)      -> bar, foo
            #   events added: "end:20:bar", "end:20:foo"
            events += [f"end:{time}:{f}" for f in reversed(prev[prefix:])]

            # New frames that appeared -> start (outermost first)
            # curr[prefix:] = the frames in curr AFTER the shared part.
            #
            # Example: sample "15:main->foo->bar"
            #   curr = [main, foo, bar], prefix = 2
            #   curr[2:]           -> [bar]
            #   events added: "start:15:bar"
            #
            # Example: sample "5:main" (first sample, prev is empty)
            #   curr = [main], prefix = 0
            #   curr[0:]           -> [main]
            #   events added: "start:5:main"
            events += [f"start:{time}:{f}" for f in curr[prefix:]]

            # This sample becomes "previous" for the next loop.
            # Example: after "10:main->foo", prev = [main, foo]
            prev = curr

        return events
