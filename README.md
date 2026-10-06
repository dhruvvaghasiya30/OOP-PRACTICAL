# OOP-PRACTICAL

A comprehensive collection of Object-Oriented Programming (OOP) laboratory practicals implemented in C++. This repository contains structured source code, detailed explanations, and terminal execution outputs for each practical assignment.

---

## 📑 Table of Contents

- [Overview](#overview)
- [Repository Structure](#repository-structure)
- [Practicals](#practicals)
  - [Practical 1: Digital Book Inventory System](#practical-1-digital-book-inventory-system)
  - [Practical 2: College Record Digitization System](#practical-2-college-record-digitization-system)
- [Compilation and Execution Guide](#compilation-and-execution-guide)
- [Development Environment](#development-environment)

---

## 📌 Overview

This repository demonstrates fundamental and advanced Object-Oriented Programming paradigms in C++, including:
- **Classes and Objects**
- **Data Encapsulation and Abstraction**
- **Access Specifiers (`private`, `public`)**
- **Arrays of Objects**
- **Member Functions and Const Methods**
- **Interactive Menu-driven Application Design**

---

## 📂 Repository Structure

```text
OOP-PRACTICAL/
├── .vscode/                                    # VS Code configuration for C++ build & debug
│   ├── c_cpp_properties.json                  # IntelliSense and compiler path settings
│   ├── launch.json                            # GDB debugger configuration
│   └── tasks.json                             # Automated g++ build task
├── output/                                     # Screenshots of verified program outputs
│   ├── Practical_01_Output.jpg                # Terminal execution for Practical 1
│   └── Practical_02_Output.jpg                # Terminal execution for Practical 2
├── .gitignore                                  # Excludes binaries (*.exe, *.obj) and cache
├── Practical_01_Book_Inventory_System.cpp     # Source code for Practical 1
├── Practical_02_Student_Record_System.cpp     # Source code for Practical 2
└── README.md                                  # Repository documentation
```

---

## 💻 Practicals

### Practical 1: Digital Book Inventory System

- **Source File**: [`Practical_01_Book_Inventory_System.cpp`](./Practical_01_Book_Inventory_System.cpp)
- **Objective**: Create a class `Book` with attributes to record and display book information in a digital library/store inventory.

#### Key OOP Concepts
- **Class Definition & Data Members**: `title`, `author`, `ISBN`, and `price` encapsulated in the `private` section.
- **Member Functions**: `recordBook()` to read inputs safely and `displayBook()` to present formatted output.
- **Access Control**: Demonstrating data hiding by restricting direct modification of state variables.

#### Sample Terminal Output

```text
===== Digital Book Inventory System =====
Enter Book Title: R.D SHARMA
Enter Author Name: R.D. SHARMA
Enter ISBN: 001
Enter Price: 500

----- Book Information -----
Title : R.D SHARMA
Author : R.D. SHARMA
ISBN : 001
Price : 500
```

#### Output Screenshot
![Practical 1 Output](output/Practical_01_Output.jpg)

---

### Practical 2: College Record Digitization System

- **Source File**: [`Practical_02_Student_Record_System.cpp`](./Practical_02_Student_Record_System.cpp)
- **Objective**: Develop an interactive, menu-driven College Record Digitization System that supports adding students, viewing all records, and searching a student by their unique Roll Number.

#### Key OOP Concepts
- **Array of Objects**: Managing multiple student records dynamically using `Student database[MAX_STUDENTS]`.
- **Encapsulation & Accessors**: Private attributes (`rollNumber`, `name`, `course`, `admissionYear`) with public getter `getRollNumber()`.
- **Const Member Functions**: `displayDetails() const` and `getRollNumber() const` enforcing const-correctness.
- **Search Algorithm**: Linear search implementation through an array of objects to locate records by primary key.
- **Menu-Driven Flow**: `do-while` loop combined with `switch-case` handling user choices with input validation.

#### Sample Terminal Output

```text
=== College Record Digitization System ===

1. Add New Student Record
2. Display All Student Records
3. Search Student by Roll Number
4. Exit
Enter your choice: 1

--- Enter Details for Student 1 ---
Enter Roll Number: 09
Enter Name: omkar
Enter Course: ai ml
Enter Admission Year: 2026
-----------------------------------
Record saved successfully!

1. Add New Student Record
2. Display All Student Records
3. Search Student by Roll Number
4. Exit
Enter your choice: 2

--- Total Student Records ---
Roll Number    : 9
Name           : omkar
Course         : ai ml
Admission Year : 2026
-----------------------------------

1. Add New Student Record
2. Display All Student Records
3. Search Student by Roll Number
4. Exit
Enter your choice: 3

Enter Roll Number to search: 09

--- Record Found ---
Roll Number    : 9
Name           : omkar
Course         : ai ml
Admission Year : 2026
-----------------------------------

1. Add New Student Record
2. Display All Student Records
3. Search Student by Roll Number
4. Exit
Enter your choice: 4

Exiting system. Goodbye!
```

#### Output Screenshot
![Practical 2 Output](output/Practical_02_Output.jpg)

---

## 🚀 Compilation and Execution Guide

### Prerequisites
- **Compiler**: GCC / MinGW (`g++` version 6.3.0 or higher)
- **Platform**: Windows / Linux / macOS

### Compiling and Running via Command Line

#### Practical 1
```bash
# Compile
g++ Practical_01_Book_Inventory_System.cpp -o Practical_01.exe

# Run (Windows)
.\Practical_01.exe
```

#### Practical 2
```bash
# Compile
g++ Practical_02_Student_Record_System.cpp -o Practical_02.exe

# Run (Windows)
.\Practical_02.exe
```

### Running in Visual Studio Code
1. Open the project folder in VS Code.
2. Open any practical `.cpp` file.
3. Click the **Play / Run Code** button in the top-right corner, or press `Ctrl + F5` to compile and run directly in the terminal.

---

## 👤 Author
- **Dhruv Vaghasiya** - [@dhruvvaghasiya30](https://github.com/dhruvvaghasiya30)
