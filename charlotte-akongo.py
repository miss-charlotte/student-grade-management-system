# dictionary to store student data
students = {}

# function to assign a grade based on average score
def assign_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    elif average >= 50:
        return 'E'    
    else:
        return 'F'

# function to add a new student
def add_student():
    name = input("Enter the student's name: ")
    scores = {}
    for subject in ['Math', 'Science', 'English']:
        score = float(input(f"Enter {subject} score: "))
        scores[subject] = score

    # to calculate the average score
    average = sum(scores.values()) / len(scores)

    grade = assign_grade(average)
    students[name] = {
        'Scores': scores,
        'Average': average,
        'Grade': grade
    }

# function to display all student data
def display_students():
    if not students:
        print("No student data available.\n")
        return
    for name, data in students.items():
        print(f"Name: {name}")
        print(f"Scores (Math, Science, English): {data['Scores']}")
        print(f"Average Score: {data['Average']:.2f}")
        print(f"Grade: {data['Grade']}\n")

# menu-driven interface
def menu():
    while True:
        print("=== Student Grade Management System ===")
        print("1. Add a new student")
        print("2. Display all students")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            print("You are exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.\n")

# initialize the program
menu()
