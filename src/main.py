from admin import setup_admin, admin_login
from data_handler import load_students, create_students_file, save_students
from student_operations import enter_marks, remove_student, calculate_average, assignments_analysis

#ask user for assignment names and return a list of assignment names
def get_assignment_names():
    numberOfAssignments = int(input("How many assignments? ").strip())
    assignments = []
    for i in range(numberOfAssignments):
        while True:
            name = input(f"Enter the name of assignment {i + 1}: ").strip()
            if name:
                assignments.append(name)
                break
            print("Assignment name cannot be blank. Please try again.")
    return assignments

def main():
    setup_admin()
    if not admin_login():
        return
    
    # Load the student records from the students.csv file
    assignments, students = load_students()

    # If the students.csv file does not exist or is empty
    # ask for assignment names and create the students.csv file with the assignment names as headers
    if assignments is None:
        print("\nNo assignment names found in students.csv.")
        assignments = get_assignment_names()
        create_students_file(assignments)
        students = {}
    else:
        print("\nUsing the assignment names saved in students.csv:")
        for assignment in assignments:
            print(f"- {assignment}")

    
    while True:
        print("1. Enter Marks")
        print("2. Remove Student")
        print("3. Class Analysis")
        print("4. Assignments Analysis")
        print("5. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            enter_marks(assignments, students)
        elif choice == "2":
            remove_student(assignments, students)
        elif choice == "3":
            calculate_average(assignments, students)
        elif choice == "4":
            assignments_analysis(assignments, students)
        elif choice == "5":
            print("Exiting...\n")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
