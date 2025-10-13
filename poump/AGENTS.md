# Poump - Agent Instructions

Welcome, agent! This document provides instructions and tips for working with the Poump codebase.

## Project Overview

Poump is a personal AI-driven social media automation platform. It is designed to be a private, intelligent assistant for managing Threads, Instagram, and Facebook accounts.

The project is built with a Python/FastAPI backend and a Next.js/React frontend. The backend is responsible for all the business logic, including interacting with the Meta APIs, generating AI content, and scheduling posts. The frontend provides a user-friendly interface for managing the application.

## Getting Started

To get started, you will need to have the following installed:

*   Python 3.10+
*   Node.js 18+
*   Docker (optional)

You will also need to create a `.env` file in the `backend` directory with the following environment variables:

```
DATABASE_URL=sqlite:///./poump.db
SECRET_KEY=a-very-secret-key
GEMINI_API_KEY=your-gemini-api-key
```

### Running the Application

To run the application, you will need to start both the backend and the frontend servers.

**Backend:**

```bash
cd backend
pip install -r requirements.txt
alembic upgrade head
uvicorn main:app --reload
```

**Frontend:**

```bash
cd frontend
npm install
npm run dev
```

### Running with Docker

The project also includes a `Dockerfile` that can be used to build and run the application in a Docker container.

```bash
docker build -t poump .
docker run -p 10000:10000 --env-file backend/.env poump
```

## Codebase Structure

The codebase is organized into two main directories: `backend` and `frontend`.

*   **backend:** Contains the Python/FastAPI backend code.
    *   `app`: The main application module.
        *   `api`: The API endpoints.
        *   `core`: The core application logic, including configuration and security.
        *   `crud`: The CRUD operations for the database models.
        *   `db`: The database models and session management.
        *   `models`: The SQLAlchemy models.
        *   `schemas`: The Pydantic schemas.
        *   `services`: The business logic and services, including the AI content generator and the intelligent agent.
    *   `alembic`: The database migration scripts.
    *   `main.py`: The main entry point for the backend application.
*   **frontend:** Contains the Next.js/React frontend code.
    *   `app`: The main application pages.
    *   `components`: The reusable UI components.
    *   `hooks`: The custom React hooks.
    *   `lib`: The utility functions and API client.
    *   `public`: The static assets.
    *   `styles`: The global styles.

## Coding Conventions

Please follow the existing coding conventions when writing new code.

*   **Python:** Follow the PEP 8 style guide.
*   **TypeScript/React:** Follow the standard React and Next.js conventions.

## Testing

The project does not currently have any automated tests. However, it is recommended to add tests for any new features or bug fixes.

## Contributing

If you would like to contribute to the project, please follow these steps:

1.  Create a new branch for your changes.
2.  Make your changes and commit them with a descriptive commit message.
3.  Push your changes to your branch.
4.  Create a pull request.

Thank you for your contributions!