import streamlit as st
import pdfplumber
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="AI Resume Analyzer Pro",
    page_icon="📄",
    layout="wide"
)

# =====================================
# TITLE
# =====================================

st.title("🚀 AI Resume Analyzer Pro")

st.write(
    "Upload your resume and get ATS score, skills analysis and job recommendations."
)

st.markdown("---")

# =====================================
# SKILLS DATABASE
# =====================================

skills_list = [

    "python",
    "sql",
    "excel",
    "power bi",
    "tableau",
    "java",
    "c++",
    "machine learning",
    "data analysis",
    "data science",
    "pandas",
    "numpy",
    "streamlit",
    "statistics",
    "deep learning",
    "html",
    "css",
    "javascript",
    "git",
    "github"

]

# =====================================
# PDF UPLOAD
# =====================================

uploaded_file = st.file_uploader(
    "📄 Upload Resume PDF",
    type=["pdf"]
)

# =====================================
# EXTRACT TEXT
# =====================================

if uploaded_file:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text

    st.success("Resume Uploaded Successfully")

    st.subheader("Extracted Resume Text")

    st.text_area(
        "Resume Content",
        text,
        height=250
    )

    text_lower = text.lower()

    found_skills = []

    for skill in skills_list:

        if skill in text_lower:

            found_skills.append(skill)

    st.session_state["resume_text"] = text_lower
    st.session_state["found_skills"] = found_skills
# =====================================
# ATS SCORE
# =====================================

if uploaded_file:

    st.markdown("---")

    st.subheader("🎯 ATS Score")

    ats_score = min(
        len(found_skills) * 5,
        100
    )

    st.metric(
        "ATS Score",
        f"{ats_score}/100"
    )

    # =====================================
    # SKILLS FOUND
    # =====================================

    st.markdown("---")

    st.subheader("✅ Skills Detected")

    if found_skills:

        for skill in found_skills:

            st.success(skill.title())

    else:

        st.warning(
            "No Technical Skills Found"
        )

    # =====================================
    # MISSING SKILLS
    # =====================================

    missing_skills = []

    for skill in skills_list:

        if skill not in found_skills:

            missing_skills.append(skill)

    st.markdown("---")

    st.subheader("❌ Missing Skills")

    for skill in missing_skills[:10]:

        st.info(skill.title())

    # =====================================
    # STRENGTH ANALYSIS
    # =====================================

    st.markdown("---")

    st.subheader("💪 Resume Strengths")

    if len(found_skills) >= 10:

        st.success(
            "Strong Technical Skill Set"
        )

    if "python" in found_skills:

        st.success(
            "Python Skill Detected"
        )

    if "sql" in found_skills:

        st.success(
            "SQL Skill Detected"
        )

    if "machine learning" in found_skills:

        st.success(
            "Machine Learning Knowledge Found"
        )

    # =====================================
    # WEAKNESS ANALYSIS
    # =====================================

    st.markdown("---")

    st.subheader("⚠ Resume Weaknesses")

    if len(found_skills) < 5:

        st.error(
            "Very Few Technical Skills Found"
        )

    if "github" not in found_skills:

        st.warning(
            "GitHub Skill Missing"
        )

    if "sql" not in found_skills:

        st.warning(
            "SQL Skill Missing"
        )

    if "excel" not in found_skills:

        st.warning(
            "Excel Skill Missing"
        )

    # =====================================
    # JOB RECOMMENDATION
    # =====================================

    st.markdown("---")

    st.subheader("💼 Recommended Job Roles")

    if (
        "python" in found_skills
        and
        "sql" in found_skills
        and
        "data analysis" in found_skills
    ):

        st.success(
            "Data Analyst"
        )

    if (
        "python" in found_skills
        and
        "machine learning" in found_skills
    ):

        st.success(
            "Data Scientist"
        )

    if (
        "java" in found_skills
    ):

        st.success(
            "Java Developer"
        )

    if (
        "html" in found_skills
        and
        "css" in found_skills
        and
        "javascript" in found_skills
    ):

        st.success(
            "Frontend Developer"
        )
# =====================================
# SKILL CHARTS
# =====================================

    st.markdown("---")

    st.subheader("📊 Skills Analysis Chart")

    if len(found_skills) > 0:

        skill_df = pd.DataFrame({

            "Skill": found_skills,

            "Value": [1] * len(found_skills)

        })

        fig, ax = plt.subplots()

        ax.bar(
            skill_df["Skill"],
            skill_df["Value"]
        )

        plt.xticks(
            rotation=45
        )

        st.pyplot(fig)

# =====================================
# RESUME SUMMARY
# =====================================

    st.markdown("---")

    st.subheader("📝 Resume Summary")

    total_skills = len(found_skills)

    st.write(
        f"Total Skills Detected : {total_skills}"
    )

    st.write(
        f"ATS Score : {ats_score}/100"
    )

    if total_skills >= 10:

        st.success(
            "Excellent Technical Profile"
        )

    elif total_skills >= 5:

        st.warning(
            "Good Profile But Can Improve"
        )

    else:

        st.error(
            "Needs More Technical Skills"
        )

# =====================================
# PORTFOLIO RATING
# =====================================

    st.markdown("---")

    st.subheader("⭐ Portfolio Rating")

    if ats_score >= 80:

        st.success(
            "★★★★★ Excellent"
        )

    elif ats_score >= 60:

        st.success(
            "★★★★ Good"
        )

    elif ats_score >= 40:

        st.warning(
            "★★★ Average"
        )

    else:

        st.error(
            "★★ Needs Improvement"
        )

# =====================================
# RECRUITER VIEW
# =====================================