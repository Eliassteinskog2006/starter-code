from course import Course 

class Student:
    def __init__(self, first_name, last_name, student_id, course, course_grade):
        self.first_name = first_name 
        self.last_name = last_name 
        self.student_id = student_id
        self.course = course 
        self.course_grade = course_grade 
        
    def get_email(self):
        # TODO add the student id to "@dons.usfca.edu", return this string
        return ""

    def get_grade(self):
        return self.course_grade

    def get_course(self):
        return self.course

    def __repr__(self):
        return f"[{self.student_id}] {self.first_name} {self.last_name}"



