import streamlit as st
import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).parent / "students.db"

st.set_page_config(page_title="Student Academic Records", page_icon="🎓", layout="wide")

def get_connection():
    return sqlite3.connect(DB_PATH)

def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                course TEXT NOT NULL,
                semester INTEGER NOT NULL,
                email TEXT,
                marks REAL NOT NULL,
                grade TEXT
            )
        """)

def add_student(roll_no, name, course, semester, email, marks, grade):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?)",
            (roll_no, name, course, semester, email, marks, grade)
        )

def fetch_students():
    with get_connection() as conn:
        return pd.read_sql_query("SELECT * FROM students ORDER BY roll_no", conn)

def update_student(roll_no, name, course, semester, email, marks, grade):
    with get_connection() as conn:
        conn.execute("""
            UPDATE students
            SET name=?, course=?, semester=?, email=?, marks=?, grade=?
            WHERE roll_no=?
        """, (name, course, semester, email, marks, grade, roll_no))

def delete_student(roll_no):
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))

create_table()

st.title("🎓 Student Academic Record Management")
st.caption("Manage student details and academic performance in one place.")
st.divider()

records = fetch_students()
c1, c2, c3 = st.columns(3)
c1.metric("Total Students", len(records))
c2.metric("Average Marks", f"{records['marks'].mean():.2f}" if not records.empty else "—")
c3.metric("Courses", records["course"].nunique() if not records.empty else 0)

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard / Read", "Create Record", "Update Record", "Delete Record", "Export Records"]
)

if menu == "Dashboard / Read":
    st.subheader("Student Records")
    if records.empty:
        st.info("No student records yet. Use 'Create Record' to add the first student.")
    else:
        search = st.text_input("Search by roll number, name or course")
        shown = records
        if search:
            mask = (
                records["roll_no"].str.contains(search, case=False, na=False)
                | records["name"].str.contains(search, case=False, na=False)
                | records["course"].str.contains(search, case=False, na=False)
            )
            shown = records[mask]
        st.dataframe(shown, use_container_width=True, hide_index=True)
        st.caption(f"Showing {len(shown)} of {len(records)} records")

elif menu == "Create Record":
    st.subheader("➕ Create Student Record")
    with st.form("create_form", clear_on_submit=True):
        roll_no = st.text_input("Roll Number *")
        name = st.text_input("Student Name *")
        course = st.text_input("Course / Branch *", placeholder="e.g. BE CSE AI/ML")
        semester = st.number_input("Semester", min_value=1, max_value=12, value=1, step=1)
        email = st.text_input("Email")
        marks = st.number_input("Marks (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.5)
        grade = st.selectbox("Grade", ["A+", "A", "B+", "B", "C", "D", "F"])
        submitted = st.form_submit_button("Save Student")
        if submitted:
            if not roll_no.strip() or not name.strip() or not course.strip():
                st.error("Please fill all required fields marked with *.")
            else:
                try:
                    add_student(roll_no.strip(), name.strip(), course.strip(), int(semester), email.strip(), float(marks), grade)
                    st.success("Student record created successfully!")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("This roll number already exists. Use a unique roll number.")

elif menu == "Update Record":
    st.subheader("✏️ Update Student Record")
    if records.empty:
        st.info("There are no records to update.")
    else:
        selected = st.selectbox("Select Roll Number", records["roll_no"].tolist())
        student = records[records["roll_no"] == selected].iloc[0]
        with st.form("update_form"):
            name = st.text_input("Student Name", value=str(student["name"]))
            course = st.text_input("Course / Branch", value=str(student["course"]))
            semester = st.number_input("Semester", min_value=1, max_value=12, value=int(student["semester"]))
            email = st.text_input("Email", value=str(student["email"] or ""))
            marks = st.number_input("Marks (%)", min_value=0.0, max_value=100.0, value=float(student["marks"]), step=0.5)
            grades = ["A+", "A", "B+", "B", "C", "D", "F"]
            current_grade = str(student["grade"]) if pd.notna(student["grade"]) else "A"
            grade = st.selectbox("Grade", grades, index=grades.index(current_grade) if current_grade in grades else 1)
            submitted = st.form_submit_button("Update Student")
            if submitted:
                if not name.strip() or not course.strip():
                    st.error("Name and course cannot be empty.")
                else:
                    update_student(selected, name.strip(), course.strip(), int(semester), email.strip(), float(marks), grade)
                    st.success("Student record updated successfully!")
                    st.rerun()

elif menu == "Delete Record":
    st.subheader("🗑️ Delete Student Record")
    if records.empty:
        st.info("There are no records to delete.")
    else:
        selected = st.selectbox("Select Roll Number to delete", records["roll_no"].tolist())
        student = records[records["roll_no"] == selected].iloc[0]
        st.warning(f"You are about to delete **{student['name']}** (Roll No: {selected}). This action cannot be undone.")
        confirm = st.checkbox("I confirm that I want to delete this record.")
        if st.button("Delete Student", type="primary", disabled=not confirm):
            delete_student(selected)
            st.success("Student record deleted.")
            st.rerun()

elif menu == "Export Records":
    st.subheader("⬇️ Export Student Records")
    if records.empty:
        st.info("No records available to export.")
    else:
        csv_data = records.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download records as CSV",
            data=csv_data,
            file_name="student_academic_records.csv",
            mime="text/csv"
        )
        st.dataframe(records, use_container_width=True, hide_index=True)

st.sidebar.divider()
st.sidebar.caption("Student Academic Record Management • Streamlit + SQLite")
