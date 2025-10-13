#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

echo "--- Starting build process ---"

# -- Backend Dependencies --
echo ">>> Installing backend dependencies..."
pip install --upgrade pip
pip install -r backend/requirements.txt
echo "--- Backend dependencies installed successfully ---"


# -- Frontend Build --
echo ">>> Installing frontend dependencies and building the frontend..."
cd frontend
npm install
npm run build
cd ..
echo "--- Frontend built successfully ---"

# -- Database Migrations --
echo ">>> Running database migrations..."
alembic -c backend/alembic.ini upgrade head
echo "--- Database migrations completed successfully ---"

echo "--- Build process completed successfully ---"