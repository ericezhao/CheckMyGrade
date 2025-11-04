"""
CheckMyGrade Application Manager
Handles CSV operations, sorting, searching, statistics, reporting, and terminal UI
"""

import csv
import time
import os
import sys
from linked_list import LinkedList
from student import Student
from course import Course
from professor import Professor
from grades import Grades
from login_user import LoginUser


class CheckMyGradeApp:
    
    def __init__(self):
        self.students = LinkedList()
        self.courses = LinkedList()
        self.professors = LinkedList()
        self.login_users = LinkedList()
        
        # CSV file paths
        self.students_file = 'students.csv'
        self.courses_file = 'courses.csv'
        self.professors_file = 'professors.csv'
        self.login_file = 'login.csv'
        
        # Current user for UI
        self.current_user = None
        
        # Load data from CSV files on initialization
        self.load_all_data()
    
    # ==================== CSV Operations ====================
    
    def load_students(self):
        try:
            with open(self.students_file, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row:  # Skip empty rows
                        # Get password from login_users if available
                        email = row.get('Email_address', '')
                        password = ''
                        login_user = self.login_users.find(email, 'email_id')
                        if login_user:
                            password = login_user.password
                        student = Student.from_dict(row, password=password)
                        self.students.append(student)
        except FileNotFoundError:
            print(f"Students CSV file not found. Creating new file.")
            self.save_students()
        except Exception as e:
            print(f"Error loading students: {e}")
    
    def save_students(self):
        try:
            with open(self.students_file, 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['Email_address', 'First_name', 'Last_name', 'Course.id', 'grades', 'Marks']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                if self.students.head:
                    for student in self.students:
                        writer.writerow(student.to_dict())
        except Exception as e:
            print(f"Error saving students: {e}")
    
    def load_courses(self):
        try:
            with open(self.courses_file, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row:  # Skip empty rows
                        course = Course.from_dict(row)
                        self.courses.append(course)
        except FileNotFoundError:
            print(f"Courses CSV file not found. Creating new file.")
            self.save_courses()
        except Exception as e:
            print(f"Error loading courses: {e}")
    
    def save_courses(self):
        try:
            with open(self.courses_file, 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['Course_id', 'Course_name', 'Description', 'Credits']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                if self.courses.head:
                    for course in self.courses:
                        writer.writerow(course.to_dict())
        except Exception as e:
            print(f"Error saving courses: {e}")
    
    def load_professors(self):
        try:
            with open(self.professors_file, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row:  # Skip empty rows
                        # Get password from login_users if available
                        email = row.get('Professor_id', '')
                        password = ''
                        login_user = self.login_users.find(email, 'email_id')
                        if login_user:
                            password = login_user.password
                        professor = Professor.from_dict(row, password=password)
                        self.professors.append(professor)
        except FileNotFoundError:
            print(f"Professors CSV file not found. Creating new file.")
            self.save_professors()
        except Exception as e:
            print(f"Error loading professors: {e}")
    
    def save_professors(self):
        try:
            with open(self.professors_file, 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['Professor_id', 'Professor Name', 'Rank', 'Course.id']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                if self.professors.head:
                    for professor in self.professors:
                        writer.writerow(professor.to_dict())
        except Exception as e:
            print(f"Error saving professors: {e}")
    
    def load_login_users(self):
        try:
            with open(self.login_file, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row:  # Skip empty rows
                        login_user = LoginUser.from_dict(row)
                        self.login_users.append(login_user)
        except FileNotFoundError:
            print(f"Login CSV file not found. Creating new file.")
            self.save_login_users()
        except Exception as e:
            print(f"Error loading login users: {e}")
    
    def save_login_users(self):
        try:
            with open(self.login_file, 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['User_id', 'Password', 'Role']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                if self.login_users.head:
                    for login_user in self.login_users:
                        writer.writerow(login_user.to_dict())
        except Exception as e:
            print(f"Error saving login users: {e}")
    
    def load_all_data(self):
        self.load_login_users()
        self.load_students()
        self.load_courses()
        self.load_professors()
    
    def save_all_data(self):
        self.save_students()
        self.save_courses()
        self.save_professors()
        self.save_login_users()
    
    
    # ==================== Sorting Operations ====================
    
    def sort_students_by_name(self, ascending=True):
        start_time = time.time()
        student_list = self.students.to_list()
        student_list.sort(key=lambda s: f"{s.first_name} {s.last_name}".lower(), reverse=not ascending)
        self.students.clear()
        for student in student_list:
            self.students.append(student)
        elapsed_time = time.time() - start_time
        return elapsed_time
    
    def sort_students_by_marks(self, ascending=True):
        start_time = time.time()
        student_list = self.students.to_list()
        student_list.sort(key=lambda s: s.marks or 0, reverse=not ascending)
        self.students.clear()
        for student in student_list:
            self.students.append(student)
        elapsed_time = time.time() - start_time
        return elapsed_time
    
    def sort_students_by_email(self, ascending=True):
        start_time = time.time()
        student_list = self.students.to_list()
        student_list.sort(key=lambda s: s.email_id.lower(), reverse=not ascending)
        self.students.clear()
        for student in student_list:
            self.students.append(student)
        elapsed_time = time.time() - start_time
        return elapsed_time
    
    # ==================== Searching Operations ====================
    
    def search_student_by_email(self, email_address):
        start_time = time.time()
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        result = temp_student.search_by_email(self.students.to_list(), email_address)
        elapsed_time = time.time() - start_time
        print(f"Search completed in {elapsed_time:.6f} seconds")
        return result, elapsed_time
    
    def search_student_by_name(self, name):
        start_time = time.time()
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        results = temp_student.search_by_name(self.students.to_list(), name)
        elapsed_time = time.time() - start_time
        print(f"Search completed in {elapsed_time:.6f} seconds")
        return results, elapsed_time
    
    def search_course_by_id(self, course_id):
        start_time = time.time()
        temp_course = Course('temp', 'temp')
        result = temp_course.search_by_id(self.courses.to_list(), course_id)
        elapsed_time = time.time() - start_time
        print(f"Search completed in {elapsed_time:.6f} seconds")
        return result, elapsed_time
    
    def search_professor_by_email(self, email_address):
        start_time = time.time()
        temp_professor = Professor('temp@temp.com', 'temp', 'temp')
        result = temp_professor.search_by_email(self.professors.to_list(), email_address)
        elapsed_time = time.time() - start_time
        print(f"Search completed in {elapsed_time:.6f} seconds")
        return result, elapsed_time
    
    # ==================== Statistics Operations ====================
    
    def get_average_score(self, course_id=None):
        scores = []
        for student in self.students:
            if student.marks is not None:
                if course_id is None or student.course_id == course_id:
                    try:
                        scores.append(float(student.marks))
                    except (ValueError, TypeError):
                        pass
        
        if not scores:
            return None
        
        return sum(scores) / len(scores)
    
    def get_median_score(self, course_id=None):
        scores = []
        for student in self.students:
            if student.marks is not None:
                if course_id is None or student.course_id == course_id:
                    try:
                        scores.append(float(student.marks))
                    except (ValueError, TypeError):
                        pass
        
        if not scores:
            return None
        
        scores.sort()
        n = len(scores)
        if n % 2 == 0:
            return (scores[n//2 - 1] + scores[n//2]) / 2
        else:
            return scores[n//2]
    
    # ==================== Report Generation ====================
    
    def generate_student_report(self, email_address=None):
        print("=" * 60)
        print("STUDENT REPORT")
        print("=" * 60)
        
        if email_address:
            student = self.students.find(email_address, 'email_id')
            if student:
                student.display_records()
            else:
                print(f"Student with email {email_address} not found")
        else:
            for student in self.students:
                student.display_records()
        
        print("=" * 60)
    
    def generate_course_report(self, course_id=None):
        print("=" * 60)
        print("COURSE REPORT")
        print("=" * 60)
        
        if course_id:
            course = self.courses.find(course_id, 'course_id')
            if course:
                course.display_courses()
                print("\nStudents enrolled in this course:")
                for student in self.students:
                    if student.course_id == course_id:
                        student.display_records()
            else:
                print(f"Course {course_id} not found")
        else:
            for course in self.courses:
                course.display_courses()
                print("\nStudents enrolled:")
                for student in self.students:
                    if student.course_id == course.course_id:
                        student.display_records()
                print("\n")
        
        print("=" * 60)
    
    def generate_professor_report(self, email_address=None):
        print("=" * 60)
        print("PROFESSOR REPORT")
        print("=" * 60)
        
        if email_address:
            professor = self.professors.find(email_address, 'email_id')
            if professor:
                professor.professors_details()
                print("\nCourse taught:")
                course = self.courses.find(professor.course_id, 'course_id')
                if course:
                    course.display_courses()
                print("\nStudents in this course:")
                for student in self.students:
                    if student.course_id == professor.course_id:
                        student.display_records()
            else:
                print(f"Professor with email {email_address} not found")
        else:
            for professor in self.professors:
                professor.professors_details()
                print("\nCourse taught:")
                course = self.courses.find(professor.course_id, 'course_id')
                if course:
                    course.display_courses()
                print("\nStudents in this course:")
                for student in self.students:
                    if student.course_id == professor.course_id:
                        student.display_records()
                print("\n")
        
        print("=" * 60)
    
    def display_all_records(self):
        print("\n=== STUDENTS ===")
        for student in self.students:
            student.display_records()
        
        print("\n=== COURSES ===")
        for course in self.courses:
            course.display_courses()
        
        print("\n=== PROFESSORS ===")
        for professor in self.professors:
            professor.professors_details()
    
    # ==================== Terminal UI Operations ====================
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title):
        print("\n" + "=" * 50)
        print(f"  {title}")
        print("=" * 50)
    
    def print_menu(self, options):
        print("\nPlease select an option:")
        for key, description in options.items():
            print(f"  {key}. {description}")
        print("  0. Back/Exit")
    
    def get_input(self, prompt):
        try:
            return input(f"\n{prompt}: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting...")
            sys.exit(0)
    
    def get_int_input(self, prompt):
        while True:
            try:
                value = self.get_input(prompt)
                if value == '':
                    return None
                return int(value)
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    def wait_for_key(self):
        input("\nPress Enter to continue.")
    
    # ==================== Login Menu ====================
    
    def login_menu(self):
        self.clear_screen()
        self.print_header("Login")
        
        email = self.get_input("Enter your email address")
        if not email:
            return False
        
        # Find user in login_users
        login_user = self.login_users.find(email, 'email_id')
        if not login_user:
            print("User not found!")
            self.wait_for_key()
            return False
        
        password = self.get_input("Enter your password")
        if not password:
            return False
        
        # Try to login
        if login_user.login(email, password):
            self.current_user = login_user
            print(f"\nWelcome, {email}!")
            self.wait_for_key()
            return True
        else:
            self.wait_for_key()
            return False
    
    def change_password_menu(self):
        self.clear_screen()
        self.print_header("Change Password")
        
        if not self.current_user:
            print("You must be logged in to change your password.")
            self.wait_for_key()
            return
        
        old_password = self.get_input("Enter your current password")
        if not old_password:
            return
        
        new_password = self.get_input("Enter your new password")
        if not new_password:
            return
        
        confirm_password = self.get_input("Confirm your new password")
        if not confirm_password:
            return
        
        if new_password != confirm_password:
            print("\nNew passwords do not match!")
            self.wait_for_key()
            return
        
        # Change password
        if self.current_user.change_password(old_password, new_password):
            print("\nPassword changed successfully!")
            # Save updated login users to CSV
            self.save_login_users()
            self.wait_for_key()
        else:
            self.wait_for_key()
    
    def register_menu(self):
        self.clear_screen()
        self.print_header("Register New User")
        
        email = self.get_input("Enter your email address")
        if not email:
            return
        
        password = self.get_input("Enter your password")
        if not password:
            return
        
        print("\nSelect role:")
        print("  1. Student")
        print("  2. Professor")
        
        role_choice = self.get_input("Enter choice (1 or 2)")
        
        if role_choice == '1':
            first_name = self.get_input("Enter first name")
            last_name = self.get_input("Enter last name")
            course_id = self.get_input("Enter course ID (optional)")
            
            temp_student = Student('temp', 'temp', 'temp', 'temp')
            success, message = temp_student.add_student(
                self.students,
                self.login_users,
                email, first_name, last_name, password,
                course_id, None, None,
                save_func=lambda: (self.save_students(), self.save_login_users())
            )
            if success:
                print("\nRegistration successful!")
            else:
                print(f"\n{message}")
        elif role_choice == '2':
            name = self.get_input("Enter last name")
            rank = self.get_input("Enter rank (optional)")
            course_id = self.get_input("Enter course ID (optional)")
            
            temp_professor = Professor('temp@temp.com', 'temp', 'temp')
            success, message = temp_professor.add_professor(
                self.professors,
                self.login_users,
                email, name, password, rank, course_id,
                save_func=lambda: (self.save_professors(), self.save_login_users())
            )
            if success:
                print("\nRegistration successful!")
            else:
                print(f"\n{message}")
        
        self.wait_for_key()
    
    # ==================== Main Menu ====================
    
    def main_menu(self):
        while True:
            self.clear_screen()
            self.print_header("CheckMyGrade Application")
            
            if self.current_user:
                print(f"Logged in as: {self.current_user.email_id} ({self.current_user.role})")
            
            # Show different options based on login status
            if self.current_user:
                # User is logged in - show all options
                options = {
                    '1': 'Student Operations',
                    '2': 'Course Operations',
                    '3': 'Professor Operations',
                    '4': 'Search Records',
                    '5': 'Sort Records',
                    '6': 'Statistics',
                    '7': 'Generate Reports',
                    '8': 'View All Records',
                    '9': 'Change Password',
                    '10': 'Logout'
                }
            else:
                # User is not logged in - only show login and register
                options = {
                    '1': 'Login',
                    '2': 'Register'
                }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                print("\nThank you for using CheckMyGrade!")
                sys.exit(0)
            elif self.current_user:
                # User is logged in
                if choice == '1':
                    self.student_menu()
                elif choice == '2':
                    self.course_menu()
                elif choice == '3':
                    self.professor_menu()
                elif choice == '4':
                    self.search_menu()
                elif choice == '5':
                    self.sort_menu()
                elif choice == '6':
                    self.statistics_menu()
                elif choice == '7':
                    self.reports_menu()
                elif choice == '8':
                    # View All Records
                    self.clear_screen()
                    self.print_header("All Records")
                    self.display_all_records()
                    self.wait_for_key()
                elif choice == '9':
                    # Change Password
                    self.change_password_menu()
                elif choice == '10':
                    # Logout
                    self.current_user = None
                    print("\nLogged out successfully!")
                    self.wait_for_key()
                else:
                    print("\nInvalid choice. Please try again.")
                    self.wait_for_key()
            else:
                # User is not logged in
                if choice == '1':
                    self.login_menu()
                elif choice == '2':
                    self.register_menu()
                else:
                    print("\nInvalid choice. Please try again.")
                    self.wait_for_key()
    
    # ==================== Student Menu ====================
    
    def student_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Student Operations")
            
            options = {
                '1': 'Add Student',
                '2': 'Delete Student',
                '3': 'Modify Student',
                '4': 'View Student Details',
                '5': 'Check Student Grades'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                # Add Student
                self.clear_screen()
                self.print_header("Add New Student")
                email = self.get_input("Email address")
                first_name = self.get_input("First name")
                last_name = self.get_input("Last name")
                password = self.get_input("Password")
                course_id = self.get_input("Course ID (optional)")
                grade = self.get_input("Grade (optional)")
                marks = self.get_input("Marks (optional)")
                
                temp_student = Student('temp', 'temp', 'temp', 'temp')
                temp_grade = Grades()
                marks_int = temp_student.validate_and_parse_marks(marks)
                grade = temp_grade.validate_grade(grade) if grade else None
                
                success, message = temp_student.add_student(
                    self.students, 
                    self.login_users,
                    email, first_name, last_name, password, 
                    course_id, grade, marks_int,
                    save_func=lambda: (self.save_students(), self.save_login_users())
                )
                print(f"\n{message}")
                self.wait_for_key()
            elif choice == '2':
                # Delete Student
                self.clear_screen()
                self.print_header("Delete Student")
                email = self.get_input("Enter student email address")
                
                if email:
                    temp_student = Student('temp', 'temp', 'temp', 'temp')
                    success, message = temp_student.delete_student(
                        self.students,
                        self.login_users,
                        email,
                        save_func=lambda: (self.save_students(), self.save_login_users())
                    )
                    print(f"\n{message}")
                self.wait_for_key()
            elif choice == '3':
                # Modify Student
                self.clear_screen()
                self.print_header("Modify Student")
                email = self.get_input("Enter student email address")
                
                if email:
                    print("\nLeave blank to keep current value:")
                    first_name = self.get_input("First name")
                    last_name = self.get_input("Last name")
                    course_id = self.get_input("Course ID")
                    grade = self.get_input("Grade")
                    marks = self.get_input("Marks")
                    
                    temp_student = Student('temp', 'temp', 'temp', 'temp')
                    temp_grade = Grades()
                    marks_int = temp_student.validate_and_parse_marks(marks)
                    grade = temp_grade.validate_grade(grade) if grade else None
                    
                    success, message = temp_student.modify_student(
                        self.students,
                        email,
                        first_name if first_name else None,
                        last_name if last_name else None,
                        course_id if course_id else None,
                        grade if grade else None,
                        marks_int,
                        save_func=self.save_students
                    )
                    print(f"\n{message}")
                self.wait_for_key()
            elif choice == '4':
                # View Student
                self.clear_screen()
                self.print_header("View Student")
                email = self.get_input("Enter student email address")
                
                if email:
                    temp_student = Student('temp', 'temp', 'temp', 'temp')
                    if not temp_student.view_student(self.students, email):
                        print(f"\nStudent {email} not found.")
                self.wait_for_key()
            elif choice == '5':
                # Check Student Grades
                self.clear_screen()
                self.print_header("Check Student Grades")
                email = self.get_input("Enter student email address")
                
                if email:
                    temp_student = Student('temp', 'temp', 'temp', 'temp')
                    success, grade, marks = temp_student.check_student_grades(self.students, email)
                    if success:
                        print(f"\nGrade: {grade}")
                        print(f"Marks: {marks}")
                    else:
                        print(f"\nStudent {email} not found.")
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== Course Menu ====================
    
    def course_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Course Operations")
            
            options = {
                '1': 'Add Course',
                '2': 'Delete Course',
                '3': 'Modify Course',
                '4': 'View Course Details'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                # Add Course
                self.clear_screen()
                self.print_header("Add New Course")
                course_id = self.get_input("Course ID")
                course_name = self.get_input("Course name")
                description = self.get_input("Description (optional)")
                credits = self.get_input("Credits (optional)")
                
                temp_course = Course('temp', 'temp')
                credits_int = temp_course.validate_and_parse_credits(credits)
                
                success, message = temp_course.add_course(
                    self.courses,
                    course_id, course_name, description, credits_int,
                    save_func=self.save_courses
                )
                print(f"\n{message}")
                self.wait_for_key()
            elif choice == '2':
                # Delete Course
                self.clear_screen()
                self.print_header("Delete Course")
                course_id = self.get_input("Enter course ID")
                
                if course_id:
                    temp_course = Course('temp', 'temp')
                    success, message = temp_course.delete_course(
                        self.courses,
                        course_id,
                        save_func=self.save_courses
                    )
                    print(f"\n{message}")
                self.wait_for_key()
            elif choice == '3':
                # Modify Course
                self.clear_screen()
                self.print_header("Modify Course")
                course_id = self.get_input("Enter course ID")
                
                if course_id:
                    print("\nLeave blank to keep current value:")
                    course_name = self.get_input("Course name")
                    description = self.get_input("Description")
                    credits = self.get_input("Credits")
                    
                    temp_course = Course('temp', 'temp')
                    credits_int = temp_course.validate_and_parse_credits(credits)
                    
                    success, message = temp_course.modify_course(
                        self.courses,
                        course_id,
                        course_name if course_name else None,
                        description if description else None,
                        credits_int,
                        save_func=self.save_courses
                    )
                    print(f"\n{message}")
                self.wait_for_key()
            elif choice == '4':
                # View Course
                self.clear_screen()
                self.print_header("View Course")
                course_id = self.get_input("Enter course ID")
                
                if course_id:
                    temp_course = Course('temp', 'temp')
                    if not temp_course.view_course(self.courses, course_id):
                        print(f"\nCourse {course_id} not found.")
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== Professor Menu ====================
    
    def professor_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Professor Operations")
            
            options = {
                '1': 'Add Professor',
                '2': 'Delete Professor',
                '3': 'Modify Professor',
                '4': 'View Professor Details'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                # Add Professor
                self.clear_screen()
                self.print_header("Add New Professor")
                email = self.get_input("Email address")
                name = self.get_input("Full name")
                password = self.get_input("Password")
                rank = self.get_input("Rank (optional)")
                course_id = self.get_input("Course ID (optional)")
                
                temp_professor = Professor('temp@temp.com', 'temp', 'temp')
                success, message = temp_professor.add_professor(
                    self.professors,
                    self.login_users,
                    email, name, password, rank, course_id,
                    save_func=lambda: (self.save_professors(), self.save_login_users())
                )
                print(f"\n{message}")
                self.wait_for_key()
            elif choice == '2':
                # Delete Professor
                self.clear_screen()
                self.print_header("Delete Professor")
                email = self.get_input("Enter professor email address")
                
                if email:
                    temp_professor = Professor('temp@temp.com', 'temp', 'temp')
                    success, message = temp_professor.delete_professor(
                        self.professors,
                        self.login_users,
                        email,
                        save_func=lambda: (self.save_professors(), self.save_login_users())
                    )
                    print(f"\n{message}")
                self.wait_for_key()
            elif choice == '3':
                # Modify Professor
                self.clear_screen()
                self.print_header("Modify Professor")
                email = self.get_input("Enter professor email address")
                
                if email:
                    print("\nLeave blank to keep current value:")
                    name = self.get_input("Name")
                    rank = self.get_input("Rank")
                    course_id = self.get_input("Course ID")
                    
                    temp_professor = Professor('temp@temp.com', 'temp', 'temp')
                    success, message = temp_professor.modify_professor(
                        self.professors,
                        email,
                        name if name else None,
                        rank if rank else None,
                        course_id if course_id else None,
                        save_func=self.save_professors
                    )
                    print(f"\n{message}")
                self.wait_for_key()
            elif choice == '4':
                # View Professor
                self.clear_screen()
                self.print_header("View Professor")
                email = self.get_input("Enter professor email address")
                
                if email:
                    temp_professor = Professor('temp@temp.com', 'temp', 'temp')
                    if not temp_professor.view_professor(self.professors, email):
                        print(f"\nProfessor {email} not found.")
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== Search Menu ====================
    
    def search_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Search Records")
            
            options = {
                '1': 'Search Student by Email',
                '2': 'Search Student by Name',
                '3': 'Search Course by ID',
                '4': 'Search Professor by Email'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                # Search Student by Email
                self.clear_screen()
                self.print_header("Search Student by Email")
                email = self.get_input("Enter student email address")
                
                if email:
                    student, search_time = self.search_student_by_email(email)
                    if student:
                        print("\nStudent found:")
                        student.display_records()
                    else:
                        print(f"\nStudent {email} not found.")
                self.wait_for_key()
            elif choice == '2':
                # Search Student by Name
                self.clear_screen()
                self.print_header("Search Student by Name")
                name = self.get_input("Enter student name (partial match)")
                
                if name:
                    temp_student = Student('temp', 'temp', 'temp', 'temp')
                    results = temp_student.search_by_name(self.students.to_list(), name)
                    if results:
                        print(f"\nFound {len(results)} student(s):")
                        for student in results:
                            student.display_records()
                    else:
                        print(f"\nNo students found matching '{name}'.")
                self.wait_for_key()
            elif choice == '3':
                # Search Course by ID
                self.clear_screen()
                self.print_header("Search Course by ID")
                course_id = self.get_input("Enter course ID")
                
                if course_id:
                    course, search_time = self.search_course_by_id(course_id)
                    if course:
                        print("\nCourse found:")
                        course.display_courses()
                    else:
                        print(f"\nCourse {course_id} not found.")
                self.wait_for_key()
            elif choice == '4':
                # Search Professor by Email
                self.clear_screen()
                self.print_header("Search Professor by Email")
                email = self.get_input("Enter professor email address")
                
                if email:
                    professor, search_time = self.search_professor_by_email(email)
                    if professor:
                        print("\nProfessor found:")
                        professor.professors_details()
                    else:
                        print(f"\nProfessor {email} not found.")
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== Sort Menu ====================
    
    def sort_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Sort Student Records")
            
            options = {
                '1': 'Sort by Name (Ascending)',
                '2': 'Sort by Name (Descending)',
                '3': 'Sort by Marks (Ascending)',
                '4': 'Sort by Marks (Descending)',
                '5': 'Sort by Email (Ascending)',
                '6': 'Sort by Email (Descending)'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                elapsed_time = self.sort_students_by_name(ascending=True)
                print(f"\nStudents sorted by name (ascending). Time taken: {elapsed_time:.6f} seconds")
                self.wait_for_key()
            elif choice == '2':
                elapsed_time = self.sort_students_by_name(ascending=False)
                print(f"\nStudents sorted by name (descending). Time taken: {elapsed_time:.6f} seconds")
                self.wait_for_key()
            elif choice == '3':
                elapsed_time = self.sort_students_by_marks(ascending=True)
                print(f"\nStudents sorted by marks (ascending). Time taken: {elapsed_time:.6f} seconds")
                self.wait_for_key()
            elif choice == '4':
                elapsed_time = self.sort_students_by_marks(ascending=False)
                print(f"\nStudents sorted by marks (descending). Time taken: {elapsed_time:.6f} seconds")
                self.wait_for_key()
            elif choice == '5':
                elapsed_time = self.sort_students_by_email(ascending=True)
                print(f"\nStudents sorted by email (ascending). Time taken: {elapsed_time:.6f} seconds")
                self.wait_for_key()
            elif choice == '6':
                elapsed_time = self.sort_students_by_email(ascending=False)
                print(f"\nStudents sorted by email (descending). Time taken: {elapsed_time:.6f} seconds")
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== Statistics Menu ====================
    
    def statistics_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Statistics")
            
            options = {
                '1': 'Average Score (All Courses)',
                '2': 'Average Score (Specific Course)',
                '3': 'Median Score (All Courses)',
                '4': 'Median Score (Specific Course)'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                avg = self.get_average_score()
                if avg is not None:
                    print(f"\nAverage Score (All Courses): {avg:.2f}")
                else:
                    print("\nNo scores available.")
                self.wait_for_key()
            elif choice == '2':
                course_id = self.get_input("Enter course ID")
                if course_id:
                    avg = self.get_average_score(course_id)
                    if avg is not None:
                        print(f"\nAverage Score for {course_id}: {avg:.2f}")
                    else:
                        print(f"\nNo scores available for {course_id}.")
                self.wait_for_key()
            elif choice == '3':
                median = self.get_median_score()
                if median is not None:
                    print(f"\nMedian Score (All Courses): {median:.2f}")
                else:
                    print("\nNo scores available.")
                self.wait_for_key()
            elif choice == '4':
                course_id = self.get_input("Enter course ID")
                if course_id:
                    median = self.get_median_score(course_id)
                    if median is not None:
                        print(f"\nMedian Score for {course_id}: {median:.2f}")
                    else:
                        print(f"\nNo scores available for {course_id}.")
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== Reports Menu ====================
    
    def reports_menu(self):
        if not self.current_user:
            print("\nYou must be logged in to access this feature.")
            self.wait_for_key()
            return
        
        while True:
            self.clear_screen()
            self.print_header("Generate Reports")
            
            options = {
                '1': 'Student Report (All Students)',
                '2': 'Student Report (Specific Student)',
                '3': 'Course Report (All Courses)',
                '4': 'Course Report (Specific Course)',
                '5': 'Professor Report (All Professors)',
                '6': 'Professor Report (Specific Professor)'
            }
            
            self.print_menu(options)
            choice = self.get_input("Enter your choice")
            
            if choice == '0':
                break
            elif choice == '1':
                self.generate_student_report()
                self.wait_for_key()
            elif choice == '2':
                email = self.get_input("Enter student email address")
                if email:
                    self.generate_student_report(email)
                self.wait_for_key()
            elif choice == '3':
                self.generate_course_report()
                self.wait_for_key()
            elif choice == '4':
                course_id = self.get_input("Enter course ID")
                if course_id:
                    self.generate_course_report(course_id)
                self.wait_for_key()
            elif choice == '5':
                self.generate_professor_report()
                self.wait_for_key()
            elif choice == '6':
                email = self.get_input("Enter professor email address")
                if email:
                    self.generate_professor_report(email)
                self.wait_for_key()
            else:
                print("\nInvalid choice. Please try again.")
                self.wait_for_key()
    
    # ==================== View All Records ====================
    
    # ==================== Run Application ====================
    
    def run(self):
        try:
            self.main_menu()
        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit(0)


if __name__ == '__main__':
    app = CheckMyGradeApp()
    app.run()

