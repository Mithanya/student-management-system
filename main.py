# STUDENT MANAGEMENT SYSTEM

import os

# File to store student data
FILE_NAME = "students.txt"

# ------------------- HELPER FUNCTIONS -------------------

def load_students():
    """Load student records from file into a list"""
    students = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                # Each line format: ID,Name,Age,Department
                parts = line.strip().split(",")
                if len(parts) == 4:
                    student = {
                        "id": parts[0],
                        "name": parts[1],
                        "age": parts[2],
                        "department": parts[3]
                    }
                    students.append(student)
    return students

def save_students(students):
    """Save list of students to file"""
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(f"{student['id']},{student['name']},{student['age']},{student['department']}\n")

def display_student(student):
    """Display a single student record in formatted table style"""
    print(f"ID: {student['id']:<8} | Name: {student['name']:<20} | Age: {student['age']:<3} | Department: {student['department']}")

# ------------------- CORE OPERATIONS -------------------

def add_student(students):
    """Add a new student to the system"""
    print("\n[ADD STUDENT]")
    
    # Get student ID
    student_id = input("Enter Student ID: ").strip()
    
    # Check for duplicate ID
    for student in students:
        if student["id"] == student_id:
            print("Error: Student with this ID already exists.")
            return students
    
    # Get student name
    name = input("Enter Name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return students
    
    # Get and validate age
    try:
        age = int(input("Enter Age: "))
        if age <= 0 or age > 120:
            print("Error: Age must be between 1 and 120.")
            return students
    except ValueError:
        print("Error: Age must be a valid number.")
        return students
    
    # Get department
    department = input("Enter Department: ").strip()
    if not department:
        print("Error: Department cannot be empty.")
        return students
    
    # Create student record
    new_student = {
        "id": student_id,
        "name": name,
        "age": str(age),
        "department": department
    }
    
    students.append(new_student)
    save_students(students)
    print("Success: Student added successfully.")
    return students

def search_student(students):
    """Search student by ID or Name"""
    if not students:
        print("\n[SEARCH] No students in the system.")
        return
    
    print("\n[SEARCH STUDENT]")
    print("1. Search by ID")
    print("2. Search by Name")
    choice = input("Enter choice: ").strip()
    
    found_students = []
    
    if choice == "1":
        search_id = input("Enter Student ID: ").strip()
        for student in students:
            if student["id"] == search_id:
                found_students.append(student)
    elif choice == "2":
        search_name = input("Enter Student Name: ").strip().lower()
        for student in students:
            if student["name"].lower() == search_name:
                found_students.append(student)
    else:
        print("Error: Invalid choice.")
        return
    
    if found_students:
        print(f"\nSearch Results: {len(found_students)} record(s) found.")
        print("-" * 80)
        for student in found_students:
            display_student(student)
        print("-" * 80)
    else:
        print("Error: No student found matching the criteria.")

def delete_student(students):
    """Delete a student record by ID"""
    if not students:
        print("\n[DELETE] No students in the system.")
        return students
    
    print("\n[DELETE STUDENT]")
    student_id = input("Enter Student ID to delete: ").strip()
    
    # Find and remove student
    for index, student in enumerate(students):
        if student["id"] == student_id:
            print("\nStudent record found:")
            display_student(student)
            confirm = input("\nConfirm deletion? (yes/no): ").strip().lower()
            if confirm == "yes":
                students.pop(index)
                save_students(students)
                print("Success: Student record deleted successfully.")
            else:
                print("Operation cancelled.")
            return students
    
    print("Error: Student ID not found.")
    return students

def view_all_students(students):
    """Display all student records"""
    if not students:
        print("\n[VIEW ALL] No students in the system.")
    else:
        print("\n" + "="*90)
        print(f"STUDENT MANAGEMENT SYSTEM - TOTAL RECORDS: {len(students)}")
        print("="*90)
        for student in students:
            display_student(student)
        print("="*90)

def display_menu():
    """Display main menu options"""
    print("\n" + "="*50)
    print("STUDENT MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. View All Students")
    print("5. Exit")
    print("="*50)

# ------------------- MAIN PROGRAM -------------------

def main():
    """Main program controller"""
    # Load existing data
    students = load_students()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            students = add_student(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            students = delete_student(students)
        elif choice == "4":
            view_all_students(students)
        elif choice == "5":
            print("\nExiting Student Management System. Goodbye.")
            break
        else:
            print("Error: Invalid choice. Please enter a number between 1 and 5.")
        
        # Pause for user to see output
        input("\nPress Enter to continue...")

# ------------------- PROGRAM ENTRY POINT -------------------
if __name__ == "__main__":
    main()    