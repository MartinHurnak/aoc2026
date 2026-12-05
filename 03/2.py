import os
import sys
from collections import defaultdict

sys.path.insert(0, os.getcwd())
from test_run import test_and_run


dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test2.txt")
inputfile = os.path.join(dirname, "input.txt")



def main(filename):
    with open(filename) as f:
        lines = f.readlines()

    trees = list()
    squares = set()
    trees_index = defaultdict(list)

    for y, line in enumerate(lines):

        for x, c1 in enumerate(line):
            if c1 == "#":
                trees.append((y, x)) 
                trees_index[y].append(x)
  
    for t, tree in enumerate(trees):
        y1, x1 = tree
        for other_tree in trees[t+1:]:
            y3, x3 = other_tree

            if (x1 + x3) % 2 != (y1 + y3) % 2: # they need to be both even or both odd for the integer division below to work
                continue

            x2 = (x1 + x3 - y1 + y3) //2
            y2 = (y1 + y3 + x1 - x3) //2
            if x2  not in trees_index.get(y2, []):
                continue

            x4 = (x1 + x3 + y1 - y3) // 2
            y4 = (y1 + y3 - x1 + x3) // 2

            if x4 in trees_index.get(y4, []):
                squares.add(tuple(sorted((tree, (y2, x2), other_tree, (y4, x4)))))

    print(squares)

    return len(squares)

EXPECTED_TEST_RESULT = 196
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
