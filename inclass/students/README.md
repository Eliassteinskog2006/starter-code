# Students and Courses revisited

Today, we are going to revisit the courses and students csv file from a few weeks ago. This time, instead of only reading the data into a dictionary, we will read the data into a dictionary containing Courses and Students. A Course contains the students that are taking that course, with each Student containing their first name, last name, course name, and the grade they got for that course. This is a continuation of the code we wrote in the "reading files" in class.

The main difference of this in class versus the reading files in class, is that we will use classes to store our Courses and Students. Some of these classes are implemented already, but we will have to finish the implementation for the classes. There are also utility functions to help us process the data and generate different students. Lastly, we have a main file that is only used to call our functions.

## Files

- `course.py`: The Course class with an additional function to help us convert a grade into its numeric equivalent
- `student.py`: The Student class
- `util.py`: Utility/Helper functions
- `main.py`: The main file we will run that will call functions in other files.

## Instructions

### util.py

- `get_next_id`: This function takes in a list of student ids and a specific student id to search for. Count how many times a student id starts with the same student id being searched for. Return how many times the student id appears in the list of student ids.
    - For example: `get_next_id(["jdoe", "jdoe1", "jdoe2"], "jdoe")` should return 3
- `get_courses`: This function takes in the list of students and generates the courses from there. Notice that the for loop is already written for you. As we iterate through the students, check if the `course_name` is already used as a key in the `courses` dictionary. If it is not, set the `courses[course_name]` to `Course(course_name)`. If the name is already in the dictionary, we call the `add_student` from the course and add in the given student into that course.

### course.py

- `add_student`: Take the student passed in as a parameter and append it into the `self.students`
- `get_students_by_grade`: Iterate through the `self.students`, find the students that have the same course grade by checking their `course_grade`. If the `course_grade` of each student is the same as the `grade` passed into the function, append that student into the list `students`. This list is returned at the end.

### student.py

- `get_email`: Take the student id from `self.student_id` and concatenate that with `@dons.usfca.edu`. Return this string.

## Running/Expected Output

Once you've completed all of the functions, try running `python3 main.py`, you should get:

```bash
$ python3 main.py

CS110
Enrolled: 113
Average Grade: 3.1575221238938047 
[[fbuchanan] Floyd Buchanan, [mallen] Myrtle Allen, [jzimmerman] Jane Zimmerman, [chall] Curtis Hall, [fglover] Fannie Glover, [atorres] Adeline Torres, [ledwards] Lee Edwards, [avega] Angel Vega, [hterry] Hulda Terry, [chamilton] Cecilia Hamilton, [mmorris] Mollie Morris, [gstone] Genevieve Stone, [pchambers] Polly Chambers, [rclarke] Ryan Clarke, [jhowell] Jonathan Howell, [tramos] Teresa Ramos, [rtodd] Roger Todd, [falexander] Fannie Alexander, [owest] Olive West, [ocortez] Olive Cortez, [clee2] Chase Lee, [asims] Alta Sims, [rchristensen] Roger Christensen, [lbaldwin] Lester Baldwin, [kowens] Katharine Owens, [ebarker] Eula Barker, [rsimmons] Rhoda Simmons, [aallen] Ann Allen, [mwilson] Mike Wilson, [celliott] Christopher Elliott, [aolson] Addie Olson, [lhiggins] Lillian Higgins, [bstone] Blanche Stone]
```

