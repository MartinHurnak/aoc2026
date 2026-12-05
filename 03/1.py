import os
import sys
sys.path.insert(0, os.getcwd())
from test_run import test_and_run

dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test.txt")
inputfile = os.path.join(dirname, "input.txt")



def main(filename):
    with open(filename) as f:
        lines = f.readlines()

    squares = 0

    for y, line in enumerate(lines):

        for x, c1 in enumerate(line):
            if c1 != "#":
                continue

            for x2 in range(x+1, len(line)):
                if line[x2] != "#":
                    continue
                y2 = y + (x2 - x)
                if y2 < len(lines) and lines[y2][x] == "#" and lines[y2][x2] == "#":
                    squares +=1

    return squares


EXPECTED_TEST_RESULT = 5
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
