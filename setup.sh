#!/bin/bash

# Setup script for the Inclined Plane Simulation

echo "Setting up Inclined Plane Simulation..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip is not installed. Please install pip."
    exit 1
fi

# Create virtual environment (optional but recommended)
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing required packages..."
pip install -r requirements.txt

echo "Setup complete!"
echo ""
echo "To run the simulation:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Run the application: python app.py"
echo "3. Open your browser to: http://localhost:8050"
echo ""
echo "To run tests:"
echo "python -m pytest tests/ -v"
echo ""
echo "To deactivate the virtual environment when done:"
echo "deactivate"
