# Crack-It: AI-Powered Recruitment & Interview Platform

## Project Overview

Crack-It is an AI-powered recruitment platform that automates the hiring process from resume screening to AI-based interviews.

The platform consists of:

* AI Resume Screening
* Automated Shortlisting
* Email Notification System
* Secure Interview Links
* AI Interview Portal (In Progress)
* Recruiter Dashboard (Upcoming)

---

# Tech Stack

## Frontend

* Next.js 16
* React
* TypeScript
* Tailwind CSS

## Backend

* Django
* Django REST Framework

## Database

* SQLite (Development)

## AI

* OpenAI GPT-4o Mini

## Background Tasks

* Celery
* Redis

## Email

* Gmail SMTP

---

# Project Structure

```
Crack-It/

│
├── backend/
│
├── frontend/
│
├── README.md
│
└── .gitignore
```

---

# Prerequisites

Install the following before running the project.

### Python

Python 3.12+

### Node.js

Node.js 20+

### Redis

Redis Server

Docker Desktop can also be used.

---

# Backend Setup

Navigate to backend

```
cd backend
```

Create Virtual Environment

```
python -m venv venv
```

Activate

Windows

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

---

## Create .env

Create

```
backend/.env
```

Add

```
OPENAI_API_KEY=YOUR_OPENAI_KEY

EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=YOUR_EMAIL
EMAIL_HOST_PASSWORD=YOUR_APP_PASSWORD
EMAIL_USE_TLS=True

SECRET_KEY=YOUR_SECRET_KEY

DEBUG=True
```

---

## Run Migrations

```
python manage.py makemigrations

python manage.py migrate
```

---

## Run Backend

```
python manage.py runserver
```

Backend

```
http://127.0.0.1:8000
```

---

# Frontend Setup

Navigate

```
cd frontend
```

Install

```
npm install
```

Run

```
npm run dev
```

Frontend

```
http://localhost:3000
```

---

# Redis Setup

Using Docker

```
docker run -d \
-p 6379:6379 \
--name crackit_redis \
redis:latest
```

Verify

```
docker ps
```

---

# Celery Worker

Navigate

```
cd backend
```

Activate virtual environment

```
venv\Scripts\activate
```

Run

```
celery -A recruitment worker -P solo -l info
```

---

# Email Configuration

Use Gmail App Password.

Do NOT use your Gmail password.

Generate App Password

Google Account

↓

Security

↓

2-Step Verification

↓

App Password

---

# Running the Complete Project

Start Redis

↓

Start Django

↓

Start Celery

↓

Start Next.js

---

# Current Features

## Authentication

* Not Implemented

---

## Job Portal

* View Jobs
* Job Details
* Apply Job

Status

Completed

---

## Resume Upload

* Upload Resume PDF
* Resume Stored
* Resume Parsing

Status

Completed

---

## AI Resume Screening

* Resume extracted
* JD extracted
* OpenAI Screening
* Match Score
* Recommendation

Status

Completed

---

## Shortlisting

If score >= threshold

Candidate automatically shortlisted.

Status

Completed

---

## Email Automation

Candidate receives

* Resume Shortlisted Email

Status

Completed

---

## Interview Link

Unique UUID generated.

24-hour expiry.

Status

Completed

---

## Interview Landing Page

Features

* Candidate Details
* Job Details
* Countdown Timer
* Camera Permission
* Microphone Permission

Status

Completed

---

## Interview Session

Status

Under Development

Planned Features

* AI Voice Interview
* Question Generation
* Speech Recognition
* Speech Synthesis
* Answer Recording
* AI Evaluation

---

## Recruiter Dashboard

Status

Not Started

Planned

* Applications
* Interview Reports
* Candidate Scores
* Final Decision

---

# API Workflow

Candidate Applies

↓

Resume Uploaded

↓

Celery Background Task

↓

Resume Screening

↓

OpenAI Evaluation

↓

Candidate Shortlisted

↓

Interview Record Created

↓

Interview Token Generated

↓

Email Sent

↓

Candidate Opens Link

↓

Landing Page

↓

Interview Session

---

# Environment Variables

```
OPENAI_API_KEY=

```
# In setting file of backend 

```

EMAIL_HOST=

EMAIL_PORT=

EMAIL_HOST_USER=

EMAIL_HOST_PASSWORD=

EMAIL_USE_TLS=

SECRET_KEY=

DEBUG=

---

# Known Issues

* Voice interview is under development.
* Recruiter dashboard not implemented.
* SQLite used only for development.
* Authentication not implemented.
* Production deployment pending.

---

# Future Roadmap

* Voice AI Interview
* Live Speech Recognition
* OpenAI TTS
* Candidate Evaluation
* Recruiter Dashboard
* JWT Authentication
* PostgreSQL
* Docker Deployment
* CI/CD Pipeline
* AWS Deployment

---
