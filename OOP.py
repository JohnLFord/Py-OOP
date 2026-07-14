import re

class Student:

    # __init__ is a special method that creates each Student object and
    # sets its name, email, and grades as attributes.

    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    # add_grade is an instance method that updates one student's grade list,
    # so a list is used because the collection of grades can change over time.

    def add_grade(self, grade):
        self.grades.append(grade)

    # average_grade is an instance method that uses the grade list 
    # to calculate and return the student's average score.

    def average_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0
    
    # display_info is an instance method that prints one student's stored data.
   
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        
    # grades_tuple is an instance method that converts one student's grades
    # into a tuple so the values cannot be changed.
   
    def grades_tuple(self):
        return tuple(self.grades)

# get_student_by_email uses a dictionary for fast email lookup.

def get_student_by_email(email, student_dict):
    return student_dict.get(email)

# add_grades_to_student uses a name-based dictionary so one specific
# student grades can be updated.

def add_grades_to_student(name, grades, students_by_name):
    student = students_by_name.get(name)
    if student:
        for grade in grades:
            student.add_grade(grade)

# validate_email uses a regex to check whether the email format is
# correct.

def validate_email(email):
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return re.match(pattern, email) is not None


def main():
    # Create the three Student objects.
    student1 = Student("Alice", "alice@example.com", [91, 85, 88])
    student2 = Student("Bob", "bob@example.com", [78, 82, 90])
    student3 = Student("Cara", "cara@example.com", [95, 92, 89])

    # Store the students in a list so they can be processed together.
    students = [student1, student2, student3]

    # Build an email dictionary for quick lookup.
    student_dict = {student.email: student for student in students}

    # Build a name dictionary for individual updates.
    students_by_name = {
        "Alice": student1,
        "Bob": student2,
        "Cara": student3,
    }

    # Add two grades to each student.
    add_grades_to_student("Alice", [92, 88], students_by_name)
    add_grades_to_student("Bob", [96, 84], students_by_name)
    add_grades_to_student("Cara", [97, 87], students_by_name)

    # Display each student's information and average grade.
    for student in students:
        student.display_info()
        print(f"Average grade: {student.average_grade():.2f}")

    # Use a set to collect unique grades.
    unique_grades = {grade for student in students for grade in student.grades}
    print(f"Unique grades: {unique_grades}")

    # Convert grades to tuples and test immutability.
    for student in students:
        grades_tuple = student.grades_tuple()
        print(f"{student.name}'s grades as tuple: {grades_tuple}")
        try:
            grades_tuple[0] = 100
        except TypeError:
            print(f"{student.name}'s grades tuple is immutable.")

    # Use pop, indexing, and len on each grade list.
    for student in students:
        if student.grades:
            removed_grade = student.grades.pop()
            print(f"Removed last grade {removed_grade} from {student.name}.")
            print(f"First grade: {student.grades[0]}")
            print(f"Last grade: {student.grades[-1]}")
            print(f"Number of grades: {len(student.grades)}")

    # Validate each email address with a regex.
    for student in students:
        if validate_email(student.email):
            print(f"{student.email} is valid.")
        else:
            print(f"{student.email} is invalid.")

    # Count grades above 90.
    count_above_90 = 0
    for student in students:
        for grade in student.grades:
            if grade > 90:
                count_above_90 += 1

    print(f"Number of grades above 90: {count_above_90}")


if __name__ == "__main__":
    main()