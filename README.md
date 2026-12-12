

# IT Support & Complaint Management System

A web-based IT Support and Complaint Management System developed using Python and Django.

## Project Overview

This system helps administrators manage departments, employees, IT team members, and complaints.

Administrators can create complaints and assign them to IT team members. IT Team members can log in, view their assigned complaints, and update their resolution status.

## Features

### Admin Module
- Admin Login and Logout
- Department Management (Add, Edit, Delete)
- Employee Management (Add, Edit, Delete)
- IT Team Management (Add, Edit, Delete)
- Complaint Type Management
- Complaint Description Management
- Create and Assign Complaints to IT Team Members
- Complaint Reports
- Change Password

### IT Team Module
- IT Team Login and Logout
- View Assigned Complaints
- Update Complaint Status
- Edit Profile
- Change Password

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript

## Database

SQLite

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd it_support
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

Admin Login:

http://127.0.0.1:8000/admin-login/

IT Team Login:

http://127.0.0.1:8000/itteam-login/

## Developer

Srikanta Kumar Dash
