# 💯 Marks Central (Improved By Giang Do)
Marks Central is a simple student grading and analysis system developed using Python, that has the following functionalities:  
1. Entering the Grades of a student  
2. Removing a student from the system  
3. Calculating the average grades of students and overall class result 
4. Analyze assignment grades, including averages, minimums, and maximums
5. Entered data is stored in csv for later access.

## Original Project: 
- Upstream repository: https://github.com/saad2134/marks-central

## What the original did
1. Enter Marks: type student's name and their marks
2. Save data into json
3. Remove Student: delete a student by name
4. Calculate Average Marks: print each student's average.

## Improvements
1. Input Validation: Add validation messages for blank studeny't name and blank or nonnumeric marks to help prevent data-entry errors.

2. Add Assignment Names and Update Student Records: Prompt users to enter assignment names and save them as column headers in the CSV file. If a student’s name already exists, replace their previous marks record with the new entry.
- Why I changed: I chose CSV instead of JSON because CSV files are easier to view in spreadsheet programs. Saving assignment names as column headers also gives every student record the same structure, with a consistent column for each assignment

3. Adding:
-  Assignment Analysis: For each assignment, shows the average, minimum, maximum, and the number and percentage of students below that assignment's average
- Class Results: Add class-level analysis to the existing calculate_average() function. Prints each student's average, the class average, the number and percentage of passing and failing students (the pass mark is 60), and a message for any student with no marks recorded.
- Why I changed: Since student records are already saved in the CSV file, I focused on analyzing class and assignment performance instead of adding more fields, such as letter grades and ranks, to the file. Similar to Canvas, the program will show how many students, % scored below each assignment’s average. It will also display individual student averages, class average, and pass/fail results. These are analysis results, not student records, so they will be displayed by the program rather than saved to the CSV file.

## Installation
1. Download the project: on this repository's GitHub page, click the green Code button, then Download ZIP
2. Extract the ZIP
3. Open the terminal in the folder contains main.py
4. In terminal run: pip install python-dotenv

## How To Run
1. In terminal: python main.py
2. Create the admin account: enter a username and a password. The password is hidden while you type.
3. Log in with the credentials you just created.
4. Set up the assignments: type number of assignment and name for each
5. Type option number you want to run in the menu
- Enter Marks: enter a student's name, then a mark for each assignment. If you enter a name that already exists, that student's whole row is replaced.
- Remove Student: delete a student and their records by exact name.
- Calculate Avarage: shows per-student averages, the class average and pass/fail counts.
- Assignments Analysis: shows statistics for each assignment.
- Exit: stop the program
6. To start over with different assignments, delete students.csv
7. To reset the admin account, delete .env

## Tesing
### student.csv 
Student Name,Exam 1,Exam 2
peter,50.0,60.0
john,70.0,80.0
lily,40.0,50.0
bob,60.0,70.0

### Calculate average and class analysis output
peter's average marks: 55.00
john's average marks: 75.00
lily's average marks: 45.00
bob's average marks: 65.00

Class Results:
  Class Average: 60.00
  Failing Students: 2 (50.00%)
  Passing Students: 2 (50.00%)

### Assignments Analysis output
Exam 1:
  Average: 55.00
  Minimum: 40.00
  Maximum: 70.00
  Students below average: 2 (50.00%)

Exam 2:
  Average: 65.00
  Minimum: 50.00
  Maximum: 80.00
  Students below average: 2 (50.00%)

### Input Testing
- Blank student name: "Student name cannot be blank."
- Blank mark: "Mark cannot be blank."
- Non-numeric mark: "Please enter a number."
- Re-entering an existing student: the old records are reno duplicate
- Removing a student who doesn't exist: "Student not found."
- Option not in the menu: "Invalid choice! Try again."

## Known Limitations
- Non-integer assignment count crash if entering non nonnumeric for "How many assignments?"
- Class analysis crash is student dont have mark records
- Cannot replace single mark, to replace a student's mark, user need to re enter the whole record
- Cannot reset password, user need to 
- Assignments's name are fixed after set up, to reset delete student.csv
- Cannot reset passowrd, to reset the admin account, delete .env


## Descriptions of generative AI
- Chatgpt was used to draft this README.md 
- Claude was to to debug: When the program crashed or gave the wrong output, the error messages were prompt to AI and code into the chat to find the cause and get suggested fixes
- Chatgpt helped me update the code to save assignment names as CSV headers and to read and write student records for calculations.
