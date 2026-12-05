class AppendButton:
    def __init__(self, a):
        self.a = a

    def press(self, screen):
        if screen == "0":
            return self.a
        else:
            return f"{screen}{self.a}"


class MultiplyButton:
    def __init__(self, a):
        self.a = int(a)

    def press(self, screen):
        return str(int(screen) * self.a)

class DivideButton:
    def __init__(self, a):
        self.a = int(a)

    def press(self, screen):
        return str(int(screen) // self.a)


class ReplaceButton:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def press(self, screen):
        if screen == "0":
            return self.b
        else:
            return screen.replace(self.a, self.b)


class OctalButton:
    def press(self, screen):
        return str(oct(int(screen)))[2:]


class BackspaceButton:
    def press(self, screen):
        if len(screen) <= 1:
            return "0"
        else:
            return screen[:-1]
