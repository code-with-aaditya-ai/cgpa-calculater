import streamlit as st

st.set_page_config(
    page_title="CGPA Calculator",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 CGPA Calculator (Credit System)")

grade_points = {
    "O": 10,
    "A+": 9,
    "A": 8,
    "B+": 7,
    "B": 6,
    "C": 5,
    "P": 4,
    "F": 0
}

num_subjects = st.number_input(
    "Enter Number of Subjects",
    min_value=1,
    step=1
)

total_credit_points = 0
total_credits = 0

st.subheader("Enter Subject Details")

for i in range(num_subjects):

    st.markdown(f"### Subject {i+1}")

    subject_name = st.text_input(
        f"Subject Name {i+1}",
        key=f"name_{i}"
    )

    credit = st.number_input(
        f"Credits for {subject_name if subject_name else f'Subject {i+1}'}",
        min_value=0.0,
        step=1.0,
        key=f"credit_{i}"
    )

    grade = st.selectbox(
        f"Grade for {subject_name if subject_name else f'Subject {i+1}'}",
        options=list(grade_points.keys()),
        key=f"grade_{i}"
    )

    total_credit_points += credit * grade_points[grade]
    total_credits += credit

if st.button("Calculate SGPA"):

    if total_credits > 0:

        sgpa = total_credit_points / total_credits

        st.success(f"Your SGPA is: {sgpa:.2f}")

        st.write(f"Total Credits: {total_credits}")
        st.write(f"Total Credit Points: {total_credit_points}")

    else:
        st.error("Credits cannot be zero.")

st.divider()

st.header("📚 CGPA Calculator")

num_semesters = st.number_input(
    "Enter Number of Semesters",
    min_value=1,
    step=1,
    key="semester_count"
)

semester_sgpa_sum = 0

for i in range(num_semesters):

    semester_sgpa = st.number_input(
        f"Semester {i+1} SGPA",
        min_value=0.0,
        max_value=10.0,
        step=0.01,
        key=f"sgpa_{i}"
    )

    semester_sgpa_sum += semester_sgpa

if st.button("Calculate CGPA"):

    cgpa = semester_sgpa_sum / num_semesters

    st.success(f"Your CGPA is: {cgpa:.2f}")