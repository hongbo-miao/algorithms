# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/692f5158cd79766b0b310122/practice?questionId=692f515ecd79766b0b310123

import os
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

"""
Provided Html Parser implementation. You should NOT modify it.
"""


class HtmlParser:
    def __init__(self, urls, edges):
        self.graph = {}
        for u in urls:
            self.graph[u] = []

        for edge in edges:
            from_idx = edge[0]
            to_idx = edge[1]
            self.graph[urls[from_idx]].append(urls[to_idx])

    def getUrls(self, url):
        try:
            time.sleep(0.01)  # Simulate network latency
        except:
            pass

        links = self.graph.get(url)
        if links is None:
            return []
        return links


class Solution:
    def crawl(self, startUrl, htmlParser):
        # TODO: Implement crawl logic.
        host = self.getHost(startUrl)

        # URLs we've already scheduled (fragment removed, so page#a == page#b).
        # Only the main thread touches this set, so no lock is needed.
        visited = {self.sanitize(startUrl)}

        # The "with" block shuts the pool down automatically when we leave it.
        with ThreadPoolExecutor(max_workers=max(4, os.cpu_count() or 4)) as pool:
            # pool.submit(...) starts getUrls(startUrl) on a worker thread and returns a Future right away (it does NOT wait for the fetch).
            # "pending" is the set of Futures that are still running.
            pending = {pool.submit(htmlParser.getUrls, startUrl)}

            # Keep going as long as at least one fetch is still in flight.
            # When it's empty, there is nothing left to crawl.
            while pending:
                # Block until at least ONE Future finishes (FIRST_COMPLETED).
                # Returns two sets:
                #   done    -> Futures that have finished
                #   pending -> Futures that are still running
                # We overwrite "pending" with the still-running ones.
                done, pending = wait(pending, return_when=FIRST_COMPLETED)

                for future in done:
                    # future.result() gives the return value of getUrls, i.e. the list of links found on that page.
                    # (It's already finished, so this doesn't block. If getUrls raised an error, it is re-raised here.)
                    for link in future.result():
                        clean = self.sanitize(link)

                        # Only follow links that are new AND on the same host.
                        if clean not in visited and self.getHost(clean) == host:
                            visited.add(clean)  # mark it so we never submit it twice

                            # Start fetching this new page right away and track its Future so the loop waits for it too.
                            pending.add(pool.submit(htmlParser.getUrls, link))

        return list(visited)

    def getHost(self, url):
        # "http://example.com/page1" -> "example.com"
        return url.split("://")[-1].split("/")[0]

    def sanitize(self, url):
        # "http://example.com/page#section" -> "http://example.com/page"
        return url.split("#")[0]


def main():
    test1()
    test2()
    test3()


def test1():
    print("===== Test 1 =====")

    urls = [
        "http://example.com/page1",
        "http://example.com/page2",
        "http://example.com/page3#sectionA",
        "http://example.net/page4#",
    ]
    edges = [[0, 1], [0, 2], [1, 3], [2, 0]]
    startUrl = "http://example.com/page1"

    parser = HtmlParser(urls, edges)
    solution = Solution()
    result = solution.crawl(startUrl, parser)
    print(result)
    # Expected: ["http://example.com/page1", "http://example.com/page2", "http://example.com/page3"]


def test2():
    print("===== Test 2 =====")

    urls = [
        "http://news.yahoo.com/home",
        "http://news.google.com/top",
        "http://news.yahoo.com/news",
    ]
    edges = [[1, 0], [0, 2]]
    startUrl = "http://news.google.com/top"

    parser = HtmlParser(urls, edges)
    solution = Solution()
    result = solution.crawl(startUrl, parser)
    print(result)
    # Expected: ["http://news.google.com/top"]


def test3():
    print("===== Test 3 =====")

    urls = [
        "http://site.com/a",
        "http://site.com/b#frag1",
        "http://site.com/b#frag2",
        "http://site.com/c",
        "http://other.com/x",
        "http://site.com/d",
        "http://site.com/e#",
        "http://site.com/f",
    ]
    edges = [
        [0, 1],
        [0, 2],
        [1, 3],
        [2, 3],
        [3, 4],
        [3, 5],
        [5, 0],
        [5, 6],
        [6, 7],
        [7, 0],
    ]
    startUrl = "http://site.com/a"

    parser = HtmlParser(urls, edges)
    solution = Solution()
    result = solution.crawl(startUrl, parser)
    print(result)
    # Expected: ["http://site.com/a", "http://site.com/b", "http://site.com/c",
    # "http://site.com/d", "http://site.com/e", "http://site.com/f"]


if __name__ == "__main__":
    main()
