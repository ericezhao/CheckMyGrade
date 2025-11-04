"""
Professor class implementation
"""

from login_user import LoginUser
from course import Course


class Professor(LoginUser):
    """Professor class that inherits from LoginUser and HAS-A Course"""
    
    def __init__(self, email_address, name, password, rank='', course_id=None):
        # Pass plain password to LoginUser, it will handle hashing
        super().__init__(email_address, password, 'professor')
        self.name = name
        self.rank = rank
        # Professor HAS-A Course (composition)
        self.course = None
        if course_id:
            self.course = Course(course_id, '')  # Course object will be populated later
        
        # Keep course_id for compatibility with CSV format
        self.course_id = course_id
    
    def professors_details(self):
        print(f"Email: {self.email_id}")
        print(f"Name: {self.name}")
        print(f"Rank: {self.rank}")
        if self.course:
            print(f"Course ID: {self.course.course_id}")
        else:
            print(f"Course ID: {self.course_id}")
        print("-" * 50)
    
    def modify_professor_details(self, name=None, rank=None, course=None):
        if name is not None:
            self.name = name
        if rank is not None:
            self.rank = rank
        if course is not None:
            self.course = course
            self.course_id = course.course_id
    
    def show_course_details_by_professor(self):
        if self.course:
            self.course.display_courses()
        else:
            print(f"No course assigned to professor {self.name}")
    
    def to_dict(self):
        return {
            'Professor_id': self.email_id,
            'Professor Name': self.name,
            'Rank': self.rank,
            'Course.id': self.course_id or (self.course.course_id if self.course else '')
        }
    
    @classmethod
    def from_dict(cls, data, password=''):
        return cls(
            email_address=data.get('Professor_id', ''),
            name=data.get('Professor Name', ''),
            password=password,
            rank=data.get('Rank', ''),
            course_id=data.get('Course.id', '')
        )
    
    def search_by_email(self, professors_list, email_address):
        for professor in professors_list:
            if hasattr(professor, 'email_id') and professor.email_id == email_address:
                return professor
        return None
    
    def add_professor(self, professors_list, login_users_list, email_address, name, password, rank='', course_id=None, save_func=None):
        from login_user import LoginUser
        
        # Check if email already exists
        professor_list = professors_list.to_list() if hasattr(professors_list, 'to_list') else professors_list
        temp_professor = Professor('temp@temp.com', 'temp', 'temp')
        if temp_professor.search_by_email(professor_list, email_address):
            return False, "Professor with email already exists"
        
        professor = Professor(email_address, name, password, rank, course_id)
        professors_list.append(professor)
        
        # Add to login users
        login_user = LoginUser(email_address, password, 'professor')
        login_users_list.append(login_user)
        
        if save_func:
            save_func()
        
        return True, "Professor added successfully"
    
    def delete_professor(self, professors_list, login_users_list, email_address, save_func=None):
        from login_user import LoginUser
        
        # Check if professor exists
        professor_list = professors_list.to_list() if hasattr(professors_list, 'to_list') else professors_list
        temp_professor = Professor('temp@temp.com', 'temp', 'temp')
        professor = temp_professor.search_by_email(professor_list, email_address)
        if not professor:
            return False, "Professor not found"
        
        if hasattr(professors_list, 'delete'):
            professors_list.delete(email_address, 'email_id')
        
        # Remove from login users
        login_user_list = login_users_list.to_list() if hasattr(login_users_list, 'to_list') else login_users_list
        temp_login = LoginUser('temp@temp.com', 'temp', 'temp')
        login_user = temp_login.search_by_email(login_user_list, email_address)
        if login_user:
            if hasattr(login_users_list, 'delete'):
                login_users_list.delete(email_address, 'email_id')
        
        if save_func:
            save_func()
        
        return True, "Professor deleted successfully"
    
    def modify_professor(self, professors_list, email_address, name=None, rank=None, course_id=None, save_func=None):
        from course import Course
        
        professor_list = professors_list.to_list() if hasattr(professors_list, 'to_list') else professors_list
        temp_professor = Professor('temp@temp.com', 'temp', 'temp')
        professor = temp_professor.search_by_email(professor_list, email_address)
        if not professor:
            return False, "Professor not found"
        
        professor.modify_professor_details(name=name, rank=rank, course=Course(course_id, '') if course_id else None)
        if course_id:
            professor.course_id = course_id
        
        if save_func:
            save_func()
        
        return True, "Professor updated successfully"
    
    def view_professor(self, professors_list, email_address):
        professor_list = professors_list.to_list() if hasattr(professors_list, 'to_list') else professors_list
        temp_professor = Professor('temp@temp.com', 'temp', 'temp')
        professor = temp_professor.search_by_email(professor_list, email_address)
        if professor:
            professor.professors_details()
            return True
        return False

