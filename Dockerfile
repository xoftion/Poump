# Stage 1: Build the frontend
FROM node:18-alpine AS frontend-builder

WORKDIR /app/frontend

# Copy package.json and package-lock.json from the correct subdirectory
COPY poump/frontend/package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the frontend application code
COPY poump/frontend/ ./

# Build the frontend
RUN npm run build

# Stage 2: Build the backend and serve the application
FROM python:3.10-slim

WORKDIR /app

# Set environment variables to prevent Python from writing pyc files and to buffer output
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
# Add the working directory to the python path to ensure modules are found
ENV PYTHONPATH "${PYTHONPATH}:/app"

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy backend requirements first to leverage Docker cache
COPY poump/backend/requirements.txt .

# Install backend dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire backend code from the poump/backend subdirectory into the /app directory
COPY poump/backend/ .

# Copy the entire built frontend from the previous stage into the 'public' directory.
# This ensures that all necessary assets, including the main index.html and static files,
# are available for the FastAPI backend to serve.
COPY --from=frontend-builder /app/frontend/.next ./public/.next


# Expose the port the app runs on
EXPOSE 10000

# The command to run the application.
# It first runs migrations and then starts the application.
# The working directory is /app, and we copied the contents of poump/backend into it,
# so alembic.ini and main.py are in the root of /app.
CMD ["sh", "-c", "alembic -c alembic.ini upgrade head && uvicorn main:app --host 0.0.0.0 --port 10000"]