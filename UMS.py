import streamlit as st

# ==================== Classes ====================

class Student:
    def __init__(self, branch, sname, roll):
        self.branch = branch
        self.sname = sname
        self.roll = roll

class Teacher:
    def __init__(self, branch, tname, subject):
        self.branch = branch
        self.tname = tname
        self.subject = subject

class College:
    def __init__(self, cname):
        self.cname = cname
        self.students = []
        self.teachers = []

# ==================== Session State ====================

if "colleges" not in st.session_state:
    st.session_state.colleges = []

# ==================== Helper Functions ====================

def find_college(cname):
    for clg in st.session_state.colleges:
        if clg.cname.lower() == cname.lower():
            return clg
    return None

def display_students(clg):
    if not clg.students:
        st.write("No students added.")
    else:
        for i, s in enumerate(clg.students, start=1):
            st.write(f"**{i}.** {s.sname} | Roll: {s.roll} | Branch: {s.branch}")

def display_teachers(clg):
    if not clg.teachers:
        st.write("No teachers added.")
    else:
        for i, t in enumerate(clg.teachers, start=1):
            st.write(f"**{i}.** {t.tname} | Subject: {t.subject} | Branch: {t.branch}")

# ==================== Sidebar Menu ====================

menu_choice = st.sidebar.radio(
    "Menu",
    ["Create College", "Add Student", "Add Teacher", "Display Students", "Display Teachers", "Display Colleges"]
)

# ==================== Create College ====================

if menu_choice == "Create College":
    cname = st.text_input("Enter College Name:")
    if st.button("Create"):
        if cname.strip():
            if find_college(cname):
                st.warning("College already exists!")
            else:
                st.session_state.colleges.append(College(cname))
                st.success(f"College '{cname}' created successfully!")
        else:
            st.error("Please enter a valid college name.")

# ==================== Add Student ====================

elif menu_choice == "Add Student":
    cname = st.selectbox("Select College", [c.cname for c in st.session_state.colleges])
    if cname:
        clg = find_college(cname)
        st.subheader("Select Branch")
        branches = ["CSE", "ECE", "EEE", "MECH", "CIVIL", "AIDS", "AIML", "IT", "CHEMICAL", "BIOTECH"]
        branch = st.radio("Branch", branches, horizontal=True)
        sname = st.text_input("Enter Student Name:")
        roll = st.text_input("Enter Roll Number:")
        if st.button("Add Student"):
            if sname.strip() and roll.strip():
                clg.students.append(Student(branch, sname, roll))
                st.success(f"Student '{sname}' added to {clg.cname} ({branch}).")
            else:
                st.error("Please fill all fields.")

# ==================== Add Teacher ====================

elif menu_choice == "Add Teacher":
    cname = st.selectbox("Select College", [c.cname for c in st.session_state.colleges])
    if cname:
        clg = find_college(cname)
        st.subheader("Select Branch")
        branches = ["CSE", "ECE", "EEE", "MECH", "CIVIL", "AIDS", "AIML", "IT", "CHEMICAL", "BIOTECH"]
        branch = st.radio("Branch", branches, horizontal=True)
        tname = st.text_input("Enter Teacher Name:")
        subject = st.text_input("Enter Subject:")
        if st.button("Add Teacher"):
            if tname.strip() and subject.strip():
                clg.teachers.append(Teacher(branch, tname, subject))
                st.success(f"Teacher '{tname}' added to {clg.cname} ({branch}).")
            else:
                st.error("Please fill all fields.")

# ==================== Display Students ====================

elif menu_choice == "Display Students":
    for clg in st.session_state.colleges:
        st.subheader(f"🏫 {clg.cname}")
        display_students(clg)

# ==================== Display Teachers ====================

elif menu_choice == "Display Teachers":
    for clg in st.session_state.colleges:
        st.subheader(f"🏫 {clg.cname}")
        display_teachers(clg)

# ==================== Display Colleges ====================

elif menu_choice == "Display Colleges":
    if not st.session_state.colleges:
        st.info("No colleges found. Please create a college first.")
    else:
        st.subheader("🏫 List of Colleges")
        for i, clg in enumerate(st.session_state.colleges, start=1):
            st.write(f"{i}. {clg.cname}")
