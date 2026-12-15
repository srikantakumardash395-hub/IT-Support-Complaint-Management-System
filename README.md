
# IT Support & Complaint Management System

A web-based IT Support and Complaint Management System built using Python and Django. The application helps administrators manage departments, employees, IT team members, and complaints through a centralized dashboard.

## Live Demo

**Live Application:**  
https://it-support-complaint-management-system.onrender.com

**Admin Login:**  
https://it-support-complaint-management-system.onrender.com/admin-login/

**IT Team Login:**  
https://it-support-complaint-management-system.onrender.com/itteam-login/

> Demo access credentials are not published in this repository. Please contact the developer for demonstration access.

## Project Overview

Administrators can manage departments, employees, IT team members, complaint types, and complaints. They can assign complaints to IT team members and monitor their progress.

IT Team members can log in, view their assigned complaints, and update their resolution status.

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
- HTML
- CSS
- JavaScript
- SQLite (Local Development)
- PostgreSQL (Production Database)
- Gunicorn
- WhiteNoise
- Render (Deployment)

## Database

- **Development:** SQLite
- **Production:** PostgreSQL

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/srikantakumardash395-hub/IT-Support-Complaint-Management-System.git
```

### 2. Navigate to the Project Directory

```bash
cd IT-Support-Complaint-Management-System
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

### 7. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

### 9. Open in Browser

Admin Login:

http://127.0.0.1:8000/admin-login/

IT Team Login:

http://127.0.0.1:8000/itteam-login/

## Deployment

The application is deployed on Render with PostgreSQL as the production database.

## Developer

**Srikanta Kumar Dash**

GitHub: https://github.com/srikantakumardash395-hub

LinkedIn: https://linkedin.com/in/srikanta-kumar-dash-572b00268
