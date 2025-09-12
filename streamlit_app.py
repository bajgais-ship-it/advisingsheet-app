import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
import pandas as pd
pip install streamlit pandas openpyxl
streamlit run advising_sheet.py

# -----------------------
# Clarkson Theme Setup
# -----------------------
clarkson_green = "#00693e"
clarkson_gold = "#ffcc00"

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: #f9f9f9;
        }}
        h1, h2, h3, h4, h5 {{
            color: {clarkson_green};
        }}
        .stButton>button {{
            background-color: {clarkson_green};
            color: white;
            border-radius: 10px;
            border: none;
        }}
        .stButton>button:hover {{
            background-color: {clarkson_gold};
            color: black;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------
# Student Info
# -----------------------
student_info = {
    "Name": "John Doe",
    "Student ID": "123456",
    "Program": "Business Administration",
    "Email": "john.doe@clarkson.edu",
    "Immediate Advisor": "Dr. Smith",
    "Major": "Finance",
    "Degree": "Bachelor of Science",
    "Year": "Sophomore",
    "Honors": False  # toggle for honors student
}

# -----------------------
# Knowledge & Communication Areas
# -----------------------
knowledge_areas = ["EC", "IG", "IA", "STS", "CGI", "Other"]
communication_areas = ["C1 (1 point)", "C2 (2 points)"]

# Special course dictionary
special_courses = {
    "UNIV 190": {"Course Name": "Clarkson Seminar", "Credits": 3, "KA": [], "Comm": "", "Remarks": "Required First Year Seminar"},
    "UNIV 399": {"Course Name": "Global Business Trip", "Credits": 3, "KA": [], "Comm": "", "Remarks": "Counts as UNIV/Study Abroad"},
    "SP396": {"Course Name": "Global Business Strategy & Intro to Canada", "Credits": 3, "KA": [], "Comm": "", "Remarks": "Counts as UNIV Course"}
}

# -----------------------
# Initialize Session Data
# -----------------------
if "courses" not in st.session_state:
    st.session_state.courses = {
        1: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Comm Area", "Grade", "Remarks"]),
        2: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Comm Area", "Grade", "Remarks"]),
        3: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Comm Area", "Grade", "Remarks"]),
        4: pd.DataFrame(columns=["Course ID", "Course Name", "Credits", "Knowledge Areas", "Comm Area", "Grade", "Remarks"]),
    }

# -----------------------
# Dashboard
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
    st.write(f"**Honors:** {'Yes' if student_info['Honors'] else 'No'}")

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
            credits = st.number_input("Credits", min_value=1, max_value=5, step=1)
            k_areas = st.multiselect("Knowledge Areas", knowledge_areas)
            comm_area = st.selectbox("Communication Area", [""] + communication_areas)
            grade = st.selectbox("Grade", ["", "A", "B", "C", "D", "F", "In Progress"])
            remarks = st.text_area("Remarks")

            submitted = st.form_submit_button("Add Course")
            if submitted:
                # Special course auto-fill
                if c_id in special_courses:
                    spec = special_courses[c_id]
                    c_name = spec["Course Name"]
                    credits = spec["Credits"]
                    k_areas = spec["KA"]
                    comm_area = spec["Comm"]
                    remarks = spec["Remarks"]
                else:
                    c_name = st.text_input("Course Name")

                new_course = {
                    "Course ID": c_id,
                    "Course Name": c_name,
                    "Credits": credits,
                    "Knowledge Areas": ", ".join(k_areas),
                    "Comm Area": comm_area,
                    "Grade": grade,
                    "Remarks": remarks
                }
                st.session_state.courses[year] = pd.concat([df, pd.DataFrame([new_course])], ignore_index=True)
                st.success("Course added successfully!")

st.markdown("---")

# -----------------------
# Requirements Check
# -----------------------
st.subheader("Requirements Check")

all_courses = pd.concat(st.session_state.courses.values(), ignore_index=True)

# Knowledge Area requirement
if not student_info["Honors"]:
    all_ka = []
    for ka in all_courses["Knowledge Areas"]:
        if ka:
            all_ka.extend(ka.split(", "))
    unique_ka = set(all_ka)
    st.write(f"📘 Knowledge Areas covered: {', '.join(unique_ka)}")
    if len(all_courses) >= 5 and len(unique_ka.intersection({"EC","IG","IA","STS","CGI"})) >= 4:
        st.success("KA Requirement Met ✅")
    else:
        st.error("KA Requirement NOT Met ❌")
else:
    st.info("Honors student – KA requirement automatically satisfied.")

# Communication points
points = 0
for comm in all_courses["Comm Area"]:
    if "C1" in comm:
        points += 1
    if "C2" in comm:
        points += 2

st.write(f"💬 Total Communication Points: {points}/6")
if points >= 6:
    st.success("Communication Requirement Met ✅")
else:
    st.error("Need more Communication Points ❌")

    for r in recommended:
        st.write(f"- {r}")
else:
    st.write("✅ All knowledge areas sufficiently covered!")
