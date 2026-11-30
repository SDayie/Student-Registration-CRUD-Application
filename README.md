# Student Registration CRUD Application

A simple web application built with **Python Flask** and **SQLite** that allows users to register, log in, and manage student records.

## Features

### User Authentication
- Register with a username and password
- Login and logout
- Passwords are stored using **MD5 hashing**
- Login checks the username and hashed password

### Student Management

Users can register students with:
- Student name
- Course
- Country

The application supports **CRUD** operations:

- **Create** – Register a student
- **Read** – View registered students
- **Update** – Edit student information
- **Delete** – Delete a student

Example:

```text
Registered Students

1. John Smith
   Course: Health Informatics
   Country: Ghana
   [EDIT] [DELETE]

2. Mary Mensah
   Course: Computer Science
   Country: Germany
   [EDIT] [DELETE]
