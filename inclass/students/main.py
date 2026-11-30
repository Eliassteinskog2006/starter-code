from util import read_file, get_students, get_courses, get_best_performing_course

if __name__ == "__main__":
    contents = read_file("courses.csv")
    students = get_students(contents)
    courses = get_courses(students)
    best_course = get_best_performing_course(courses)
    print(best_course)
    print(best_course.get_students_by_grade("A"))


    

