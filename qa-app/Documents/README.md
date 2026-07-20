# QA Take-Home Assignment

## Prerequisites

- Python 3.10 or later
- Playwright
- Git

## Installation

Clone the repository:

git clone https://github.com/yourusername/qa-takehome.git

Go to the project folder:

cd qa-takehome

Create a virtual environment:

python -m venv venv

Activate the virtual environment:

Windows:
venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Install Playwright browsers:

playwright install

## Run the Application

Start the local server:

python -m http.server 8000

Open:

http://localhost:8000

## Run Automation Tests

python test_shop.py

## Project Structure

├── test_shop.py
├── README.md
├── TestPlan.md
├── TestCases.xlsx
├── BugReport.md
└── requirements.txt