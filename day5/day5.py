from microwave_buttons import BackspaceButton, OctalButton, ReplaceButton, DivideButton, MultiplyButton, AppendButton


def parse_button(definition: str):
    definition = definition[1:-1]

    if definition == "bksp":
        return BackspaceButton()

    if definition == "oct":
        return OctalButton()

    if "->" in definition:
        arrow_index = definition.index("->")
        a = definition[:arrow_index]
        b = definition[arrow_index + 2:]
        return ReplaceButton(a, b)

    if definition.startswith("/"):
        a = definition[1:]
        return DivideButton(a)

    if definition.startswith("*"):
        a = definition[1:]
        return MultiplyButton(a)

    return AppendButton(definition)


with open("input.txt") as definitions:
    definitions = definitions.read().split(" ")

buttons = [parse_button(definition) for definition in definitions]

results = set()

for button1 in buttons:
    screen1 = button1.press("0")
    for button2 in buttons:
        screen2 = button2.press(screen1)
        for button3 in buttons:
            screen3 = button3.press(screen2)
            results.add(screen3)

results_sum = sum(map(int, results))
print(f"Part 1: {results_sum}")

screens = ["0"]
results = {"0"}

while len(screens) > 0:
    screen = screens.pop()
    for button in buttons:
        new_screen = button.press(screen)
        if len(new_screen) > 4 or new_screen in results:
            continue
        results.add(new_screen)
        screens.append(new_screen)

results_sum = sum(map(int, results))
print(f"Part 2: {results_sum}")