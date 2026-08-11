import csv
import os


# ============================================================
# STUDENT RECORD MANAGEMENT SYSTEM
# ============================================================

class Student:
    """Represents a student record."""

    def __init__(self, roll_no, name, course, marks):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        self.marks = marks

    def to_dict(self):
        """Convert student object into a dictionary."""
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "course": self.course,
            "marks": self.marks
        }


class StudentManager:
    """Manages student records and CSV file operations."""

    def __init__(self, filename="students.csv"):
        self.filename = filename
        self.students = []
        self.load_students()

    # --------------------------------------------------------
    # LOAD STUDENTS
    # --------------------------------------------------------

    def load_students(self):
        """Load student records from CSV file."""

        self.students = []

        if not os.path.exists(self.filename):
            return

        try:
            with open(
                self.filename,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                for row in reader:
                    student = Student(
                        row["roll_no"],
                        row["name"],
                        row["course"],
                        float(row["marks"])
                    )

                    self.students.append(student)

        except (OSError, ValueError, csv.Error) as error:
            print(f"Error loading records: {error}")

    # --------------------------------------------------------
    # SAVE STUDENTS
    # --------------------------------------------------------

    def save_students(self):
        """Save student records to CSV file."""

        try:
            with open(
                self.filename,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                fieldnames = [
                    "roll_no",
                    "name",
                    "course",
                    "marks"
                ]

                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                writer.writeheader()

                for student in self.students:
                    writer.writerow(student.to_dict())

        except OSError as error:
            print(f"Error saving records: {error}")

    # --------------------------------------------------------
    # ADD STUDENT
    # --------------------------------------------------------

    def add_student(self, student):
        """Add a new student."""

        for existing_student in self.students:

            if existing_student.roll_no == student.roll_no:
                raise ValueError(
                    "Roll number already exists."
                )

        self.students.append(student)
        self.save_students()

    # --------------------------------------------------------
    # VIEW STUDENTS
    # --------------------------------------------------------

    def view_students(self):
        """Display all student records."""

        if not self.students:
            print("\nNo student records found.")
            return

        print("\n")
        print("=" * 75)
        print(
            f"{'Roll No':<12}"
            f"{'Name':<22}"
            f"{'Course':<25}"
            f"{'Marks':<10}"
        )
        print("=" * 75)

        for student in self.students:

            print(
                f"{student.roll_no:<12}"
                f"{student.name:<22}"
                f"{student.course:<25}"
                f"{student.marks:<10.2f}"
            )

        print("=" * 75)

    # --------------------------------------------------------
    # SEARCH STUDENT
    # --------------------------------------------------------

    def search_student(self, roll_no):
        """Search student by roll number."""

        for student in self.students:

            if student.roll_no == roll_no:
                return student

        return None

    # --------------------------------------------------------
    # UPDATE STUDENT
    # --------------------------------------------------------

    def update_student(
        self,
        roll_no,
        name,
        course,
        marks
    ):
        """Update an existing student."""

        student = self.search_student(roll_no)

        if student is None:
            return False

        student.name = name
        student.course = course
        student.marks = marks

        self.save_students()

        return True

    # --------------------------------------------------------
    # DELETE STUDENT
    # --------------------------------------------------------

    def delete_student(self, roll_no):
        """Delete a student record."""

        student = self.search_student(roll_no)

        if student is None:
            return False

        self.students.remove(student)

        self.save_students()

        return True


# ============================================================
# INPUT VALIDATION FUNCTIONS
# ============================================================

def get_roll_number():
    """Get valid roll number."""

    while True:

        roll_no = input(
            "Enter roll number: "
        ).strip()

        if not roll_no:
            print("Roll number cannot be empty.")
            continue

        return roll_no


def get_name():
    """Get valid student name."""

    while True:

        name = input(
            "Enter student name: "
        ).strip()

        if not name:
            print("Name cannot be empty.")
            continue

        return name


def get_course():
    """Get valid course name."""

    while True:

        course = input(
            "Enter course: "
        ).strip()

        if not course:
            print("Course cannot be empty.")
            continue

        return course


def get_marks():
    """Get valid marks between 0 and 100."""

    while True:

        try:

            marks = float(
                input("Enter marks (0-100): ")
            )

            if marks < 0 or marks > 100:

                raise ValueError(
                    "Marks must be between 0 and 100."
                )

            return marks

        except ValueError as error:

            print(
                f"Invalid input: {error}"
            )


# ============================================================
# ADD STUDENT FUNCTION
# ============================================================

def add_student(manager):

    print("\n")
    print("-" * 50)
    print("              ADD STUDENT")
    print("-" * 50)

    roll_no = get_roll_number()
    name = get_name()
    course = get_course()
    marks = get_marks()

    student = Student(
        roll_no,
        name,
        course,
        marks
    )

    try:

        manager.add_student(student)

        print("\nStudent added successfully!")

    except ValueError as error:

        print(f"\nError: {error}")


# ============================================================
# VIEW STUDENTS FUNCTION
# ============================================================

def view_students(manager):

    print("\n")
    print("-" * 50)
    print("             ALL STUDENTS")
    print("-" * 50)

    manager.view_students()


# ============================================================
# SEARCH STUDENT FUNCTION
# ============================================================

def search_student(manager):

    print("\n")
    print("-" * 50)
    print("             SEARCH STUDENT")
    print("-" * 50)

    roll_no = get_roll_number()

    student = manager.search_student(roll_no)

    if student:

        print("\nStudent Found!")
        print("=" * 40)

        print(
            f"Roll Number : {student.roll_no}"
        )

        print(
            f"Name        : {student.name}"
        )

        print(
            f"Course      : {student.course}"
        )

        print(
            f"Marks       : {student.marks:.2f}"
        )

        print("=" * 40)

    else:

        print("\nStudent not found.")


# ============================================================
# UPDATE STUDENT FUNCTION
# ============================================================

def update_student(manager):

    print("\n")
    print("-" * 50)
    print("             UPDATE STUDENT")
    print("-" * 50)

    roll_no = get_roll_number()

    student = manager.search_student(roll_no)

    if student is None:

        print("\nStudent not found.")
        return

    print("\nEnter new details:")

    name = get_name()
    course = get_course()
    marks = get_marks()

    success = manager.update_student(
        roll_no,
        name,
        course,
        marks
    )

    if success:

        print(
            "\nStudent updated successfully!"
        )

    else:

        print(
            "\nUnable to update student."
        )


# ============================================================
# DELETE STUDENT FUNCTION
# ============================================================

def delete_student(manager):

    print("\n")
    print("-" * 50)
    print("             DELETE STUDENT")
    print("-" * 50)

    roll_no = get_roll_number()

    student = manager.search_student(roll_no)

    if student is None:

        print("\nStudent not found.")
        return

    print("\nStudent Details:")
    print(
        f"Name   : {student.name}"
    )
    print(
        f"Course : {student.course}"
    )
    print(
        f"Marks  : {student.marks:.2f}"
    )

    confirmation = input(
        "\nAre you sure you want to delete "
        "this student? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        if manager.delete_student(roll_no):

            print(
                "\nStudent deleted successfully!"
            )

        else:

            print(
                "\nUnable to delete student."
            )

    else:

        print("\nDelete operation cancelled.")


# ============================================================
# MENU
# ============================================================

def display_menu():

    print("\n")
    print("=" * 60)
    print("       STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 60)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    print("=" * 60)


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    manager = StudentManager()

    print("\n")
    print("*" * 60)
    print("     WELCOME TO STUDENT RECORD MANAGEMENT SYSTEM")
    print("*" * 60)

    while True:

        display_menu()

        choice = input(
            "Enter your choice (1-6): "
        ).strip()

        if choice == "1":

            add_student(manager)

        elif choice == "2":

            view_students(manager)

        elif choice == "3":

            search_student(manager)

        elif choice == "4":

            update_student(manager)

        elif choice == "5":

            delete_student(manager)

        elif choice == "6":

            print("\n")
            print("=" * 60)
            print(
                "Thank you for using the Student "
                "Record Management System!"
            )
            print("=" * 60)

            break

        else:

            print(
                "\nInvalid choice!"
            )

            print(
                "Please enter a number between 1 and 6."
            )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":
    main()