class Counter:
    def __init__(self, label, value):
        self.label = label
        self.value = value
    def add(self, amount):
        self.value += amount
        return self.value
a = Counter("Первый", 19)
b = Counter("Второй", 16)
print(a.label, a.value)
print(b.label, b.value)
print(a.add(3), b.value)