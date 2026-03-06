import streamlit as st
from resume_parser import extract_text
from skill_extractor import extract_skills
from job_matcher import match_jobs
from interview_generator import generate_questions
from utils.score_calculator import calculate_score

st.set_page_config(page_title="CareerAI", layout="wide")

# ---------- CSS ----------
st.markdown("""
<style>

.stApp{
background: linear-gradient(270deg,#000000,#2b0033,#000000);
background-size: 600% 600%;
animation: gradientMove 12s ease infinite;
color:white;
font-family:Segoe UI;
}

@keyframes gradientMove{
0%{background-position:0% 50%;}
50%{background-position:100% 50%;}
100%{background-position:0% 50%;}
}

h1{
color:#ff2e88;
text-align:center;
font-size:60px;
text-shadow:0 0 20px #ff2e88;
}

.card{
background:rgba(20,0,20,0.9);
padding:25px;
border-radius:15px;
border:1px solid #ff2e88;
margin:20px 0;
box-shadow:0 0 10px #ff2e88;
}

.skill{
display:inline-block;
background:#ff2e88;
padding:6px 12px;
margin:6px;
border-radius:20px;
font-size:13px;
}

.question{
background:#1e001e;
padding:10px;
margin:8px 0;
border-radius:8px;
border-left:4px solid #ff2e88;
}

</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title(" CareerAI Resume Analyzer")

# ---------- INTRO ----------
st.markdown("""
<div class="card">

<h2>🚀 Welcome to CareerAI</h2>

Upload your resume and our AI will:

✔ Extract skills  
✔ Calculate resume score  
✔ Recommend jobs  
✔ Generate interview questions  

</div>
""", unsafe_allow_html=True)

# ---------- FILE UPLOAD ----------
file = st.file_uploader("📄 Upload Resume (PDF / DOCX / TXT)", type=["pdf","docx","txt"])

st.info("💡 Tip: Add skills like Python, SQL, Machine Learning for better results.")

# ---------- PROCESS ----------
if file:

    with st.spinner("🤖 AI analyzing resume..."):

        text = extract_text(file)
        skills = extract_skills(text)
        score = calculate_score(skills)
        jobs = match_jobs(skills)
        questions = generate_questions(skills)

    # ---------- SCORE ----------
    st.markdown(f"""
    <div class="card">
    <h2>📊 Resume Score</h2>
    <h1 style="text-align:center">{score}%</h1>
    </div>
    """, unsafe_allow_html=True)

    # ---------- SKILLS ----------
    st.markdown("""
    <div class="card">
    <h2>🧠 Extracted Skills</h2>
    """, unsafe_allow_html=True)

    if skills:

        skill_html = ""

        for s in skills:
            skill_html += f"<span class='skill'>{s}</span>"

        st.markdown(skill_html, unsafe_allow_html=True)

    else:
        st.write("No skills detected")

    st.markdown("</div>", unsafe_allow_html=True)

    # ---------- JOBS ----------
    st.markdown("""
    <div class="card">
    <h2>💼 Recommended Jobs</h2>
    """, unsafe_allow_html=True)

    if jobs:

        for job in jobs:

            job_name = job["job"]
            percent = job["percentage"]
            missing = job["missing_skills"]

            st.markdown(f"""
            <p><b>{job_name}</b> — {percent}% Match</p>
            """, unsafe_allow_html=True)

            # progress bar
            st.progress(percent/100)

            # suggest missing skills if low percentage
            if percent < 70 and missing:
                st.write("Improve Skills:", ", ".join(missing[:3]))

            st.write("")

    else:
        st.write("No job matches found")

    st.markdown("</div>", unsafe_allow_html=True)

    # ---------- QUESTIONS ----------
    st.markdown("""
    <div class="card">
    <h2>🤖 Interview Questions</h2>
    """, unsafe_allow_html=True)

    if questions:

        for q in questions:

            st.markdown(f"<div class='question'>{q}</div>", unsafe_allow_html=True)

    else:
        st.write("No questions generated")

    st.markdown("</div>", unsafe_allow_html=True)