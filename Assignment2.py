# Program Name: Assignment2.py
# Course: IT3883
# Student Name: Mario McIntosh
# Assignment Number: Assignment 2
# Due Date: 10/04/2026
# Purpose: This program reads student scores from an input file,
# calculates each student's final average, sorts the students from
# highest to lowest average, and displays the results.
# Resources Used: Course materials and Python documentation.

# Create an empty list to store the student information
students = []

# Open the input file
with open("Assignment2input.txt", "r") as file:
    # Read each line in the file
    for line in file:
        data = line.split()

        # Get the student's name
        name = data[0]

        # Convert the six scores to numbers
        scores = [float(score) for score in data[1:]]

        # Calculate the student's average
        average = sum(scores) / len(scores)

        # Store the student's name and average
        students.append((name, average))
# Sort the students by average from highest to lowest
students.sort(key=lambda student: student[1], reverse=True)

# Display each student's name and final average
for name, average in students:
    print(f"{name} {average:.2f}")
