# Student_Course_Registration_System
# Sam Franchini
# HP Ubuntu 
# August 26, 2025

"""
Purpose: 

This Python program is to simulate a student course registration
system that allows administrators to manage courses and students to register for
or drop classes. The system includes user authentication, course management
with capacity limits, and generates reports for both administrators and students.

This project demonstrates the use of key programming concepts such as classes,
functions, exception handling, input validation, and object-oriented principles
like encapsulation and inheritance, while ensuring a user-friendly and secure 
registration process. 
"""

# Define users using a dictionary for structured storage.
# Each user has a unique ID (key) and details stored as a nested dictionary
users = {
    "admin": {
        "password": "password",  # Hardcoded password for simplicity
        "role": "admin"          # Role used to determine access level
        },
    "student1": {
        "password": "pass123",   
        "role": "student"
        },
    "student2": {
        "password": "mypassword",
        "role": "student"
        }
}

# Entry point for all users. Only allows 3 attempts to prevent brute-force access.
def login():
    print("Welcome to the Student Course Registration System")

    for attempt in range(3):  # Limit login attempts
        user_id = input("Enter your ID: ").strip()
        password = input("Enter your password: ").strip()
        
        # Check if user exists and passwords match
        if user_id in users and users[user_id]["password"] == password:
            print(f"\nLogin successful. You are logged in as {users[user_id]['role'].upper()}\n")
            return users[user_id]["role"], user_id  # Return role and ID to user
        else: 
            print("Invalid ID or password. Try again") 
    
    # Exits the system after too many failed attempts
    print("\nToo many failed attempts. Exiting.")
    exit()

#Define a Course class to encapsulate all information related to the course.
class Course():
    def __init__(self, course_id, title, credits, description, capacity,):  # Initialize course attributes
        self.course_id = course_id
        self.title = title
        self.credits = credits
        self.description = description
        self.capacity = capacity
        self.enrolled_students = [] # List of student ID's

    def is_full(self):
        return len(self.enrolled_students) >= self.capacity  # Method to check if course has reached capacity
    def __str__(self):
        # Override string method to print the course details nicely
        status = "Full" if self.is_full() else "Open" 
        return f"{self.course_id}: {self.title} ({status}) - {self.credits} credits\n{self.description}\n Capacity: {self.capacity}, Enrolled: {len(self.enrolled_students)}"
    
# A global dictionary to store all available courses.
# Keys will be course IDs and values will be Course objects.
courses = {}

# Add a course and allow exiting throughout course addition.
# Admin-only function
def add_course():
    course_id = input("\nEnter the course ID (Type exit to cancel.): ").strip().lower()
    if course_id.lower() == "exit":
        return
    if course_id in courses:
        print(f"\n{course_id} already exists.")
        return
    
    title = input("Enter the course title (or exit): ")
    if title.lower() == "exit":
        return
    
    credit_input = input("Enter the number of credits (or exit): ")
    if credit_input.lower() == "exit":
        return
    try:
        credits = int(credit_input)  # Validate that input is an integer.
    except ValueError:
        print("\nCredits must be a valid number.")
        return

    description = input("Enter the course description (or exit): ")
    if description.lower() == "exit":
        return
    
    capacity_input = input("Enter the capacity of students allowed (or exit): ")
    if capacity_input.lower() == "exit":
        return
    try:
        capacity = int(capacity_input)
    except ValueError:
        print("\nCapacity must be a valid number.")
        return
    
    # Adds course to dictionary.
    courses[course_id] = Course(course_id, title, credits, description, capacity)
    print(f"\nCourse {course_id} added successfully.")

# Admin-only and allows admin to delete a course by ID
def remove_course():
    course_id_input = input("\nEnter the course ID or exit to cancel: ")
    if course_id_input.lower() == "exit":
        return
    
    course_id = course_id_input.lower()

    if course_id in courses:
        del courses[course_id]
        print(f"\n{course_id} removed successfully.")

