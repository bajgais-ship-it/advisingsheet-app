import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
import pandas as pd

# -----------------------
# Sample Student Info
# -----------------------
student_info = {
    "Name": "John Doe",
    "Student ID": "123456",
    "Program": "Business Administration",
    "Email": "john.doe@clarkson.edu",
    "Immediate Advisor": "Dr. Smith",
    "Major": "Finance",
    "Degree": "Bachelor of Science",
    "Year": "Sophomore"
}

# -----------------------
# Knowledge Areas
# -----------------------
knowledge_areas = [
    "Business Core",
    "Finance",
    "Marketing",
    "Accounting",
    "Operations",
    "Leadership",
    "Economics",
    "Data Analytics",
    "Elective"
]

# -----------------------
# Initialize Course Data
# -----------------------
if "courses" not in st.session_state:
    st.session_state.courses = {
        1: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Grade", "Remarks"]),
        2: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Grade", "Remarks"]),
        3: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Grade", "Remarks"]),
        4: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Grade", "Remarks"]),
    }

# -----------------------
# Dashboard Layout
# -----------------------
st.title("Clarkson University - Business Undergraduate Advising Sheet")

st.subheader("Student Information")
col1, col2 = st.columns(2)
with col1:
    st.write(f"**Name:** {student_info['Name']}")
    st.write(f"**Student ID:** {student_info['Student ID']}")
    st.write(f"**Program:** {student_info['Program']}")
    st.write(f"**Email:** {student_info['Email']}")
with col2:
    st.write(f"**Advisor:** {student_info['Immediate Advisor']}")
    st.write(f"**Major:** {student_info['Major']}")
    st.write(f"**Degree:** {student_info['Degree']}")
    st.write(f"**Year:** {student_info['Year']}")

st.markdown("---")

# -----------------------
# Year-wise Tables
# -----------------------
st.subheader("Course Progression by Year")

for year in range(1, 5):
    with st.expander(f"Year {year}"):
        df = st.session_state.courses[year]

        # Show existing courses
        if not df.empty:
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No courses added yet for this year.")

        # Add new course form
        with st.form(f"add_course_{year}", clear_on_submit=True):
            st.write("➕ Add a new course")
            c_id = st.text_input("Course ID")
            c_name = st.text_input("Course Name")
            credits = st.number_input("Credits", min_value=1, max_value=5, step=1)
            k_areas = st.multiselect("Knowledge Areas", knowledge_areas)
            grade = st.selectbox("Grade", ["", "A", "B", "C", "D", "F", "In Progress"])
            remarks = st.text_area("Remarks")

            submitted = st.form_submit_button("Add Course")
            if submitted:
                new_course = {
                    "Course ID": c_id,
                    "Course Name": c_name,
                    "Credits": credits,
                    "Knowledge Areas": ", ".join(k_areas),
                    "Grade": grade,
                    "Remarks": remarks
                }
                st.session_state.courses[year] = pd.concat([df, pd.DataFrame([new_course])], ignore_index=True)
                st.success("Course added successfully!")

st.markdown("---")

# -----------------------
# Upcoming Courses Suggestion
# -----------------------
st.subheader("Upcoming Semester Recommendations")

# Example logic: Suggest Business Core if less than 3 taken
taken_areas = []
for year in range(1, 5):
    taken_areas.extend(",".join(st.session_state.courses[year]["Knowledge Areas"].tolist()).split(", "))

taken_counts = pd.Series(taken_areas).value_counts()

recommended = []
for area in knowledge_areas:
    if taken_counts.get(area, 0) < 3:  # Example rule: suggest until at least 3 per area
        recommended.append(area)

if recommended:
    st.write("🔹 Suggested areas to focus on:")
    for r in recommended:
        st.write(f"- {r}")
else:
    st.write("✅ All knowledge areas sufficiently covered!")
