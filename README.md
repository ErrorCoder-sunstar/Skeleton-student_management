# 🎓 Sunstar Student Management System

A Python command-line application for managing student records. This project allows users to add, view, update, and delete student information while preventing duplicate student IDs.

It is designed as a beginner-friendly project to practice Python programming fundamentals such as lists, dictionaries, loops, conditional statements, and CRUD (Create, Read, Update, Delete) operations.

---

## 📌 Features

- ➕ Add new student records
- 👀 View student details using Student ID
- ✏️ Update student information
  - Student Name
  - Student ID
  - Student Age
- 🗑️ Delete student records
- 🚫 Prevent duplicate Student IDs
- 📋 Menu-driven command-line interface

---

## 🛠️ Technologies Used

- Python 3
- Lists
- Dictionaries
- Functions
- Loops
- Conditional Statements
- CRUD Operations

---

## 📂 Project Structure

```
Sunstar-Student-Management-System/
│── main.py
└── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Sunstar-Student-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Sunstar-Student-Management-System
```

### 3. Run the application

```bash
python main.py
```

---

## 📋 Main Menu

```
1. Add New Student Detail
2. View Student Details
3. Update Student Details
4. Delete Student Data
5. Exit
```

---

## 📖 Student Record Structure

Each student is stored as a dictionary.

```python
{
    "name": "John",
    "id": 101,
    "age": 20
}
```

All student records are stored inside a list.

---

## 💻 Example

```
Welcome to Ben's Student Management System

1. Add New Student Detail
2. View Student Details
3. Update Student Details
4. Delete Student Data
5. Exit

Enter Your Choice: 1

Enter Student Name: Alice
Enter Student ID: 101
Enter Student Age: 20

Added Successfully
```

---

## 🎯 Learning Objectives

This project demonstrates:

- User Input Handling
- Lists and Dictionaries
- CRUD Operations
- Searching Data
- Updating Records
- Deleting Records
- Duplicate Data Validation
- Nested Loops
- Conditional Statements

---

## ⚠️ Current Limitations

- Data is stored only in memory.
- Student records are lost when the application closes.
- No file or database storage.
- Limited input validation.
- Duplicate checking is performed only for Student IDs.

---

## 🚀 Future Improvements

- 💾 Save records in JSON or CSV files.
- 🗄️ Store data using SQLite or MySQL.
- 🔍 Search students by name.
- 📊 Display all students in a formatted table.
- 📅 Store admission date.
- 📚 Add department, semester, and marks.
- 🧮 Calculate GPA automatically.
- 🔐 User authentication.
- 🖥️ GUI version using Tkinter or CustomTkinter.
- 🌐 Web version using Flask or Django.

---

## 👨‍💻 Author

**Benedict Sunny Paul**

Built as part of my Python learning journey to strengthen my understanding of data structures, CRUD operations, and problem-solving.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
