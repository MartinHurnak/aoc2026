import os
import sys
from collections import Counter
sys.path.insert(0, os.getcwd())
from test_run import test_and_run

dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test2.txt")
inputfile = os.path.join(dirname, "input.txt")

def main(filename):
    with open(filename) as f:
        lines = f.readlines()
        path = lines[0].strip()
    
    counter = Counter(path)
    distance = 6 * counter["r"]
    step_diff = 0
    for c in "vbgyo":
        if c in counter:
            distance += 5 - step_diff
            distance += 6 * (counter[c] - 1)
            step_diff = 0
        else:
            step_diff += 1
    
    return distance


EXPECTED_TEST_RESULT = 103
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
