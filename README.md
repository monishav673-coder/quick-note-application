# Quick Note Application
## Live Demo
https://quick-note-application-fypv.onrender.com/

## Project Description
Quick Note Application is a simple web application developed using Python Flask, SQLite, HTML, CSS and JavaScript.

It allows users to write, save and view notes on a single webpage.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Features
- Add and save notes.
- View all saved notes.
- Display newest notes first.
- Store notes permanently using SQLite.
- Prevent empty notes from being saved.
- Load notes without refreshing the webpage.

## Project Structure

quick-note-app/
- app.py
- requirements.txt
- README.md
- templates/
  - index.html

## Installation and Setup

1. Install Python 3.10 or above.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   .\venv\Scripts\Activate.ps1

5. Install the required packages:

   python -m pip install -r requirements.txt

## How to Run

Run the following command:

python app.py

Open your browser and visit:

http://127.0.0.1:5000

## Database

The application uses SQLite to store notes.

The notes.db database is created automatically when the application starts.

## Author
Monisha
