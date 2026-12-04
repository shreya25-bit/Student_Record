# Student Academic Record Management System

A simple CRUD application built with **Python, Streamlit, SQLite and Pandas**.

## Features
- Create student academic records
- Read and search records
- Update existing records
- Delete records with confirmation
- View dashboard metrics
- Export records to CSV
- SQLite database is created automatically as `students.db`

## Student fields
Roll number, name, course/branch, semester, email, marks and grade.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).

   Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:
   ```bash
   streamlit run app.py
   ```

The app opens in your browser. The SQLite database is stored beside `app.py`.

## Upload to GitHub

Create a new empty repository on GitHub, then run these commands from this folder:

```bash
git init
git add .
git commit -m "Add Student Academic Record Management Streamlit app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the URL with your own repository URL.

## Important
Do not upload your virtual environment folder (`venv/`) or generated database file (`students.db`) unless your instructor specifically asks for sample data. You can add a `.gitignore` file to exclude them.
