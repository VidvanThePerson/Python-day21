class Student:
    school = "High School"
    def __init__(self,grade,avg_marks,papers_done):
        self.grade = grade
        self.avg_marks = avg_marks
        self.papers_done = papers_done
Student_Details_1 = Student(10,75.0,201)
print("Hello! I am a student of Grade {}".format(Student_Details_1.grade))
print("My average marks are {}".format(Student_Details_1.avg_marks))
print("And I have taken {} papers this Grade!".format(Student_Details_1.papers_done))