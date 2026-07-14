Project Summary
This project is a Python Object-Oriented Programming assignment centered on a Student class. It demonstrates how to organize student data with classes and objects, then apply core Python data structures and methods to solve practical tasks.

What the project does
Defines a Student class with attributes:
name
email
grades (list of integers)
Implements key methods:
add_grade(grade) to append new grades
average_grade() to calculate a student’s average
display_info() to print student details
grades_tuple() to convert grades into an immutable tuple
Main features covered
Creates 3 student objects with different starting data
Adds 2 new grades to each student
Prints each student’s information and average score
Uses a dictionary for fast lookup by email (student_dict)
Uses a helper function to safely retrieve students with .get()
Uses a set to collect unique grades across all students
Demonstrates tuple immutability with try/except
Performs list operations:
removes last grade with .pop()
prints first and last grade
prints total number of grades with len()
Bonus features:
validates email format using regular expressions
counts how many grades are above 90
OOP concepts demonstrated
Encapsulation: student data and behavior are grouped in one class
Methods:
special method: __init__
instance methods: add_grade, average_grade, display_info, grades_tuple
Supports structured, reusable, and readable code design
Outcome
The script runs successfully and prints a full walkthrough of all required assignment tasks, including bonus validation and grade analysis.