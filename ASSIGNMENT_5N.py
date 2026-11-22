
# Program Name: ASSIGNMENT_5.py
# Course: IT3883
# Student Name: Mario McIntosh
# Assignment Number: 5
# Due Date: 11/22/2026
# Purpose: This program creates a SQLite database to store
# temperature readings for each day of the week. It reads
# temperatures from a text file, inserts the data into a
# database table, and calculates the average temperatures
# for Sunday and Thursday.
# Resources Used: Python documentation, sqlite3

import sqlite3

# Step 1: Create and connect to the SQLite database
connection = sqlite3.connect("temperatures.db")
cursor = connection.cursor()

# Step 2: Create a table to store temperature readings
cursor.execute("""
CREATE TABLE IF NOT EXISTS Temperatures (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Day_Of_Week TEXT,
    Temperature_Value REAL
)
""")

# Clear existing records to avoid duplicates
cursor.execute("DELETE FROM Temperatures")

# Step 3: Read the temperature data from the input file
with open("temperatures.txt", "r") as file:
    for line in file:
        if line.strip():
            day, temperature = line.split()

            # Insert each temperature into the database
            cursor.execute("""
            INSERT INTO Temperatures
            (Day_Of_Week, Temperature_Value)
            VALUES (?, ?)
            """, (day, float(temperature)))

# Save the changes to the database
connection.commit()

# Step 4: Calculate the average temperature for Sunday
cursor.execute("""
SELECT AVG(Temperature_Value)
FROM Temperatures
WHERE Day_Of_Week = 'Sunday'
""")

sunday_average = cursor.fetchone()[0]

# Calculate the average temperature for Thursday
cursor.execute("""
SELECT AVG(Temperature_Value)
FROM Temperatures
WHERE Day_Of_Week = 'Thursday'
""")

thursday_average = cursor.fetchone()[0]

# Step 5: Print the results to the console
print("Assignment 5 - Average Temperatures")
print("-----------------------------------")
print(f"Sunday Average: {sunday_average:.2f}")
print(f"Thursday Average: {thursday_average:.2f}")

# Step 6: Close the database connection
connection.close()
