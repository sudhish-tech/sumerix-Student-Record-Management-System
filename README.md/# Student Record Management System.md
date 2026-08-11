# Student Record Management System

## Python Programming Internship – Task 2

A simple **Student Record Management System** developed using Python. The application allows users to add, view, search, update, and delete student records. Student information is stored permanently in a CSV file.

---

## 📌 Project Overview

The Student Record Management System is a menu-driven command-line application developed as part of **Python Programming Internship Task 2**.

The project demonstrates:

* Python Data Structures
* File Handling
* CSV File Handling
* Exception Handling
* Object-Oriented Programming (OOP)
* CRUD Operations
* Input Validation

The system provides a simple way to manage student information efficiently.

---

## 🎯 Objectives

The main objectives of this project are:

* Add student records
* View all student records
* Search students using roll number
* Update existing student records
* Delete student records
* Store records permanently in a CSV file
* Handle invalid user input
* Apply Object-Oriented Programming concepts
* Build a menu-driven Python application

These features correspond to the Student Record Management System requirements in Task 2.

---

## ✨ Features

### 1. Add Student

Users can add a new student by entering:

* Roll Number
* Student Name
* Course
* Marks

The system checks for duplicate roll numbers before saving.

### 2. View All Students

Displays all student records in a formatted table.

### 3. Search Student

Searches for a student using their roll number.

### 4. Update Student

Allows users to update:

* Student name
* Course
* Marks

### 5. Delete Student

Allows users to remove an existing student record after confirmation.

### 6. CSV File Storage

All student records are stored in:

```text
students.csv
```

The data remains available even after closing the application.

### 7. Exception Handling

The application handles invalid inputs such as:

* Empty values
* Invalid marks
* Marks outside the range 0–100
* Duplicate roll numbers
* File-related errors

---

## 🛠️ Technologies Used

| Technology         | Purpose                 |
| ------------------ | ----------------------- |
| Python 3           | Application development |
| CSV                | Student record storage  |
| OOP                | Program structure       |
| Exception Handling | Error management        |
| VS Code            | Development environment |
| Git                | Version control         |
| GitHub             | Project hosting         |

The internship task specifies Python 3.12+, Visual Studio Code, Git, and GitHub as the primary tools.

---

## 📁 Project Structure

```text
Student-Record-Management-System/
│
├── main.py
├── students.csv
└── README.md
```

### `main.py`

Contains the complete Student Record Management System, including:

* `Student` class
* `StudentManager` class
* Input validation
* CRUD operations
* CSV file handling
* Exception handling
* Main menu

### `students.csv`

Stores student records permanently.

Example:

```csv
roll_no,name,course,marks
101,Arun,Python,85.0
102,Ravi,Data Science,90.0
```

### `README.md`

Contains project documentation, installation instructions, usage instructions, features, and project structure.

---

## 💻 Installation

### Step 1: Install Python

Install **Python 3.12 or later**.

Check the installed version:

```bash
python --version
```

You should see something similar to:

```text
Python 3.12.x
```

### Step 2: Clone the Repository

Clone the GitHub repository:

```bash
git clone https://github.com/YOUR-USERNAME/Student-Record-Management-System.git
```

Move into the project directory:

```bash
cd Student-Record-Management-System
```

### Step 3: Run the Program

Run:

```bash
python main.py
```

No external Python packages are required because the application uses Python's built-in functionality.

---

## ▶️ Usage

After running the program, the following menu appears:

```text
============================================================
       STUDENT RECORD MANAGEMENT SYSTEM
============================================================
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
============================================================
Enter your choice (1-6):
```

### Add Student

Select:

```text
1
```

Then enter the required information.

Example:

```text
Enter roll number: 101
Enter student name: Arun
Enter course: Python
Enter marks (0-100): 85
```

Output:

```text
Student added successfully!
```

### View Students

Select:

```text
2
```

The application displays all available records.

### Search Student

Select:

```text
3
```

Enter the roll number:

```text
Enter roll number: 101
```

The matching student record will be displayed.

### Update Student

Select:

```text
4
```

Enter the student's roll number and provide the new information.

### Delete Student

Select:

```text
5
```

Enter the roll number and confirm the deletion.

### Exit

Select:

```text
6
```

The application closes safely.

---

## 🧱 Object-Oriented Design

The project uses two main classes.

### Student

The `Student` class represents an individual student.

Attributes:

```text
roll_no
name
course
marks
```

Methods:

```text
__init__()
to_dict()
```

### StudentManager

The `StudentManager` class manages student records.

Main methods:

```text
load_students()
save_students()
add_student()
view_students()
search_student()
update_student()
delete_student()
```

This follows the Task 2 requirement to use classes, objects, constructors, methods, encapsulation, and basic OOP design.

---

## 🔄 CRUD Operations

The application supports all four basic CRUD operations:

| Operation | Function              |
| --------- | --------------------- |
| Create    | Add Student           |
| Read      | View / Search Student |
| Update    | Update Student        |
| Delete    | Delete Student        |

---

## 💾 Data Persistence

Student information is stored in a CSV file.

The application automatically:

1. Reads existing records when it starts.
2. Updates the records when a student is added.
3. Updates the records when a student is modified.
4. Updates the records when a student is deleted.
5. Saves the updated data back to `students.csv`.

This provides persistent file storage as required by the project.

---

## ⚠️ Exception Handling

The project uses Python exception handling to prevent unexpected crashes.

Examples include:

```python
try:
    marks = float(input("Enter marks: "))
except ValueError:
    print("Invalid input.")
```

The program also handles file-related errors while reading and writing the CSV file.

---

## 🔐 Input Validation

The application validates:

* Roll number
* Student name
* Course
* Marks
* Duplicate roll numbers
* Menu selection

Marks must be within:

```text
0 - 100
```

---

## 📊 Sample Output

```text
****************************************************
     WELCOME TO STUDENT RECORD MANAGEMENT SYSTEM
****************************************************

============================================================
       STUDENT RECORD MANAGEMENT SYSTEM
============================================================
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
============================================================

Enter your choice (1-6): 1

Enter roll number: 101
Enter student name: Arun
Enter course: Python
Enter marks (0-100): 85

Student added successfully!
```

---

## 📚 Concepts Demonstrated

This project demonstrates the following Python concepts:

* Classes
* Objects
* Constructors
* Instance methods
* Lists
* Dictionaries
* Strings
* File handling
* CSV handling
* Exception handling
* Input validation
* CRUD operations
* Modular programming concepts
* Clean coding practices

These are the major learning areas identified in the Task 2 document.

---

## 📈 Future Enhancements

The project can be extended with:

* Automatic student ID generation
* Search by student name
* Search by course
* Sorting by marks
* Grade calculation
* Attendance tracking
* JSON backup and restore
* Report generation
* Record timestamps
* Database integration
* Graphical user interface

These enhancement ideas are also suggested in the internship task documentation.

---

## 🎓 Learning Outcome

By completing this project, I gained practical experience in:

* Python data structures
* File handling
* CSV data management
* Exception handling
* Object-Oriented Programming
* CRUD operations
* Input validation
* Command-line application development
* Git and GitHub

The task describes these skills as a transition from simple scripts toward maintainable software applications.

---

## 👨‍💻 Author

**Sam Sudhish**

Python Programming Internship
Task 2 – Student Record Management System

---

## 📜 License

This project was created for educational and internship purposes.
