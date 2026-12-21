from collections import deque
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

    seen = set()
    q = deque([0])
    while q:
        value = q.popleft()
        if value in seen or len(str(value)) > 4:
            continue
        seen.add(value)
        q.extend(press(button, value) for button in buttons)

    print(sum(seen))


if __name__ == "__main__":
    main()
