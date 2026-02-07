# 🚀 HR & Payroll Management System (CLI-Based)

A robust, Object-Oriented HR and Payroll management system built with **Python** and **SQLite3**. This project was designed to handle employee records, automated attendance tracking, and dynamic salary calculations.

---

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [System Architecture](#system-architecture)
- [Database Schema](#database-schema)
- [Core Features](#core-features)
- [Security Implementation](#security-implementation)
- [Installation & Usage](#installation--usage)

---

## 📖 Project Overview
This system serves as a bridge between administrative management and employee self-service. It automates the calculation of working hours and payroll while ensuring data persistence through an integrated SQL database.

## 🏗️ System Architecture
The project follows **Object-Oriented Programming (OOP)** principles, organized into four primary classes:

1. **`Employee`**: Handles CRUD operations (Create, Update, Delete) for employee records.
2. **`User`**: Manages authentication and session states (Login/Logout).
3. **`Attendance`**: Logic for recording precise timestamps and validating check-in/out sequences.
4. **`Payroll`**: An analytical engine that processes attendance logs to calculate total hours and final monthly salaries.



---

## 🗄️ Database Schema
The system utilizes **SQLite3** with relational integrity (Foreign Keys). 

| Table | Purpose |
| :--- | :--- |
| **`employee`** | Stores personal info, job titles, and hire dates. |
| **`user`** | Stores credentials and access roles (Admin/Employee). |
| **`attendance`** | Logs every entry/exit with precise `YYYY-MM-DD HH:MM:SS` timestamps. |
| **`payroll`** | Stores monthly financial records and deductions. |



---

## ✨ Core Features
- **Dynamic Attendance Logic**: Prevents double check-ins or checking out without a prior entry.
- **Smart Payroll Engine**: 
    - Automatically calculates hours from raw timestamps.
    - Supports **Overtime** logic (threshold: 176 hours).
    - Includes bonus and deduction handling.
- **Role-Based Access Control (RBAC)**: Admins can modify the database, while Employees are restricted to personal attendance and salary views.

---

## 🔒 Security Implementation
As an aspiring **Cybersecurity Engineer**, I implemented several security-first practices:
- **Parameterized Queries**: Used `?` placeholders to prevent **SQL Injection (SQLi)** attacks.
- **Validation Logic**: State-checking in the `Attendance` class to prevent data corruption/logic flaws.
- **Credential Separation**: Administrative tasks require a secondary password verification even if the user is logged in.

> **Roadmap Note:** Future versions will implement **Password Hashing (Bcrypt/SHA-256)** and **Input Sanitization** for enhanced security.

---

## 🖥️ Sample Output
```text
--- Payroll Report ---
Employee ID: 10
Total Hours Worked: 184.2 hrs
Overtime detected!
Bonus applied: 500 EGP
Final Calculated Salary: 9710.0 EGP
----------------------