"""
Course class implementation
"""


class Course:
    def __init__(self, course_id, course_name, description='', credits=None):
        self.course_id = course_id
        self.course_name = course_name
        self.description = description
        self.credits = credits
    
    def display_courses(self):
        print(f"Course ID: {self.course_id}")
        print(f"Course Name: {self.course_name}")
        print(f"Description: {self.description}")
        print(f"Credits: {self.credits}")
        print("-" * 50)
    
    def update_course(self, course_name=None, description=None, credits=None):
        if course_name is not None:
            self.course_name = course_name
        if description is not None:
            self.description = description
        if credits is not None:
            self.credits = credits
    
    def to_dict(self):
        """Convert course to dictionary for CSV writing"""
        return {
            'Course_id': self.course_id,
            'Course_name': self.course_name,
            'Description': self.description,
            'Credits': str(self.credits) if self.credits is not None else ''
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create course from dictionary (CSV row)"""
        credits = data.get('Credits', '')
        try:
            credits = int(credits) if credits else None
        except (ValueError, TypeError):
            credits = None
        
        return cls(
            course_id=data.get('Course_id', ''),
            course_name=data.get('Course_name', ''),
            description=data.get('Description', ''),
            credits=credits
        )
    
    def validate_and_parse_credits(self, credits_str):
        """Validate and parse credits string to integer"""
        if not credits_str:
            return None
        try:
            return int(credits_str)
        except ValueError:
            return None
    
    def search_by_id(self, courses_list, course_id):
        for course in courses_list:
            if hasattr(course, 'course_id') and course.course_id == course_id:
                return course
        return None
    
    def add_course(self, courses_list, course_id, course_name, description='', credits=None, save_func=None):
        # Check if course_id already exists
        course_list = courses_list.to_list() if hasattr(courses_list, 'to_list') else courses_list
        temp_course = Course('temp', 'temp')
        if temp_course.search_by_id(course_list, course_id):
            return False, "Course with ID already exists"
        
        course = Course(course_id, course_name, description, credits)
        courses_list.append(course)
        
        if save_func:
            save_func()
        
        return True, "Course added successfully"
    
    def delete_course(self, courses_list, course_id, save_func=None):
        course_list = courses_list.to_list() if hasattr(courses_list, 'to_list') else courses_list
        temp_course = Course('temp', 'temp')
        course = temp_course.search_by_id(course_list, course_id)
        if not course:
            return False, "Course not found"
        
        if hasattr(courses_list, 'delete'):
            courses_list.delete(course_id, 'course_id')
        
        if save_func:
            save_func()
        
        return True, "Course deleted successfully"
    
    def modify_course(self, courses_list, course_id, course_name=None, description=None, credits=None, save_func=None):
        course_list = courses_list.to_list() if hasattr(courses_list, 'to_list') else courses_list
        temp_course = Course('temp', 'temp')
        course = temp_course.search_by_id(course_list, course_id)
        if not course:
            return False, "Course not found"
        
        course.update_course(course_name=course_name, description=description, credits=credits)
        
        if save_func:
            save_func()
        
        return True, "Course updated successfully"
    
    def view_course(self, courses_list, course_id):
        course_list = courses_list.to_list() if hasattr(courses_list, 'to_list') else courses_list
        temp_course = Course('temp', 'temp')
        course = temp_course.search_by_id(course_list, course_id)
        if course:
            course.display_courses()
            return True
        return False

