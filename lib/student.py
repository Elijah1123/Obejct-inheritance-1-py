from user import User
from student import Student
from teacher import Teacher
class User:
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.knowledge = []

    def learn(self, lesson):
        self.knowledge(lesson)   

    teacher = Teacher("John", "Doe")
    student = Student("Jane", "Smith")

    lesson = teacher.teach()
    print(lesson)

    student.learn(lesson)
    print(student.knowledge)  