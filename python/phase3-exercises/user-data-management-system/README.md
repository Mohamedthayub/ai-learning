# 👥 User Data Management System

### A Python-based CRUD application using JSON file storage.

A simple command-line application designed to manage user records without requiring a database. It uses Python dictionaries, lists, and JSON file handling to perform essential user management operations.

---

## 📌 About the Project

The **User Data Management System** is a beginner-friendly Python project that demonstrates how to build a basic data management application using JSON as a local storage solution.

Users can create, view, search, update, and delete records through an interactive command-line interface.

The application maintains user records in a JSON file, ensuring that data persists even after the program is closed.

---

## ✨ Features

| Feature | Description |
|:---|:---|
| ➕ Add User | Register a new user with personal information. |
| 📋 View Users | Display all registered users. |
| 🔍 Find User | Retrieve a user using their unique ID. |
| ✏️ Update User | Modify existing user information. |
| 🗑️ Delete User | Remove a user from the system. |
| 🔎 Search Users | Find users using their names. |
| 🔢 Count Users | Display the total number of registered users. |
| 🆔 Unique IDs | Automatically generate unique user IDs. |

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/Storage-JSON-orange?logo=json&logoColor=white)
![Status](https://img.shields.io/badge/Project-Learning%20Project-success)

**Technologies and concepts:**
- Python 3
- JSON
- File Handling
- Lists and Dictionaries
- Functions
- Exception Handling
- Input Validation

---

## 📂 Project Structure

```text
user-management-system/
│
├── main.py             # Application entry point
├── user_manager.py     # User management operations
├── users.json          # Local JSON data storage
│
└── README.md           # Project documentation
```

---

## ⚙️ How It Works

The application follows a simple data management workflow:

```text
       ┌───────────────────┐
       │       Start       │
       └─────────┬─────────┘
                 │
                 ▼
       ┌───────────────────┐
       │ Display Main Menu │
       └─────────┬─────────┘
                 │
                 ▼
       ┌───────────────────┐
       │  Select Operation │
       └─────────┬─────────┘
                 │
       ┌─────────┴──────────┐
       │                   │
       ▼                   ▼
 ┌───────────┐       ┌────────────┐
 │ Read Data │       │ Modify Data│
 └─────┬─────┘       └─────┬──────┘
       │                   │
       │                   ▼
       │            ┌────────────┐
       │            │ Save JSON  │
       │            └─────┬──────┘
       │                   │
       └─────────┬─────────┘
                 │
                 ▼
       ┌───────────────────┐
       │ Return to Main Menu│
       └───────────────────┘
```

---

## 📊 User Data Structure

Each user record contains the following information:

| Field | Type | Example |
|:---|:---|:---|
| ID | Integer | 1 |
| Name | String | Mohamed |
| Email | String | mohamed@example.com |
| Age | Integer | 23 |
| Role | String | Developer |

### Sample JSON Data

```json
[
    {
        "id": 1,
        "name": "Mohamed",
        "email": "mohamed@example.com",
        "age": 23,
        "role": "Developer"
    },
    {
        "id": 2,
        "name": "Ahmed",
        "email": "ahmed@example.com",
        "age": 25,
        "role": "Designer"
    }
]
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- Git

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project

```bash
cd user-management-system
```

### 3. Run the application

```bash
python main.py
```

---

## 🖥️ Application Menu

```text
========================================
       USER DATA MANAGEMENT SYSTEM
========================================

1. Add User
2. View All Users
3. Find User by ID
4. Update User
5. Delete User
6. Search Users by Name
7. Count Total Users
8. Exit

========================================
Enter your choice:
```

---

## 🛡️ Error Handling & Validation

The application is designed to handle common input and file-related errors.

| Scenario | Expected Behavior |
|:---|:---|
| JSON file doesn't exist | Initialize an empty user list. |
| Empty JSON file | Handle it as an empty dataset. |
| Invalid JSON | Display an appropriate error. |
| Duplicate email | Prevent duplicate registration. |
| Invalid age | Request valid numeric input. |
| User ID not found | Display a user-not-found message. |
| Empty name | Reject empty input. |
| Delete nonexistent user | Display an appropriate error. |

---

## 🧠 Key Learning Outcomes

By building this project, I practised:

- Working with Python lists and dictionaries.
- Reading and writing JSON files using `json.load()` and `json.dump()`.
- Implementing CRUD operations.
- Organizing code using functions and modules.
- Handling exceptions using `try-except`.
- Validating user input.
- Managing persistent data without a database.

---

## 🔮 Future Improvements

- [ ] Implement user authentication.
- [ ] Add password hashing.
- [ ] Add sorting and filtering.
- [ ] Implement pagination.
- [ ] Add role-based access control.
- [ ] Replace JSON storage with SQLite or MongoDB.
- [ ] Build a REST API using FastAPI.

---

## 🎯 Project Objective

The goal of this project is to strengthen Python fundamentals through practical implementation of a real-world data management workflow.

It serves as a foundation for understanding how backend applications manage, retrieve, update, and persist data.

---

## 👨‍💻 Author

**Mohamed Mohideen Thayub**

Software Engineer | MERN Stack Developer | Backend Development Enthusiast

---

⭐ If you find this project useful, consider giving it a star!