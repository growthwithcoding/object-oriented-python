"""
Student Management System - OOP Practice
Demonstrates classes, objects, and Python data structures
"""

import re


class Student:
    """
    A class to represent a student with grades tracking functionality.
    
    Attributes:
        name (str): Student's full name
        email (str): Student's email address
        grades (list): List of integer grades
    """
    
    def __init__(self, name, email, grades=None):
        """
        Initialize a Student object.
        
        Args:
            name (str): Student's name
            email (str): Student's email
            grades (list, optional): Initial list of grades. Defaults to empty list.
        """
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []
    
    def add_grade(self, grade):
        """
        Add a grade to the student's grades list.
        
        Args:
            grade (int): The grade to add
        """
        self.grades.append(grade)
        print(f"Added grade {grade} for {self.name}")
    
    def average_grade(self):
        """
        Calculate and return the average of all grades.
        
        Returns:
            float: Average grade, or 0 if no grades exist
        """
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        """
        Display the student's information including name, email, and grades.
        """
        print(f"\n{'='*50}")
        print(f"Student Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")
        print(f"{'='*50}")
    
    def grades_tuple(self):
        """
        Return the grades as a tuple (immutable).
        
        Returns:
            tuple: Grades as a tuple
        """
        return tuple(self.grades)


def get_student_by_email(email, student_dict):
    """
    Safely retrieve a student object from the dictionary by email.
    
    Args:
        email (str): The email to search for
        student_dict (dict): Dictionary mapping emails to Student objects
        
    Returns:
        Student or None: Student object if found, None otherwise
    """
    student = student_dict.get(email)
    if student:
        print(f"\nFound student: {student.name}")
        return student
    else:
        print(f"\nNo student found with email: {email}")
        return None


def validate_email(email):
    """
    Validate email format using regular expressions.
    
    Args:
        email (str): Email to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Email pattern: name@domain.com
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def main():
    """
    Main function to demonstrate all OOP concepts and data structure operations.
    """
    print("=" * 60)
    print("STUDENT MANAGEMENT SYSTEM - OOP DEMONSTRATION")
    print("=" * 60)
    
    # ========== PART 1 & 2: Class Definition and Objects ==========
    print("\n### PART 1 & 2: Creating Student Objects ###\n")
    
    # Create 3 student objects with initial grades
    student1 = Student("Alice Johnson", "alice.johnson@example.com", [85, 90, 88])
    student2 = Student("Bob Smith", "bob.smith@example.com", [78, 82, 91])
    student3 = Student("Charlie Brown", "charlie.brown@example.com", [95, 89, 92])
    
    # Add 2 new grades to each student
    print("Adding new grades to students...")
    student1.add_grade(92)
    student1.add_grade(87)
    
    student2.add_grade(85)
    student2.add_grade(88)
    
    student3.add_grade(94)
    student3.add_grade(90)
    
    # Display information for each student
    print("\n### Student Information ###")
    student1.display_info()
    student2.display_info()
    student3.display_info()
    
    # ========== PART 3: Dictionary & Set Integration ==========
    print("\n### PART 3: Dictionary and Set Operations ###\n")
    
    # Create dictionary mapping email to Student objects
    student_dict = {
        student1.email: student1,
        student2.email: student2,
        student3.email: student3
    }
    print("Created student_dict mapping emails to Student objects")
    
    # Test get_student_by_email function
    print("\nTesting get_student_by_email function:")
    get_student_by_email("alice.johnson@example.com", student_dict)
    get_student_by_email("nonexistent@example.com", student_dict)
    
    # Create a set of all unique grades across all students
    all_grades = set()
    for student in student_dict.values():
        all_grades.update(student.grades)
    
    print(f"\nSet of all unique grades across all students:")
    print(f"Unique Grades: {sorted(all_grades)}")
    print(f"Total unique grades: {len(all_grades)}")
    
    # ========== PART 4: Tuple Practice ==========
    print("\n### PART 4: Tuple Practice (Immutability) ###\n")
    
    # Get grades as tuple for student1
    grades_as_tuple = student1.grades_tuple()
    print(f"{student1.name}'s grades as tuple: {grades_as_tuple}")
    
    # Demonstrate tuple immutability
    print("\nDemonstrating tuple immutability:")
    try:
        grades_as_tuple[0] = 100  # type: ignore  # Intentionally raises TypeError
    except TypeError as e:
        print(f"✓ Caught expected error: {type(e).__name__}")
        print(f"  Message: 'tuple' object does not support item assignment")
        print("  Tuples are immutable - cannot change their values!")
    
    # ========== PART 5: List Operations ==========
    print("\n### PART 5: List Operations ###\n")
    
    students = [student1, student2, student3]
    
    # Remove last grade from each student
    print("Removing last grade from each student using .pop():")
    for student in students:
        if student.grades:
            removed_grade = student.grades.pop()
            print(f"  {student.name}: Removed grade {removed_grade}")
    
    # Access and print first and last grade for each student
    print("\nFirst and last grades for each student:")
    for student in students:
        if student.grades:
            first_grade = student.grades[0]
            last_grade = student.grades[-1]
            print(f"  {student.name}: First={first_grade}, Last={last_grade}")
    
    # Print number of grades each student has
    print("\nNumber of grades per student:")
    for student in students:
        print(f"  {student.name}: {len(student.grades)} grades")
    
    # ========== PART 6: Bonus ==========
    print("\n### PART 6: BONUS - Email Validation & Grade Analysis ###\n")
    
    # Validate emails using regular expressions
    print("Email Validation (format: name@domain.com):")
    for student in students:
        is_valid = validate_email(student.email)
        status = "✓ Valid" if is_valid else "✗ Invalid"
        print(f"  {student.email}: {status}")
    
    # Count grades above 90
    grades_above_90 = 0
    all_student_grades = []
    for student in students:
        all_student_grades.extend(student.grades)
        grades_above_90 += sum(1 for grade in student.grades if grade > 90)
    
    print(f"\nGrade Statistics:")
    print(f"  Total grades across all students: {len(all_student_grades)}")
    print(f"  Grades above 90: {grades_above_90}")
    print(f"  Percentage above 90: {(grades_above_90/len(all_student_grades)*100):.1f}%")
    
    # Final summary
    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    print("=" * 60)
    print("\nKey Concepts Demonstrated:")
    print("✓ Class definition with attributes and methods")
    print("✓ Object creation and manipulation")
    print("✓ Dictionary operations (mapping and .get())")
    print("✓ Set operations (unique values)")
    print("✓ Tuple immutability")
    print("✓ List operations (.pop(), indexing, len())")
    print("✓ Regular expressions for validation")
    print("✓ Data analysis and statistics")
    print("=" * 60)


if __name__ == "__main__":
    main()
