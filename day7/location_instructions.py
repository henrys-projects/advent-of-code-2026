class AbsoluteLocationInstruction:
    def __init__(self, location):
        self.location = location

    def evaluate_location(self, instructions):
        return self.location


class RelativeLocationInstruction:
    def __init__(self, x_name, offset):
        self.x_name = x_name
        self.offset = offset

    def evaluate_location(self, instructions):
        x_location = instructions[self.x_name].evaluate_location(instructions)
        return x_location[0] + self.offset[0], x_location[1] + self.offset[1]


class BetweenLocationInstruction:
    def __init__(self, x_name, y_name):
        self.x_name = x_name
        self.y_name = y_name

    def evaluate_location(self, instructions):
        x_location = instructions[self.x_name].evaluate_location(instructions)
        y_location = instructions[self.y_name].evaluate_location(instructions)

        return (x_location[0] + y_location[0]) // 2, (x_location[1] + y_location[1]) // 2


class AbsoluteLocationInstruction2:
    def __init__(self, name, location):
        self.name = name
        self.location = location

    def populate_locations(self, locations):
        locations[self.name] = self.location
        return True


class RelativeLocationInstruction2:
    def __init__(self, name, x_name, offset):
        self.name = name
        self.x_name = x_name
        self.offset = offset

    def populate_locations(self, locations):
        if self.x_name in locations:
            x_location = locations[self.x_name]
            locations[self.name] = x_location[0] + self.offset[0], x_location[1] + self.offset[1]
            print(self.name)
            return True
        if self.name in locations:
            this_location = locations[self.name]
            locations[self.x_name] = this_location[0] - self.offset[0], this_location[1] - self.offset[1]
            print(self.x_name)
            return True
        return False


class BetweenLocationInstruction2:
    def __init__(self, name, x_name, y_name):
        self.name = name
        self.x_name = x_name
        self.y_name = y_name

    def populate_locations(self, locations):
        if self.x_name in locations and self.y_name in locations:
            x_location = locations[self.x_name]
            y_location = locations[self.y_name]
            locations[self.name] = (x_location[0] + y_location[0]) // 2, (x_location[1] + y_location[1]) // 2
            print(self.name)
            return True
        elif self.name in locations and self.x_name in locations:
            this_location = locations[self.name]
            x_location = locations[self.x_name]
            locations[self.y_name] = (2 * this_location[0] - x_location[0], 2 * this_location[1] - x_location[1])
            print(self.y_name)
            return True
        elif self.name in locations and self.y_name in locations:
            this_location = locations[self.name]
            y_location = locations[self.y_name]
            locations[self.x_name] = (2 * this_location[0] - y_location[0], 2 * this_location[1] - y_location[1])
            print(self.x_name)
            return True
        return False
