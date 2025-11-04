"""
Grades class implementation
"""


class Grades:
    def __init__(self, grade_id=None, grade=None, mark=None):
        self.grade_id = grade_id
        self.grade = grade
        self.mark = mark
    
    def display_grade_report(self):
        print(f"Grade ID: {self.grade_id}")
        print(f"Grade: {self.grade}")
        print(f"Mark: {self.mark}")
        print("-" * 50)
    
    def add_grade(self, grade_id, grade, mark):
        self.grade_id = grade_id
        self.grade = grade
        self.mark = mark
    
    def delete_grade(self):
        self.grade_id = None
        self.grade = None
        self.mark = None
    
    def modify_grade(self, grade=None, mark=None):
        if grade is not None:
            self.grade = grade
        if mark is not None:
            self.mark = mark
    
    def to_dict(self):
        return {
            'grade_id': self.grade_id or '',
            'grade': self.grade or '',
            'marks': self.mark or ''
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            grade_id=data.get('grade_id', ''),
            grade=data.get('grade', ''),
            mark=data.get('mark', '')
        )
    
    def validate_grade(self, grade):
        if grade is None or grade == '':
            return None
        valid_grades = ['A', 'B', 'C', 'D', 'F', 'A+', 'A-', 'B+', 'B-', 'C+', 'C-', 'D+', 'D-']
        if grade.upper() in [g.upper() for g in valid_grades]:
            return grade.upper()
        return grade

