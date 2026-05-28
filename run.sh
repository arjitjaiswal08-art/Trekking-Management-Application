#!/bin/bash

# Trekking Management Application - Run Script

echo "==================================="
echo "Trekking Management Application"
echo "==================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created!"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt -q

echo ""
echo "==================================="
echo "Starting Flask Application..."
echo "==================================="
echo ""
echo "Default Admin Credentials:"
echo "Email: admin@trek.com"
echo "Password: admin123"
echo ""
echo "Access the application at: http://127.0.0.1:5001"
echo ""
echo "Note: Using port 5001 to avoid conflicts with macOS AirPlay Receiver"
echo ""
echo "Press CTRL+C to stop the server"
echo "==================================="
echo ""

# Run the application
python app.py
