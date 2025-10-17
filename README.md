# Student Management System - OOP Practice

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)
![OOP](https://img.shields.io/badge/Paradigm-OOP-orange.svg)
![Education](https://img.shields.io/badge/Type-Educational-purple.svg)

A comprehensive Python project demonstrating Object-Oriented Programming (OOP) concepts and Python data structures including lists, tuples, sets, and dictionaries.

## 📋 Project Overview

This project implements a student management system that showcases:
- Class definition and object creation
- Instance methods and attributes
- Python data structures (lists, tuples, sets, dictionaries)
- Exception handling
- Regular expressions for validation
- Data analysis and statistics

## 🎯 Learning Objectives

- Practice creating Python classes with attributes and methods
- Work with OOP concepts in Python
- Manipulate common Python data types (lists, tuples, sets, dictionaries)
- Implement data validation using regular expressions
- Handle exceptions properly

## 📁 Project Structure

```
OO-Python/
├── student_management.py    # Main script with all implementations
└── README.md               # Project documentation
```

## 🚀 How to Run

1. Ensure Python 3.x is installed on your system
2. Navigate to the project directory
3. Run the script:

```bash
python student_management.py
```

## 📝 Features Implemented

### Part 1: Class Definition
✅ **Student Class** with:
- Attributes: `name`, `email`, `grades`
- Methods:
  - `add_grade(grade)` - Adds a grade to the grades list
  - `average_grade()` - Returns the average of all grades
  - `display_info()` - Prints student information
  - `grades_tuple()` - Returns grades as an immutable tuple

### Part 2: Working with Objects
✅ Created 3 student objects with different data
✅ Added 2 new grades to each student
✅ Displayed information and average grades

### Part 3: Dictionary & Set Integration
✅ Created `student_dict` mapping emails to Student objects
✅ Implemented `get_student_by_email()` function with safe `.get()` usage
✅ Created set of all unique grades across students

### Part 4: Tuple Practice
✅ Added `grades_tuple()` method to return grades as tuple
✅ Demonstrated tuple immutability with try/except handling

### Part 5: List Operations
✅ Used `.pop()` to remove last grade from each student
✅ Accessed first and last grades using indexing
✅ Used `len()` to count grades per student

### Part 6: Bonus Features
✅ Email validation using regular expressions (name@domain.com format)
✅ Counted grades above 90 across all students
✅ Added statistical analysis (percentage of high grades)

## 💡 Key Concepts Demonstrated

### Object-Oriented Programming
- Class definition with `__init__` constructor
- Instance attributes and methods
- Encapsulation of data and behavior
- Docstrings for documentation

### Python Data Structures

**Lists** (Mutable):
- Dynamic grade storage
- Methods: `.append()`, `.pop()`
- Indexing: `[0]` (first), `[-1]` (last)
- Built-in: `len()`, `sum()`

**Tuples** (Immutable):
- Converting lists to tuples
- Demonstrating immutability
- Exception handling for modification attempts

**Sets** (Unique values):
- Collecting unique grades
- `.update()` method for bulk additions
- Automatic duplicate removal

**Dictionaries** (Key-value pairs):
- Mapping emails to Student objects
- Safe retrieval with `.get()` method
- Iterating with `.values()`

### Additional Features
- Regular expressions (`re` module) for pattern matching
- List comprehensions for filtering
- Exception handling with try/except
- Formatted string output (f-strings)

## 📊 Sample Output

The script demonstrates all features with detailed output showing:
- Student creation and grade additions
- Information display with calculated averages
- Dictionary and set operations
- Tuple immutability demonstration
- List manipulation results
- Email validation results
- Statistical analysis of grades

## 🔧 Code Quality

- Comprehensive docstrings for all classes and functions
- Clear variable naming conventions
- Proper error handling
- Well-structured and commented code
- PEP 8 compliant formatting

## 📚 Technologies Used

- **Python 3.x**
- **Standard Library Modules:**
  - `re` - Regular expression operations

## 🎓 Educational Value

This project is ideal for:
- Learning Python OOP fundamentals
- Understanding Python data structures
- Practicing clean code principles
- Preparing for Python interviews
- Building foundational programming skills

## 👨‍💻 Author

**Austin Carlson** - #growthwithcoding

- 🌐 Website: [growthwithcoding.com](http://growthwithcoding.com)
- 💻 GitHub: [@growthwithcoding](https://github.com/growthwithcoding)
- 📚 Learning through practical application and code

## 📄 License

This project is for educational purposes.

---

**Note:** This project demonstrates best practices in Python programming including proper documentation, error handling, and code organization.
