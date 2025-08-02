#!/bin/bash

echo "Starting Bank Branches API Server..."
echo "Installing dependencies..."

# Install required packages
pip install --prefix .local -r requirements.txt

echo "Dependencies installed successfully"
echo "Starting FastAPI server..."

# Run the application
python main.py
