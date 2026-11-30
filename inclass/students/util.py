from student import Student 
from course import Course 
from csv import reader

def read_file(filename): # NOTE: Using csv reader instead of base file read. May be better for windows?
    contents = []
    with open(filename, 'r') as f:
        for line in reader(f, delimiter=","):
            contents.append(line)
    return contents

# def read_file(filename):
#     contents = []
#     with open(filename, 'r') as f:
#         for line in f:
#             line = line.strip()
#             line = line.split(",")
#             contents.append(line)
#     return contents

def get_next_id(student_ids, student_id): 
    count = 0
    # TODO iterate through the student_ids, 
    # TODO check if the ids in the student_ids start with the student id 
    # TODO If it does, increment the count 
    return count

def get_students(contents):
    student_ids = []
    students = []
    for content in contents:
        first_name, last_name = content[1], content[2]
        student_id = (first_name[0] + last_name).lower()
        if student_id in student_ids:
            student_id += str(get_next_id(student_ids, student_id) + 1)
        student_ids.append(student_id)
        students.append(Student(first_name, last_name, student_id, content[3], content[4]))
    return students

def get_courses(students):
    courses = {}
    for student in students:
        course_name = student.get_course()
        # TODO Check if the course_name is in the courses dictionary
        # TODO If it isn't, create a new key-value pair in the courses dictionary
        # TODO The key should be the course_name and the value is a new "Course(course_name)"
    return courses

def get_best_performing_course(courses):
    temp_course_grade = 0.0
    temp_course = None
    for course in courses:
        if courses[course].get_average_grade() > temp_course_grade:
            temp_course_grade = courses[course].get_average_grade()
            temp_course = courses[course]
    return temp_course
