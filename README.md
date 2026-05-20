# Student Management System (CLI)

This is a simple **command-line student management system** written in Python.  
It allows users to add students, store course and grade information, view records, and delete students or courses using a text file database.

---

## Features

- Add a new student with course and grade information
- Prevent duplicate student numbers
- Calculate weighted average (midterm 40%, final 60%)
- Assign letter grades (AA, BB, CC, etc.)
- Display all student records
- Delete a specific student by student number
- Delete a specific course from a student
- Delete all student records
- File-based storage (`student.txt`)

---

## Grade System

| Average Range | Letter Grade | Status  |
|--------------|-------------|---------|
| 0 - 34       | FF          | Failed  |
| 35 - 44      | DD          | Passed  |
| 45 - 54      | DC          | Passed  |
| 55 - 69      | CC          | Passed  |
| 70 - 84      | BB          | Passed  |
| 85 - 99      | AA          | Passed  |

---

## How to Run

1. Make sure you have Python installed (3.10+ recommended)
2. Save the script as `main.py`
3. Run the program:

```bash
python main.py
```

## File Structure

- student.txt              # Stores all student records automatically
- Student_manager.py       # Main program file

## Notes

- Student data is stored in a plain text file (student.txt)
- Each student record is appended line by line
- Student numbers must be unique
- Input validation is applied for grades (0–100 range)

## Future Improvements

- Replace text file storage with JSON or database
- Improve course deletion logic
- Add update/edit student feature
- Add search functionality
- Refactor code into functions

## Author

- Created with Python for learning purposes.