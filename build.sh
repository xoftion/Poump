#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

echo "--- Starting build process ---"

# -- Backend Dependencies --
echo ">>> Installing backend dependencies..."
pip install --upgrade pip
pip install -r poump/backend/requirements.txt
echo "--- Backend dependencies installed successfully ---"


# -- Frontend Build --
echo ">>> Installing frontend dependencies and building the frontend..."
cd poump/frontend
npm install
npm run build
cd ../..
echo "--- Frontend built successfully ---"

# -- Database Migrations --
echo ">>> Running database migrations..."
# Set the python path to include the backend directory
export PYTHONPATH=$PYTHONPATH:$(pwd)/poump/backend
alembic -c poump/backend/alembic.ini upgrade head
echo "--- Database migrations completed successfully ---"

echo "--- Build process completed successfully ---"