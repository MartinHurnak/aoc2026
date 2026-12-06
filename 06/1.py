import os
import sys
import re
from collections import defaultdict, deque

sys.path.insert(0, os.getcwd())
from test_run import test_and_run

dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test.txt")
inputfile = os.path.join(dirname, "input.txt")

def main(filename):
    with open(filename) as f:
        lines = f.readlines()


    adj = defaultdict(set)
    for line in lines:
        first, second = line.strip().split("-")
        first = int(first)
        second = [int(i) for i in second.split(",")]
        adj[first].update(second)
        for s in second:
            adj[s].add(first)

    # run bfs from all corners
    # middle of the grid is the first node discovered from all 4 corners

    corners = [n[0] for n in adj.items() if len(n[1]) == 2]
    visited = {n: [False, False, False, False] for n in adj.keys()}

    queue = deque()
    for c, id in enumerate(corners):
        queue.append((id, c))
        visited[id][c] = True
    
    while True:
        current_id, origin_corner = queue.popleft()
        for neighbour in adj[current_id]:
            if visited[neighbour][origin_corner]:
                continue
            visited[neighbour][origin_corner] = True
            if all(visited[neighbour]):
                return neighbour
            queue.append((neighbour, origin_corner))

    return None


EXPECTED_TEST_RESULT = 6
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
