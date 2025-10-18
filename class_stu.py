class Student:
    "Class Demo on student Class"
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
        
    def talk(self):
        print("Hello I am:",self.name)
        print("My age is:",self.age)
        print("My marks are:",self.marks)
s=Student('Harini',18,82)
s.talk()
