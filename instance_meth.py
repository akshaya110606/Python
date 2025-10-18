class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print('HI', self.name)
        print('Your Marks are', self.marks)

    def grade(self):
        if self.marks >= 60:
            print('You got First grade')
        elif self.marks >= 50:
            print('You got Second grade')
        elif self.marks >= 35:
            print('You got Third grade')
        else:
            print('You are Failed')


n = int(input('Enter number of students: '))
for i in range(n):
    name = input('Enter Name: ')
    marks = int(input('Enter Marks: '))
    s = Student(name, marks)
    s.display()
    s.grade()
    print()
