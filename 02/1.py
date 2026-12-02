import os
import sys
sys.path.insert(0, os.getcwd())
from test_run import test_and_run

dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test.txt")
inputfile = os.path.join(dirname, "input.txt")

color_map={
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def main(filename):
    with open(filename) as f:
        lines = f.readlines()
        path = lines[0].strip()
    
    current = 0
    distance = 0
    for step_str in path:
        step = color_map[step_str]
        step_dist = step - current

        if step_dist <= 0:
            step_dist += len(color_map)
        # print(current, "to", step, "distance", step_dist)
        current = step
        distance += step_dist

    return distance


EXPECTED_TEST_RESULT = 16
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
