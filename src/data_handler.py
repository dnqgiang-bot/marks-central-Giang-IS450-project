import csv
from pathlib import Path

STUDENTS_FILE = Path("students.csv")

# Load the student records from the students.csv file and return a tuple of (assignments, records)
def load_students():
    # If the students.csv file does not exist
    # return None for assignments and an empty dictionary for records{}
    if not STUDENTS_FILE.exists():
        return None, {}

    # Open the students.csv file and read the data into a dictionary
    with STUDENTS_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        
        # Get the fieldnames (column headers) from the CSV file
        fieldnames = reader.fieldnames
        if not fieldnames:
            return None, {}
        
        # The first fieldname is "Student Name", and the rest are assignment names
        assignments = fieldnames[1:]
        if not assignments: 
            return None, {}

        records = {}

        for row in reader:
            name = row["Student Name"] # Get the student name from the "Student Name" column
            records[name] = row # Store the row data under the student name

    return assignments, records

# Create the students.csv file with the input assignment names as headers
def create_students_file(assignments):
    with STUDENTS_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Student Name", *assignments])
       
# Save the student records to the students.csv file 
def save_students(assignments, records):

    with STUDENTS_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Student Name", *assignments])

        for name, record in records.items():
            row = [name] # Start the row with the student name

            for assignment in assignments: # Append the marks for each assignment to the row
                row.append(record.get(assignment, ""))

            writer.writerow(row)
