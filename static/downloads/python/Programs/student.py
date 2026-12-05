class Student:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name

    def display(self):
        print("Roll:", self.roll)
        print("Name:", self.name)

first = Student(101, "Asha")
second = Student(102, "Ravi")
first.display()
second.display()
