# Student Course Registration System

## Project Overview

This Python program simulates a **student course registration system** that allows:

- Secure login for students and an admin
- Course management by the administrator
- Course registration and dropping by students
- Reporting features for both roles

It demonstrates fundamental programming concepts including:

- Object-Oriented Programming (OOP)
- Functions and modular code structure
- Input validation and error handling
- Use of dictionaries and lists for data management

---

## Features

### User Authentication
- Predefined users with ID and password
- Admin login:  
  - **ID:** `admin`  
  - **Password:** `password`
- Example student logins:
  - `student1 / pass123`
  - `student2 / mypassword`

### Admin Capabilities
- Add new courses
- Update existing course details
- Remove courses
- Search courses by ID or title
- View all courses
- Generate reports:
  - View all students in a course
  - View all courses a student is registered in
  - View all student login credentials

### Student Capabilities
- Register for available courses (with capacity limits)
- Drop courses
- View own registered courses
- View all available courses

### Shared Reports
- List of all courses with capacity and enrollment status

---

## Design Highlights

- **Modular Design:** The program is split into functions for each major feature
- **Encapsulation:** Student and Course data are encapsulated in classes
- **Input Validation:** All inputs are checked for correctness and consistency
- **Exception Handling:** Used to prevent crashes and handle invalid user actions
- **Scalability:** User and course data stored in dictionaries for fast access

---

## Project Structure

