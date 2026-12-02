class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        return "Общее действие"

class Teacher(Employee):
    def __init__(self, name, subject):
       super().__init__(name)
       self.subject = subject

    def work(self):
        return "Объясняет тему"

class Cook(Employee):
    def work(self):
        return "Готовит обед"
first = Teacher("Анна 3", "Python")
second = Cook("Иван 3")
print(first.name, first.work())
print(second.name, second.work())
