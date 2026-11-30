def convert_grade(grade):    
    if grade == "A":
        return 4.0
    elif grade == "A-":
        return 3.7
    elif grade == "B+":
        return 3.3
    elif grade == "B":
        return 3.0
    elif grade == "B-":
        return 2.7
    elif grade == "C+":
        return 2.3
    elif grade == "C":
        return 2.0
    elif grade == "C-":
        return 1.7
    elif grade == "D+":
        return 1.3 
    elif grade == "D":
        return 1.0
    elif grade == "D-":
        return 0.7
    else:
        return 0.0

class Course:
    def __init__(self, name):
        self.name = name 
        self.students = []

    def get_name(self):
        return self.name 

    def add_student(self, student):
        # TODO Take the given student passed into the function and append it into the self.students
        pass

    def __repr__(self):
        return f"{self.name}\nEnrolled: {len(self.students)}\nAverage Grade: {self.get_average_grade()}"

    def get_students(self):
        return self.students 

    def get_average_grade(self):
        grades = []
        for student in self.students:
            grades.append(convert_grade(student.get_grade()))
        total = 0.0
        for grade in grades:
            total += grade 
        total /= len(grades)
        return total

    def get_students_by_grade(self, grade):
        students = []
        # TODO Implement me: iterate through the self.students, find the students that have the same grade as the one passed into the parameter, add those students into the list
        return students


