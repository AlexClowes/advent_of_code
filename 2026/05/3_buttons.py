from itertools import product
import re


def press(button, value):
    if match := re.match(r"\[(\d)\]", button):
        operand = int(match.group(1))
        return 10 * value + operand
    if match := re.match(r"\[\*(\d)\]", button):
        operand = int(match.group(1))
        return value * operand
    if match := re.match(r"\[/(\d)\]", button):
        operand = int(match.group(1))
        return value // operand
    if match := re.match(r"\[(\d)->(\d)]", button):
        operand1, operand2 = match.group(1, 2)
        return int(str(value).replace(operand1, operand2))
    if button == "[oct]":
        return int(oct(value)[2:])
    if button == "[bksp]":
        return value // 10
    raise ValueError(f"Unexpected button '{button}'")


def main():
    with open("buttons.txt") as f:
        buttons = f.read().strip().split(" ")

    seen = {0}
    for choices in product(buttons, repeat=3):
        value = 0
        for choice in choices:
            value = press(choice, value)
            seen.add(value)

    print(sum(seen))


if __name__ == "__main__":
    main()
