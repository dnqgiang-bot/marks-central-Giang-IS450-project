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

    for name, record in records.items():
        marks = []

        for assignment in assignments:
            mark_text = str(record.get(assignment, "")).strip()
            if mark_text:
                marks.append(float(mark_text))

        if marks:
            average = statistics.mean(marks)
            print(f"\n{name}'s average marks: {average:.2f}")
        else:
            print(f"\nNo marks recorded for {name}.")

    print()