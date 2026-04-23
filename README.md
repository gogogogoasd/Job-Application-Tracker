# Job Application Tracker

A Flask web app for tracking job applications, follow-up dates, statuses, and progress in one organized dashboard.

## Overview

Job Application Tracker is a full-stack web application built to help users manage their job search in a more structured way.

Instead of keeping applications scattered across spreadsheets, bookmarks, notes, and emails, this app lets users:

- save job opportunities
- track application status
- record notes and links
- monitor follow-up dates
- view dashboard metrics for their job search pipeline

This project was built as part of my portfolio to demonstrate business-style workflow software using Flask, SQLAlchemy, HTML, and CSS.

---

## Demo

### Screenshots
Add screenshots here once ready.

- Login page
- Applications dashboard
- Filtered results view
- Archived applications view
- Follow-up sections

### Video Demo
Add a short walkthrough video here once recorded.

---

## Features

### Current features
- User registration and login
- Per-user application tracking
- Add, edit, and delete job applications
- Status tracking:
  - Saved
  - Applied
  - Interview
  - Offer
  - Rejected
- Follow-up date tracking
- Notes and application link storage
- Status filtering
- Sorting by company, status, date applied, and follow-up date
- Dashboard metrics for:
  - total applications
  - saved applications
  - applied applications
  - interviews
  - offers
  - rejections
  - overdue follow-ups
  - due today follow-ups
  - upcoming follow-ups
  - applications with no follow-up date

### Planned / polish features
- Archive and unarchive applications
- Search by company or role title
- Flash messages for success and error feedback
- Cleaner edit UX
- Password hashing
- Deployment

---

## Why I built this

I chose this project because it is a strong example of practical workflow software.

It demonstrates the kind of features common in real business applications:
- authentication
- CRUD operations
- filtering and sorting
- date-based workflow logic
- per-user data ownership
- dashboard summaries

This app is meant to feel more like a focused internal tool or SaaS-style workflow app than a toy project.

---

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **ORM:** Flask-SQLAlchemy / SQLAlchemy
- **Frontend:** HTML, CSS, Jinja templates
- **Authentication:** Flask session-based login

---

## How it works

Each user has their own saved applications.

A job application includes:
- company
- role title
- status
- date applied
- follow-up date
- notes
- application link

On the applications page, the app:
1. reads filter and sort selections from the request
2. queries the current user's applications
3. groups applications by follow-up timing
4. calculates dashboard counts
5. renders the results in the browser

The follow-up logic separates applications into:
- overdue
- due today
- upcoming
- no follow-up date

This makes the dashboard useful as both a tracker and a lightweight workflow tool.

---

## Data Model

### User
Stores account information for each user.

Fields:
- id
- username
- email
- password

### JobApplication
Stores one saved application belonging to one user.

Fields:
- id
- company
- role_title
- status
- date_applied
- follow_up_date
- notes
- link
- user_id

Relationship:
- one user has many job applications
- each job application belongs to one user

---

## Installation

### 1. Clone the repository
```bash
git clone YOUR_REPO_URL
cd YOUR_REPO_NAME
```
2. Create and activate a virtual environment
python -m venv venv


venv\Scripts\activate


3. Install dependencies
pip install flask flask-sqlalchemy
4. Run the app
python app.py
5. Open in browser

Go to:

http://127.0.0.1:5000
Project Structure
project-folder/
│
├── app.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── applications.html
├── static/
│   └── css/
│       └── style.css
└── app.db
Challenges and Lessons Learned

Some of the main things I practiced and learned in this project:

designing a simple relational data model
handling GET vs POST flows in Flask
using one route to manage multiple form actions with hidden inputs
working with date fields in SQLAlchemy
organizing dashboard-style queries and counts
keeping user data separated with session-based ownership checks

This project also helped me think more about how CRUD apps become more useful when they include workflow logic, not just raw data entry.

Future Improvements
archive/unarchive applications
search by company and role title
flash messages instead of raw text responses
password hashing and stronger auth security
cleaner edit interface
improved UI styling
deployment
screenshots and live demo
Portfolio Context

This project is part of a larger portfolio plan focused on building polished, practical software that demonstrates employable full-stack skills.

It is intended to show:

backend logic
database relationships
user authentication
business-style CRUD workflows
filtering, sorting, and dashboard thinking
Author

Isaiah Smith

