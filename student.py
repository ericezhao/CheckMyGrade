"""
Student class implementation
"""

from login_user import LoginUser
from course import Course
from grades import Grades


class Student(LoginUser):
    """Student class that inherits from LoginUser and HAS-A Course and Grades"""
    
    def __init__(self, email_address, first_name, last_name, password, course_id=None, grade=None, marks=None):
        # Pass plain password to LoginUser, it will handle hashing
        super().__init__(email_address, password, 'student')
        self.first_name = first_name
        self.last_name = last_name
        # Student HAS-A Course (composition)
        self.course = None
        if course_id:
            self.course = Course(course_id, '')  # Course object will be populated later
        # Student HAS-A Grades (composition)
        self.grades = Grades(grade_id=None, grade=grade, mark=None)
        self.marks = marks
        
        # Keep course_id for compatibility with CSV format
        self.course_id = course_id
    
    def display_records(self):
        print(f"Email: {self.email_id}")
        print(f"Name: {self.first_name} {self.last_name}")
        if self.course:
            print(f"Course ID: {self.course.course_id}")
        else:
            print(f"Course ID: {self.course_id}")
        if self.grades:
            print(f"Grade: {self.grades.grade}")
        print(f"Marks: {self.marks}")
        print("-" * 50)
    
    def update_student_record(self, first_name=None, last_name=None, course=None, course_id=None, grade=None, marks=None):
        if first_name is not None:
            self.first_name = first_name
        if last_name is not None:
            self.last_name = last_name
        if course is not None:
            self.course = course
            self.course_id = course.course_id
        elif course_id is not None:
            self.course_id = course_id
            if self.course:
                self.course.course_id = course_id
            else:
                self.course = Course(course_id, '')
        if grade is not None:
            if self.grades:
                self.grades.grade = grade
            else:
                self.grades = Grades(grade=grade)
        if marks is not None:
            self.marks = marks
    
    def check_my_grades(self):
        if self.grades:
            return self.grades.grade
        return None
    
    def check_my_marks(self):
        return self.marks
    
    def to_dict(self):
        grade_value = self.grades.grade if self.grades and self.grades.grade else ''
        return {
            'Email_address': self.email_id,
            'First_name': self.first_name,
            'Last_name': self.last_name,
            'Course.id': self.course_id or (self.course.course_id if self.course else ''),
            'grades': grade_value,
            'Marks': str(self.marks) if self.marks is not None else ''
        }
    
    @classmethod
    def from_dict(cls, data, password=''):
        marks = data.get('Marks', '')
        try:
            marks = int(marks) if marks else None
        except (ValueError, TypeError):
            marks = None
        
        return cls(
            email_address=data.get('Email_address', ''),
            first_name=data.get('First_name', ''),
            last_name=data.get('Last_name', ''),
            password=password,
            course_id=data.get('Course.id', ''),
            grade=data.get('grades', ''),
            marks=marks
        )
    
    def validate_and_parse_marks(self, marks_str):
        """Validate and parse marks string to integer"""
        if not marks_str:
            return None
        try:
            return int(marks_str)
        except ValueError:
            return None
    
    def search_by_email(self, students_list, email_address):
        for student in students_list:
            if hasattr(student, 'email_id') and student.email_id == email_address:
                return student
        return None
    
    def search_by_name(self, students_list, name):
        """Search for students by name (partial match) in a list"""
        results = []
        name_lower = name.lower()
        for student in students_list:
            if hasattr(student, 'first_name') and hasattr(student, 'last_name'):
                full_name = f"{student.first_name} {student.last_name}".lower()
                if name_lower in full_name:
                    results.append(student)
        return results
    
    def add_student(self, students_list, login_users_list, email_address, first_name, last_name, password, course_id=None, grade=None, marks=None, save_func=None):
        from login_user import LoginUser
        
        # Check if email already exists
        student_list = students_list.to_list() if hasattr(students_list, 'to_list') else students_list
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        if temp_student.search_by_email(student_list, email_address):
            return False, "Student with email already exists"
        
        student = Student(email_address, first_name, last_name, password, course_id, grade, marks)
        students_list.append(student)
        
        # Add to login users
        login_user = LoginUser(email_address, password, 'student')
        login_users_list.append(login_user)
        
        if save_func:
            save_func()
        
        return True, "Student added successfully"
    
    def delete_student(self, students_list, login_users_list, email_address, save_func=None):
        from login_user import LoginUser
        
        # Check if student exists
        student_list = students_list.to_list() if hasattr(students_list, 'to_list') else students_list
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        student = temp_student.search_by_email(student_list, email_address)
        if not student:
            return False, "Student not found"
        
        # Use delete method if it's a linked list
        if hasattr(students_list, 'delete'):
            students_list.delete(email_address, 'email_id')
        
        # Remove from login users
        login_user_list = login_users_list.to_list() if hasattr(login_users_list, 'to_list') else login_users_list
        temp_login = LoginUser('temp', 'temp', 'temp')
        login_user = temp_login.search_by_email(login_user_list, email_address)
        if login_user:
            if hasattr(login_users_list, 'delete'):
                login_users_list.delete(email_address, 'email_id')
        
        if save_func:
            save_func()
        
        return True, "Student deleted successfully"
    
    def modify_student(self, students_list, email_address, first_name=None, last_name=None, course_id=None, grade=None, marks=None, save_func=None):
        student_list = students_list.to_list() if hasattr(students_list, 'to_list') else students_list
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        student = temp_student.search_by_email(student_list, email_address)
        if not student:
            return False, "Student not found"
        
        student.update_student_record(first_name=first_name, last_name=last_name, 
                                     course_id=course_id, grade=grade, marks=marks)
        
        if save_func:
            save_func()
        
        return True, "Student updated successfully"
    
    def view_student(self, students_list, email_address):
        student_list = students_list.to_list() if hasattr(students_list, 'to_list') else students_list
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        student = temp_student.search_by_email(student_list, email_address)
        if student:
            student.display_records()
            return True
        return False
    
    def check_student_grades(self, students_list, email_address):
        student_list = students_list.to_list() if hasattr(students_list, 'to_list') else students_list
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        student = temp_student.search_by_email(student_list, email_address)
        if student:
            grade = student.check_my_grades()
            marks = student.check_my_marks()
            return True, grade, marks
        return False, None, None

