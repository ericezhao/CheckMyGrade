"""
Unit tests for CheckMyGrade Application
Tests student, course, and professor operations with 1000+ records
"""

import unittest
import os
import time
from checkmygrade_app import CheckMyGradeApp
from student import Student
from course import Course
from professor import Professor


class TestCheckMyGradeApp(unittest.TestCase):
    
    def setUp(self):
        # Use test CSV files
        self.app = CheckMyGradeApp()
        self.app.students_file = 'test_students.csv'
        self.app.courses_file = 'test_courses.csv'
        self.app.professors_file = 'test_professors.csv'
        self.app.login_file = 'test_login.csv'
        
        # Clear existing data
        self.app.students.clear()
        self.app.courses.clear()
        self.app.professors.clear()
        self.app.login_users.clear()
    
    def tearDown(self):
        # Remove test CSV files
        for file in [self.app.students_file, self.app.courses_file, 
                     self.app.professors_file, self.app.login_file]:
            if os.path.exists(file):
                os.remove(file)
    
    # ==================== Student Records Tests ====================
    
    def test_student_records_addition_deletion_modification(self):
        """
        Test student records addition, deletion, and modification.
        Perform the test to have the student files at least 1000 records.
        """
        print("\n" + "="*60)
        print("TEST: Student Records Addition/Deletion/Modification")
        print("="*60)
        
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        
        # Add 1000+ students
        print("\nAdding 1000 students...")
        add_start_time = time.time()
        for i in range(1000):
            temp_student.add_student(
                self.app.students,
                self.app.login_users,
                f'student{i}@mycsu.edu',
                f'First{i}',
                f'Last{i}',
                'pass123',
                'DATA200',
                'A' if i % 10 == 0 else 'B',
                70 + (i % 30)  # Marks between 70-99
            )
        add_time = time.time() - add_start_time
        print(f"[OK] Added 1000 students in {add_time:.4f} seconds")
        self.assertEqual(len(self.app.students), 1000)
        
        # Test modification
        print("\nModifying student records...")
        modify_start_time = time.time()
        # Modify first 100 students
        for i in range(100):
            success, message = temp_student.modify_student(
                self.app.students,
                f'student{i}@mycsu.edu',
                first_name=f'Updated{i}',
                marks=95,
                save_func=None  # Don't save during test
            )
            self.assertTrue(success)
        modify_time = time.time() - modify_start_time
        print(f"[OK] Modified 100 students in {modify_time:.4f} seconds")
        
        # Verify modifications
        student = self.app.students.find('student0@mycsu.edu', 'email_id')
        self.assertEqual(student.first_name, 'Updated0')
        self.assertEqual(student.marks, 95)
        
        # Test deletion
        print("\nDeleting student records...")
        delete_start_time = time.time()
        # Delete last 50 students
        for i in range(950, 1000):
            success, message = temp_student.delete_student(
                self.app.students,
                self.app.login_users,
                f'student{i}@mycsu.edu',
                save_func=None  # Don't save during test
            )
            self.assertTrue(success)
        delete_time = time.time() - delete_start_time
        print(f"[OK] Deleted 50 students in {delete_time:.4f} seconds")
        self.assertEqual(len(self.app.students), 950)
        
        print(f"\nTotal time - Add: {add_time:.4f}s, Modify: {modify_time:.4f}s, Delete: {delete_time:.4f}s")
        print("="*60)
    
    def test_load_and_search_students(self):
        """
        Load the data from previous runs saved in the CSV files and 
        you must be able to load the data and search. 
        Once completed, print the total time taken in search cases.
        """
        print("\n" + "="*60)
        print("TEST: Load Data from CSV and Search")
        print("="*60)
        
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        
        # Add 1000+ students for testing
        print("\nAdding 1000 students to CSV...")
        for i in range(1000):
            temp_student.add_student(
                self.app.students,
                self.app.login_users,
                f'student{i}@mycsu.edu',
                f'First{i}',
                f'Last{i}',
                'pass123',
                'DATA200',
                None,
                70 + (i % 30)
            )
        
        # Save to CSV files
        print("Saving data to CSV files...")
        self.app.save_all_data()
        print(f"[OK] Saved {len(self.app.students)} students to CSV")
        
        # Create new app instance to test loading from CSV
        print("\nLoading data from CSV files...")
        load_start_time = time.time()
        new_app = CheckMyGradeApp()
        new_app.students_file = 'test_students.csv'
        new_app.courses_file = 'test_courses.csv'
        new_app.professors_file = 'test_professors.csv'
        new_app.login_file = 'test_login.csv'
        
        # Clear and reload
        new_app.students.clear()
        new_app.login_users.clear()
        new_app.load_login_users()
        new_app.load_students()
        load_time = time.time() - load_start_time
        print(f"[OK] Loaded {len(new_app.students)} students from CSV in {load_time:.4f} seconds")
        self.assertEqual(len(new_app.students), 1000)
        
        # Test searching multiple times
        print("\nPerforming search operations...")
        search_times = []
        search_targets = ['student0@mycsu.edu', 'student100@mycsu.edu', 
                          'student500@mycsu.edu', 'student750@mycsu.edu', 
                          'student999@mycsu.edu']
        
        for email in search_targets:
            student, search_time = new_app.search_student_by_email(email)
            search_times.append(search_time)
            self.assertIsNotNone(student)
            self.assertEqual(student.email_id, email)
            print(f"  [OK] Found {email} in {search_time:.6f} seconds")
        
        total_search_time = sum(search_times)
        avg_search_time = total_search_time / len(search_times)
        
        print(f"\nSearch Results:")
        print(f"  Total searches: {len(search_times)}")
        print(f"  Total search time: {total_search_time:.6f} seconds")
        print(f"  Average search time: {avg_search_time:.6f} seconds")
        print(f"  Fastest search: {min(search_times):.6f} seconds")
        print(f"  Slowest search: {max(search_times):.6f} seconds")
        print("="*60)
        
        # Cleanup
        new_app.save_all_data()
    
    def test_sort_students_by_marks_and_email(self):
        """
        Test case to sort the student records (ascending/descending order) 
        based on marks or student email_address. 
        Report must include the timing it took to sort the records.
        """
        print("\n" + "="*60)
        print("TEST: Sort Student Records by Marks and Email")
        print("="*60)
        
        temp_student = Student('temp', 'temp', 'temp', 'temp')
        
        # Add 1000 students with varied marks and emails
        print("\nAdding 1000 students with varied data...")
        for i in range(1000):
            # Create emails in reverse order to test sorting
            email_index = 999 - i
            marks = 60 + (i % 40)  # Marks between 60-99
            temp_student.add_student(
                self.app.students,
                self.app.login_users,
                f'student{email_index:03d}@mycsu.edu',
                f'First{i}',
                f'Last{i}',
                'pass123',
                'DATA200',
                None,
                marks
            )
        
        print(f"[OK] Added {len(self.app.students)} students")
        
        # Test sorting by marks - Ascending
        print("\nSorting by marks (Ascending)...")
        sort_start = time.time()
        elapsed_time = self.app.sort_students_by_marks(ascending=True)
        total_time = time.time() - sort_start
        student_list = self.app.students.to_list()
        
        # Verify sorting
        for i in range(len(student_list) - 1):
            self.assertLessEqual(student_list[i].marks or 0, student_list[i+1].marks or 0)
        
        print(f"  [OK] Sort completed in {elapsed_time:.6f} seconds")
        print(f"  First student marks: {student_list[0].marks}")
        print(f"  Last student marks: {student_list[-1].marks}")
        
        # Test sorting by marks - Descending
        print("\nSorting by marks (Descending)...")
        sort_start = time.time()
        elapsed_time = self.app.sort_students_by_marks(ascending=False)
        total_time = time.time() - sort_start
        student_list = self.app.students.to_list()
        
        # Verify sorting
        for i in range(len(student_list) - 1):
            self.assertGreaterEqual(student_list[i].marks or 0, student_list[i+1].marks or 0)
        
        print(f"  [OK] Sort completed in {elapsed_time:.6f} seconds")
        print(f"  First student marks: {student_list[0].marks}")
        print(f"  Last student marks: {student_list[-1].marks}")
        
        # Test sorting by email - Ascending
        print("\nSorting by email address (Ascending)...")
        sort_start = time.time()
        elapsed_time = self.app.sort_students_by_email(ascending=True)
        total_time = time.time() - sort_start
        student_list = self.app.students.to_list()
        
        # Verify sorting
        for i in range(len(student_list) - 1):
            self.assertLessEqual(student_list[i].email_id.lower(), student_list[i+1].email_id.lower())
        
        print(f"  [OK] Sort completed in {elapsed_time:.6f} seconds")
        print(f"  First email: {student_list[0].email_id}")
        print(f"  Last email: {student_list[-1].email_id}")
        
        # Test sorting by email - Descending
        print("\nSorting by email address (Descending)...")
        sort_start = time.time()
        elapsed_time = self.app.sort_students_by_email(ascending=False)
        total_time = time.time() - sort_start
        student_list = self.app.students.to_list()
        
        # Verify sorting
        for i in range(len(student_list) - 1):
            self.assertGreaterEqual(student_list[i].email_id.lower(), student_list[i+1].email_id.lower())
        
        print(f"  [OK] Sort completed in {elapsed_time:.6f} seconds")
        print(f"  First email: {student_list[0].email_id}")
        print(f"  Last email: {student_list[-1].email_id}")
        
        print("\nSorting Performance Summary:")
        print(f"  Students sorted: {len(student_list)}")
        print("="*60)
    
    # ==================== Course Tests ====================
    
    def test_course_add_delete_modify(self):
        """
        Unit test to add/delete/modify the course
        """
        print("\n" + "="*60)
        print("TEST: Course Add/Delete/Modify Operations")
        print("="*60)
        
        temp_course = Course('temp', 'temp')
        
        # Test adding courses
        print("\nAdding courses...")
        courses_to_add = [
            ('DATA200', 'Data Science', 'Introduction to Data Science', 3),
            ('DATA201', 'Advanced Data Science', 'Advanced topics in DS', 4),
            ('CS100', 'Introduction to Computer Science', 'Basic CS concepts', 3),
            ('CS200', 'Data Structures', 'Data structures and algorithms', 4),
            ('MATH101', 'Calculus I', 'Differential calculus', 4)
        ]
        
        add_start_time = time.time()
        for course_id, course_name, description, credits in courses_to_add:
            success, message = temp_course.add_course(
                self.app.courses,
                course_id,
                course_name,
                description,
                credits,
                save_func=self.app.save_courses
            )
            self.assertTrue(success, f"Failed to add course {course_id}")
            print(f"  [OK] Added course: {course_id}")
        add_time = time.time() - add_start_time
        print(f"[OK] Added {len(courses_to_add)} courses in {add_time:.4f} seconds")
        self.assertEqual(len(self.app.courses), len(courses_to_add))
        
        # Test modifying courses
        print("\nModifying courses...")
        modify_start_time = time.time()
        
        # Modify DATA200
        success, message = temp_course.modify_course(
            self.app.courses,
            'DATA200',
            course_name='Data Science Fundamentals',
            credits=4,
            save_func=self.app.save_courses
        )
        self.assertTrue(success)
        course = self.app.courses.find('DATA200', 'course_id')
        self.assertEqual(course.course_name, 'Data Science Fundamentals')
        self.assertEqual(course.credits, 4)
        print(f"  [OK] Modified course: DATA200")
        
        # Modify CS100
        success, message = temp_course.modify_course(
            self.app.courses,
            'CS100',
            description='Updated CS introduction course',
            save_func=self.app.save_courses
        )
        self.assertTrue(success)
        course = self.app.courses.find('CS100', 'course_id')
        self.assertEqual(course.description, 'Updated CS introduction course')
        print(f"  [OK] Modified course: CS100")
        
        modify_time = time.time() - modify_start_time
        print(f"[OK] Modified 2 courses in {modify_time:.4f} seconds")
        
        # Test deleting courses
        print("\nDeleting courses...")
        delete_start_time = time.time()
        
        courses_to_delete = ['CS200', 'MATH101']
        for course_id in courses_to_delete:
            success, message = temp_course.delete_course(
                self.app.courses,
                course_id,
                save_func=self.app.save_courses
            )
            self.assertTrue(success)
            course = self.app.courses.find(course_id, 'course_id')
            self.assertIsNone(course)
            print(f"  [OK] Deleted course: {course_id}")
        
        delete_time = time.time() - delete_start_time
        print(f"[OK] Deleted {len(courses_to_delete)} courses in {delete_time:.4f} seconds")
        self.assertEqual(len(self.app.courses), len(courses_to_add) - len(courses_to_delete))
        
        print(f"\nCourse Operations Summary:")
        print(f"  Added: {len(courses_to_add)} courses")
        print(f"  Modified: 2 courses")
        print(f"  Deleted: {len(courses_to_delete)} courses")
        print(f"  Final count: {len(self.app.courses)} courses")
        print(f"  Total time - Add: {add_time:.4f}s, Modify: {modify_time:.4f}s, Delete: {delete_time:.4f}s")
        print("="*60)
    
    # ==================== Professor Tests ====================
    
    def test_professor_add_delete_modify(self):
        """
        Unit test to add/delete/modify professors
        """
        print("\n" + "="*60)
        print("TEST: Professor Add/Delete/Modify Operations")
        print("="*60)
        
        temp_professor = Professor('temp@temp.com', 'temp', 'temp')
        
        # Test adding professors
        print("\nAdding professors...")
        professors_to_add = [
            ('prof1@mycsu.edu', 'Dr. A', 'pass123', 'Senior Professor', 'DATA200'),
            ('prof2@mycsu.edu', 'Dr. B', 'pass456', 'Associate Professor', 'DATA201'),
            ('prof3@mycsu.edu', 'Dr. C', 'pass789', 'Assistant Professor', 'DATA202'),
            ('prof4@mycsu.edu', 'Dr. D', 'pass101', 'Full Professor', 'DATA203'),
            ('prof5@mycsu.edu', 'Dr. E', 'pass202', 'Senior Professor', 'DATA204')
        ]
        
        add_start_time = time.time()
        for email, name, password, rank, course_id in professors_to_add:
            success, message = temp_professor.add_professor(
                self.app.professors,
                self.app.login_users,
                email,
                name,
                password,
                rank,
                course_id,
                save_func=lambda: (self.app.save_professors(), self.app.save_login_users())
            )
            self.assertTrue(success, f"Failed to add professor {email}")
            print(f"  [OK] Added professor: {name}")
        add_time = time.time() - add_start_time
        print(f"[OK] Added {len(professors_to_add)} professors in {add_time:.4f} seconds")
        self.assertEqual(len(self.app.professors), len(professors_to_add))
        
        # Test modifying professors
        print("\nModifying professors...")
        modify_start_time = time.time()
        
        # Modify prof1
        success, message = temp_professor.modify_professor(
            self.app.professors,
            'prof1@mycsu.edu',
            name='Dr. A Updated',
            rank='Full Professor',
            save_func=self.app.save_professors
        )
        self.assertTrue(success)
        professor = self.app.professors.find('prof1@mycsu.edu', 'email_id')
        self.assertEqual(professor.name, 'Dr. A Updated')
        self.assertEqual(professor.rank, 'Full Professor')
        print(f"  [OK] Modified professor: prof1@mycsu.edu")
        
        # Modify prof2
        success, message = temp_professor.modify_professor(
            self.app.professors,
            'prof2@mycsu.edu',
            rank='Senior Professor',
            course_id='DATA200',
            save_func=self.app.save_professors
        )
        self.assertTrue(success)
        professor = self.app.professors.find('prof2@mycsu.edu', 'email_id')
        self.assertEqual(professor.rank, 'Senior Professor')
        self.assertEqual(professor.course_id, 'DATA200')
        print(f"  [OK] Modified professor: prof2@mycsu.edu")
        
        modify_time = time.time() - modify_start_time
        print(f"[OK] Modified 2 professors in {modify_time:.4f} seconds")
        
        # Test deleting professors
        print("\nDeleting professors...")
        delete_start_time = time.time()
        
        professors_to_delete = ['prof3@mycsu.edu', 'prof5@mycsu.edu']
        for email in professors_to_delete:
            success, message = temp_professor.delete_professor(
                self.app.professors,
                self.app.login_users,
                email,
                save_func=lambda: (self.app.save_professors(), self.app.save_login_users())
            )
            self.assertTrue(success)
            professor = self.app.professors.find(email, 'email_id')
            self.assertIsNone(professor)
            print(f"  [OK] Deleted professor: {email}")
        
        delete_time = time.time() - delete_start_time
        print(f"[OK] Deleted {len(professors_to_delete)} professors in {delete_time:.4f} seconds")
        self.assertEqual(len(self.app.professors), len(professors_to_add) - len(professors_to_delete))
        
        print(f"\nProfessor Operations Summary:")
        print(f"  Added: {len(professors_to_add)} professors")
        print(f"  Modified: 2 professors")
        print(f"  Deleted: {len(professors_to_delete)} professors")
        print(f"  Final count: {len(self.app.professors)} professors")
        print(f"  Total time - Add: {add_time:.4f}s, Modify: {modify_time:.4f}s, Delete: {delete_time:.4f}s")
        print("="*60)


if __name__ == '__main__':
    # Run tests with verbose output
    print("\n" + "="*60)
    print("CheckMyGrade Application - Unit Test Suite")
    print("="*60)
    unittest.main(verbosity=2)