# Modify an existing course's information 
def update_course():
    course_id_input = input("\nEnter the course ID to update or exit to cancel: ").strip()
    if course_id_input.lower() == "exit":
        return
    
    course_id = course_id_input.lower()  # Normalize lowercase due to case sensativity in dictionary search.
    
    if course_id not in courses:
        print(f"\n{course_id} does not exist.")
        return
    
    course = courses[course_id]
    print("Leave blank to keep current information.")
    title =input(f"Title ({course.title}): ") or course.title
    description = input(f"Description ({course.description}): ") or course.description
    
    # Optional credit update
    credits_input = input(f"Credits ({course.credits}): ")
    if credits_input:
        try:
            credits = int(credits_input)
        except ValueError:
            print("Credits must be a valid number.")
            return
    else:
        credits = course.credits
    
    # Optional capacity update
    capacity_input = input(f"Capacity ({course.capacity}): ")
    if capacity_input:
        try:
            capacity = int(capacity_input)
        except ValueError:
            print("Capacity must be a valid number.")
            return
    else:
        capacity = course.capacity

    # Update the course object
    course.title = title
    course.description = description
    course.credits = int(credits) if credits else course.credits
    course.capacity = int(capacity) if capacity else course.capacity

    print("\nCourse updated.")

# Search for a Course 
def search_course(): 
    keyword_input= input("\nSearch by course ID or title keyword. Exit to cancel: ")
    if keyword_input.lower() == "exit":
        return
    keyword = keyword_input.lower()
    found = False

    for course in courses.values():
        if keyword in course.course_id.lower() or keyword in course.title.lower():
            print(course)
            found = True

    if not found: 
        print("\nNo matching courses.")

# Admin main menu. 
def admin_menu():
    while True:
        print("\n-----Admin Course Management-----")
        print("1. Add a course")
        print("2. Update a course")
        print("3. Remove a course")
        print("4. Search a course")
        print("5. List all courses")
        print("0. Return to Main Menu")

        choice = input("\nPlease select an option: ")

        if choice == "1":
            add_course()
        elif choice == "2":
            update_course()
        elif choice =="3":
            remove_course()
        elif choice == "4":
            search_course()
        elif choice == "5":
            if not courses:
                print("\nNo courses available.")
            else:
                for course in courses.values():
                    print(f"\n{course}") 
                
        elif choice == "0":
            break
        else:
            print("\nInvalid selection. Please try again.")

# Define a Student and encapsulate information related to students. 
class Student:
    def __init__(self, student_id):
        self.student_id = student_id  # Initialize a student with their ID.
        self.registered_courses = []  # List of courses the student is currently enrolled in.

    def __str__(self): 
        # Custom string representation when printing a student.
        # If no courses are registered, display a message.
        if not self.registered_courses:
            return f"{self.student_id} is not in any registered courses." 
        
        # Otherwise, list the registered courses.
        return f"{self.student_id} is registered in: "+", ".join(self.registered_courses)
    
# Storage of all students, Key is student ID and value is a Student object.
students = {
    "student1": Student("student1"),
    "student2": Student("student2")
}

# Allow a student to register for a course.
# Student inputs the course they want to register for.
def register_for_course(student_id):
    course_id_input = input("\nEnter the course ID to register or exit to cancel: ").strip()
    if course_id_input.lower() == "exit":  # Allow exiting at any point.
        return
    
    course_id = course_id_input.lower()

    if course_id not in courses:   # Check if the course exists.
        print(f"\n{course_id} does not exist.")
        return

    course = courses[course_id]
    student = students[student_id] 
    
    # Check if a student is already enrolled.
    if course_id in student.registered_courses:
        print("\nYou are already registered for this course.")
        return
    
    # Check if the course is full.
    if course.is_full():
        print("\nCourse is full.") 
        return 

    # Register student
    course.enrolled_students.append(student_id)
    student.registered_courses.append(course_id)
    print("\nRegistration successful")

# Allow a student to drop a course they are enrolled in.
def drop_a_course(student_id):
    course_id_input = input("\nEnter the course ID to drop or exit to cancel: ").strip()
    if course_id_input.lower() == "exit":
        return
    
    course_id = course_id_input.lower()

    if course_id not in courses:
        print("\nCourse does not exist.")
        return
    
    course = courses[course_id]
    student = students[student_id]
    
    # Verify enrollment
    if course_id not in student.registered_courses:
        print("\nYou are not enrolled in this course.")
        return
    
    # Remove student from course and course from student. 
    student.registered_courses.remove(course_id)
    try:
        course.enrolled_students.remove(student_id)
    
    # Catch potential error if student isnt found in course list.
    except ValueError:   
        print("\nError: Student not found in course enrollment.")
        return
    print("\nSuccessfully dropped the course.")

