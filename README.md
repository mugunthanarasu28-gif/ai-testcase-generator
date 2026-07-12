# AI Test Case Generator

An AI-powered backend application built with **FastAPI**, **SQLite**, **SQLAlchemy**, and **Groq LLM** that generates software test cases from requirements while maintaining traceability and providing coverage analysis.

---

## Overview

This project automates the process of generating software test cases from functional requirements using a Large Language Model (LLM). It allows users to:

- Import requirements from a JSON dataset
- Search and organize requirements
- Create requirement selections
- Generate AI-powered test cases
- Store generated test cases
- Measure requirement coverage through a dedicated reporting API

The application follows a layered architecture to separate API routes, business logic, database models, and schemas, making it modular and easy to maintain.

---

## Features

- Import requirements from JSON into SQLite
- Search requirements by keyword
- Filter requirements
- Create and manage requirement selections
- Generate AI-based test cases using Groq LLM
- Store generated test cases in the database
- Coverage Report API
- Service Layer Architecture
- Pydantic request/response validation
- SQLAlchemy ORM
- Structured logging
- RESTful API with interactive Swagger documentation

---

## Tech Stack

### Backend

- FastAPI
- Python 3.12
- SQLAlchemy
- SQLite
- Pydantic

### AI

- Groq API
- Llama 3 (via Groq)

### Tools

- Git
- GitHub
- Uvicorn
- Swagger UI

---

## Project Structure

```text
ai-testcase-generator/
│
├── app/
│   ├── database/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── service/
│   └── utils/
│
├── data/
│   └── requirements.json
│
├── requirements.txt
├── .env.example
├── README.md
└── main.py
```

---

## Architecture

```text
                 Requirements JSON
                        │
                        ▼
               SQLite Database
                        │
                        ▼
                  SQLAlchemy ORM
                        │
                        ▼
                 Service Layer
          ┌──────────┬──────────┬──────────┐
          ▼          ▼          ▼
   Requirement   Selection     LLM
     Service      Service     Service
          │                     │
          └──────────┬──────────┘
                     ▼
              Groq LLM API
                     │
                     ▼
          Generated Test Cases
                     │
                     ▼
              Coverage Report
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd ai-testcase-generator
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

Example:

```env
GROQ_API_KEY=your_api_key_here
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Requirements

- GET `/requirements`
- GET `/requirements/search`

### Selections

- POST `/selections`
- GET `/selections`
- GET `/selections/{id}`

### Test Cases

- POST `/generate-testcases/{selection_id}`

### Coverage

- GET `/coverage-report`

---
---

# Application Screenshots

## 1. Swagger API Documentation

The project exposes all REST endpoints through FastAPI's interactive Swagger UI, making it easy to test every API directly from the browser.

![Swagger UI](screenshots/swagger-home.png)

---

## 2. Requirement Selection API

Users can create a requirement selection by providing a name and a list of requirement IDs. These selections are later used for AI-powered test case generation.

![Selection API](screenshots/selection-api.png)

---

## 3. AI Test Case Generation

The application sends the selected software requirements to the Groq LLM and automatically generates structured software test cases, including titles, preconditions, execution steps, expected results, and priorities.

![Generated Test Cases](screenshots/testcase-generation.png)

---

## 4. Coverage Report

The Coverage Report API summarizes the traceability between requirements and generated test cases. It reports:

- Total requirements
- Covered requirements
- Uncovered requirements
- Test case counts grouped by category

![Coverage Report](screenshots/coverage-report.png)

---

## 5. SQLite Database

The backend stores imported requirements, user selections, selection mappings, and generated AI test cases in a SQLite database using SQLAlchemy ORM.

![Database](screenshots/database.png)

---
## Database Schema

The project uses four primary tables:

- Requirements
- Selections
- SelectionRequirements
- TestCases

These tables maintain traceability between software requirements and generated test cases.

---

## Logging

The application uses Python's built-in logging module to record important application events such as:

- Requirement ingestion
- Selection creation
- LLM requests
- Test case generation
- Coverage report generation
- Error events

---

## Future Improvements

- User authentication
- PostgreSQL support
- Docker deployment
- Async LLM requests
- Frontend dashboard
- Export reports to PDF/Excel

---

## Author

**Mugunthan Thirunavukkarasu**

M.Sc. Data Science  
Christ University, Bangalore