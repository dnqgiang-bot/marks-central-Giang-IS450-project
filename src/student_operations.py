import statistics
from data_handler import save_students

def enter_marks(assignments, records):
    name = input("\nEnter student name: ").strip()

    while not name:
        print("Student name cannot be blank.")
        name = input("Enter student name: ").strip()
    
    # store student name input in record{} -> record = {"Student Name": Giang}
    record = {"Student Name": name}

    for assignment in assignments:
        while True:
            mark_text = input(f"Enter mark for {assignment}: ").strip()

            if not mark_text:
                print("Mark cannot be blank.")
                continue

            try:
                # store the mark input in record{} -> record = {"Student Name": Giang, "Quiz 1": 90}
                record[assignment] = float(mark_text)
                break
            except ValueError:
                print("Please enter a number.")

    # An existing name replaces that student's previous row.
    records[name] = record # -> records = {"Giang": {"Student Name": "Giang", "Quiz 1": 90}
    save_students(assignments, records)

    print(f"Marks saved for {name}.\n")


def remove_student(assignments, records):
    name = input("\nEnter student name to remove: ").strip()

    if name in records:
        del records[name]
        save_students(assignments, records)
        print(f"\n{name} has been removed.\n")
    else:
        print("\nStudent not found.\n")

def calculate_average(assignments, records):
    if not records:
        print("\nNo students in the file.\n")
        return
    
    student_averages = []
    
    for name, record in records.items():
        marks = []

        for assignment in assignments:
            mark_text = str(record.get(assignment, "")).strip()
            if mark_text:
                marks.append(float(mark_text))

        if marks:
            average = statistics.mean(marks)
            student_averages.append(average)
            print(f"\n{name}'s average marks: {average:.2f}")
        else:
            print(f"\nNo marks recorded for {name}.")
            
    class_average = statistics.mean(student_averages)
    total = len(student_averages)
    
    failing_students_count = 0
    passing_students_count = 0
        
    for average in student_averages:
        if average < 60:
            failing_students_count += 1
        else:
            passing_students_count += 1
        
    fail_percentage = (failing_students_count / total * 100)
    pass_percentage = (passing_students_count / total * 100)
        
    print("\nClass Results:")
    print(f"  Class Average: {class_average:.2f}")
    print(f"  Failing Students: {failing_students_count} ({fail_percentage:.2f}%)")
    print(f"  Passing Students: {passing_students_count} ({pass_percentage:.2f}%)\n")
         

def assignments_analysis(assignments, records):
    if not records:
        print("\nNo students in the file.\n")
        return

    print("\nAssignment Analysis:")
    
    for assignment in assignments:
        assignment_marks = []
        for record in records.values():
            mark_text = str(record.get(assignment, "")).strip()
            if mark_text:
                assignment_marks.append(float(mark_text))
            
        if not assignment_marks:
            print(f"\n{assignment}: No marks recorded.")
            continue

        assignment_average = statistics.mean(assignment_marks)
        
        below_average_count = 0
        for mark in assignment_marks:
            if mark < assignment_average:
                below_average_count += 1
        
        below_average_percentage = (below_average_count / len(assignment_marks) * 100)
            
        print(f"\n{assignment}:")
        print(f"  Average: {assignment_average:.2f}")
        print(f"  Minimum: {min(assignment_marks):.2f}")
        print(f"  Maximum: {max(assignment_marks):.2f}")
        print(f"  Students below average: {below_average_count} ({below_average_percentage:.2f}%)")

    print()