import os
import sys
from collections import Counter

sys.path.insert(0, os.getcwd())
from test_run import test_and_run


dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test.txt")
inputfile = os.path.join(dirname, "input.txt")

def main(filename):
    with open(filename) as f:
        lines = f.readlines()

    counter = Counter()
    for line in lines:
        counter[int(line.strip())] +=1

    mc = counter.most_common()[-3:]

    return mc[0][0] * mc[1][0] * mc[2][0]


EXPECTED_TEST_RESULT = 193050
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