# Student Main Menu 
def student_menu(student_id): 
    while True:
        print("\n-----Student Menu-----")
        print("1. Add a course")      # Register
        print("2. Drop a course")     # Unregister
        print("3. View my courses")   # Show their own courses
        print("4. View all courses")  # See Catalog of courses
        print("0. Exit")              # Back to login

        choice = input("\nPlease choose an option: ").strip()

        if choice == "1":
            register_for_course(student_id)
        elif choice == "2":
            drop_a_course(student_id)
        elif choice == "3":
            print(students[student_id])  # Print a student's registered courses.
        elif choice == "4":
            for course in courses.values():  # Print all available courses and their status
                print(course)
        elif choice == "0":
            break
        else:
            print("\nInvalid option.")

# Allow both roles to access reporting features but have different privileges.
def reports_menu(role, user_id):
    while True: 
        print("\n-----Reports Menu-----")
        if role == "admin":  # Admin access only
            print("1. List all students in a course.")
            print("2. List courses a student is registered in.")
            print("3. View all student IDs and passwords.")
        if role == "student":  # Student specific report
            print("4. View my registered courses.")
        
        # Shared access for Admin and Students
        print("5. View all courses.")
        print("0. Back")
        
        choice = input("\nChoose option: ").strip()

          # Admin options
        if role == "admin" and choice == "1":
            course_id = input("\nEnter the course ID: ").strip().lower()
            if course_id in courses:
                enrolled = courses[course_id].enrolled_students
                print(f"\nStudents in {course_id}: {', '.join(enrolled) if enrolled else 'None'}")
            else:
                print("Course not available.")
        elif role == "admin" and choice == "2":
            sid = input("\nEnter the student's ID: ").strip()
            if sid in students:
                print(f"Courses for {sid}: {', '.join(students[sid].registered_courses) or 'None'}")
            else:
                print("Student not found.")
        elif role == "admin" and choice == "3":
            print("\nAll student accounts: ")
            for uid, info in users.items():
                if info["role"] == "student":
                    print(f"ID: {uid}, Password: {info['password']}")
        
        # Student-only option
        elif role == "student" and choice == "4":
            print(students[user_id])

        # Shared option
        elif choice == "5":
            if not courses:
                print("\nNo courses available.")
            else:
                print("\nAvailable Courses:")
            for course in courses.values(): 
                print(course)

        # Exit option (now accessible to both roles)
        elif choice == "0":
            break

        else:
            print("\nInvalid option.")

# Main menu for the entire program
# This should tie in the login, menus, and everything all in one place
# Based on role send them directly to their coordinating menus. 

def main_menu():
    while True:
        role, user_id = login()

        while True:
            print(f"\n-----Main Menu-----")
            if role == "admin":
                print("1. Course Management")  # Add, update, delete, search for a course
                print("2. Reports")            # Admin specific reports
                print("3. Logout")
                print("0. Exit")

                choice = input("\nChoose an option: ").strip()

                if choice == "1":
                    admin_menu()
                elif choice == "2":
                    reports_menu(role, user_id)
                elif choice == "3":
                    print("\nLogging out.")
                    break
                elif choice == "0":
                    exit()
                else:
                    print("\nInvalid option.")

            elif role == "student":
                print("1. Course Registration")  # Goes to student menu
                print("2. Reports")              # Student specific reports
                print("3. Logout")
                print("0. Exit")

                choice = input("\nChoose your option: ").strip()

                if choice == "1":
                    student_menu(user_id)
                elif choice == "2":
                    reports_menu(role,user_id)
                elif choice == "3":
                    print("\nLogging out.")
                    break
                elif choice == "0":
                    exit()
                else:
                    print("\nInvalid option.")

# This ensures the program starts by running main_menu() when the file is run directly
if __name__ == "__main__":
    main_menu()
