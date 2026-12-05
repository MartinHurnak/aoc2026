import os
import sys
import re

sys.path.insert(0, os.getcwd())
from test_run import test_and_run

dirname = os.path.dirname(__file__)
testfile = os.path.join(dirname, "test.txt")
inputfile = os.path.join(dirname, "input.txt")

class Button:
    pass

class SingleOperandButton(Button):
    def __init__(self, value):
        super().__init__()
        self.value = value

class AppendButton(SingleOperandButton):
    def press(self, display):
        return display * 10 + self.value # pushes new digit the the back


class MultiplyButton(SingleOperandButton):
    def press(self, display):
        return display * self.value

class DivideButton(SingleOperandButton):
    def press(self, display):
        return display // self.value 

class ReplaceButton(Button):
    def __init__(self, value1, value2):
        super().__init__()
        self.value1 = str(value1)
        self.value2 = str(value2)

    def press(self, display):
        return(int(str(display).replace(self.value1, self.value2)))

class OctalButton(Button):
    def press(self, display):
        return int(oct(display)[2:])

class BackspaceButton(Button):
    def press(self, display):
        return display // 10  # erases the last digit




def main(filename):
    with open(filename) as f:
        lines = f.readlines()

    buttons = []
    for button in lines[0].strip().split():
        operand = re.fullmatch(r"\[([0-9])\]", button)
        if operand:
            buttons.append(AppendButton(int(operand.group(1))))
            continue
        
        operand = re.fullmatch(r"\[\*([0-9])\]", button)
        if operand:
            buttons.append(MultiplyButton(int(operand.group(1))))
            continue
        
        operand = re.fullmatch(r"\[\/([0-9])\]", button)
        if operand:
            buttons.append(DivideButton(int(operand.group(1))))
            continue

        operand = re.fullmatch(r"\[([0-9])->([0-9])\]", button)
        if operand:
            buttons.append(ReplaceButton(operand.group(1), operand.group(2)))
            continue

        if button == "[oct]":
            buttons.append(OctalButton())
        elif button == "[bksp]":
            buttons.append(BackspaceButton())


    displays = [0]
    display_results = set()

    for b1 in buttons:
        display = displays[0]
        display = b1.press(display)
        displays.append(display)
        display_results.add(display)

        for b2 in buttons:
            display = displays[1]
            display = b2.press(display)
            display_results.add(display)
            for b3 in buttons:
                display_results.add(b3.press(display))
        displays.pop()

    return sum(display_results)


EXPECTED_TEST_RESULT = 4268
test_and_run(main, testfile, EXPECTED_TEST_RESULT, inputfile)
