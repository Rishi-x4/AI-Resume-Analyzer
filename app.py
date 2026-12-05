
import streamlit as st
from resume_parser import extract_resume_text
from matcher import analyze_resume
from utils.report_generator import generate_report

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "skill_score" not in st.session_state:
    st.session_state.skill_score = 0

if "similarity" not in st.session_state:
    st.session_state.similarity = 0

if "matched" not in st.session_state:
    st.session_state.matched = set()

if "missing" not in st.session_state:
    st.session_state.missing = set()

if "resume_name" not in st.session_state:
    st.session_state.resume_name = ""

# --------------------------------------------------
# APPEARANCE SETTINGS
# --------------------------------------------------

st.sidebar.markdown("## 🎨 Appearance Settings")

theme_mode = st.sidebar.selectbox(
    "Appearance Mode",
    ["System", "Dark", "Light"]
)

# --------------------------------------------------
# BROWN & BLACK COLOR PALETTE
# --------------------------------------------------

if theme_mode == "Dark":
    theme_css = """
    :root {
        --background: #080605;
        --surface: #17110e;
        --surface2: #211712;
        --text: #F5EDE7;
        --muted: #BDAFA5;
        --accent: #C77B4A;
        --accent-hover: #A95F35;
        --border: #493020;
    }
    """

elif theme_mode == "Light":
    theme_css = """
    :root {
        --background: #F5F0EB;
        --surface: #FFFFFF;
        --surface2: #EDE2D9;
        --text: #251912;
        --muted: #75665C;
        --accent: #A95F35;
        --accent-hover: #884A2A;
        --border: #D8C2B1;
    }
    """

else:
    theme_css = """
    :root {
        --background: #080605;
        --surface: #17110e;
        --surface2: #211712;
        --text: #F5EDE7;
        --muted: #BDAFA5;
        --accent: #C77B4A;
        --accent-hover: #A95F35;
        --border: #493020;
    }

    @media (prefers-color-scheme: light) {
        :root {
            --background: #F5F0EB;
            --surface: #FFFFFF;
            --surface2: #EDE2D9;
            --text: #251912;
            --muted: #75665C;
            --accent: #A95F35;
            --accent-hover: #884A2A;
            --border: #D8C2B1;
        }
    }
    """

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    {theme_css}

    .stApp {{
        background: var(--background);
        color: var(--text);
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stSidebar"] {{
        background: linear-gradient(
            180deg,
            #17100c,
            #090706
        );
        border-right: 1px solid #6C4129;
    }}

    [data-testid="stSidebar"] * {{
        color: #F5EDE7;
    }}

    .main-title {{
        font-size: 48px;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: var(--text);
        margin-bottom: 0;
    }}

    .main-title span {{
        color: var(--accent);
    }}

    .subtitle {{
        color: var(--muted);
        font-size: 17px;
        margin-top: 5px;
        margin-bottom: 25px;
    }}

    .section-heading {{
        font-size: 22px;
        font-weight: 750;
        color: var(--text);
        margin-bottom: 12px;
    }}

    div[data-testid="stMetric"] {{
        background: var(--surface2);
        border: 1px solid var(--border);
        padding: 20px;
        border-radius: 16px;
    }}

    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] label p {{
        color: var(--muted) !important;
    }}

    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] div {{
        color: var(--accent) !important;
        font-weight: 800 !important;
    }}

    div.stButton > button {{
        background: linear-gradient(
            110deg,
            var(--accent),
            #8F4D2C
        );
        color: #100906 !important;
        border: 1px solid var(--accent);
        border-radius: 12px;
        font-weight: 750;
        min-height: 48px;
        transition: 0.2s ease;
    }}

    div.stButton > button:hover {{
        background: var(--accent-hover);
        color: white !important;
        border-color: var(--accent);
    }}

    div[data-testid="stFileUploader"] {{
        background: var(--surface);
        border: 1px dashed var(--accent);
        border-radius: 14px;
        padding: 12px;
    }}

    div[data-testid="stFileUploader"] * {{
        color: var(--text);
    }}

    textarea, input {{
        border-radius: 10px !important;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 16px;
    }}

    .skill-tag {{
        display: inline-block;
        background: var(--surface2);
        border: 1px solid var(--border);
        color: var(--text);
        padding: 7px 12px;
        border-radius: 20px;
        margin: 4px 4px 4px 0;
        font-size: 13px;
    }}

    .success-box {{
        background: var(--surface2);
        border: 1px solid var(--accent);
        border-radius: 15px;
        padding: 18px;
        margin: 10px 0;
    }}

    .success-title {{
        color: var(--accent);
        font-size: 21px;
        font-weight: 800;
    }}

    .muted-text {{
        color: var(--muted);
    }}

    .footer {{
        text-align: center;
        color: var(--muted);
        font-size: 13px;
        padding: 25px 0 10px 0;
    }}

    @media (max-width: 900px) {{
        .main-title {{
            font-size: 36px;
        }}

        .subtitle {{
            font-size: 15px;
        }}
    }}

    @media (max-width: 600px) {{
        .main-title {{
            font-size: 29px;
        }}

        .section-heading {{
            font-size: 19px;
        }}

        div[data-testid="stMetric"] {{
            padding: 12px;
        }}
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center;padding:15px 0;">
            <div style="font-size:55px;">💼</div>
            <h2 style="color:#D58A59;margin-bottom:0;">
                AI Resume Analyzer
            </h2>
            <p style="color:#C8B3A5;">
                Your intelligent career assistant
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["Dashboard", "About Project"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### 🤎 Brown & Black")
    st.caption("Luxury Edition")

    st.markdown("---")

    st.markdown("🌙 **Powered by AI**")
    st.caption("Build a better career.")

# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        """
        <h1 class="main-title">
            Resume <span>Analysis</span>
        </h1>
        <p class="subtitle">
            Understand your resume. Discover your strengths.
            <br>
            Improve your career opportunities.
        </p>
        """,
        unsafe_allow_html=True
    )

    # Upload and job description sections

    left, right = st.columns(2)

    with left:

        with st.container(border=True):

            st.markdown(
                '<div class="section-heading">📄 Upload Your Resume</div>',
                unsafe_allow_html=True
            )

            st.caption("Choose your resume PDF")

            uploaded_file = st.file_uploader(
                "Upload PDF",
                type=["pdf"],
                label_visibility="collapsed"
            )

    with right:

        with st.container(border=True):

            st.markdown(
                '<div class="section-heading">💼 Target Job Description</div>',
                unsafe_allow_html=True
            )

            st.caption("Paste the job description below")

            job_description = st.text_area(
                "Job Description",
                placeholder="Paste the job description here...",
                height=130,
                label_visibility="collapsed"
            )

    st.write("")

    # Analyze button

    analyze_button = st.button(
        "✨ Analyze My Resume",
        use_container_width=True
    )

    if analyze_button:

        if uploaded_file is None:
            st.warning("Please upload your resume PDF first.")

        elif not job_description.strip():
            st.warning("Please enter a job description.")

        else:

            try:

                with st.spinner("Analyzing your resume..."):

                    resume_text = extract_resume_text(uploaded_file)

                    if not resume_text.strip():
                        st.error(
                            "No readable text found in this PDF. "
                            "Please upload a text-based PDF."
                        )
                        st.stop()

                    skill_score, similarity, matched, missing = (
                        analyze_resume(
                            resume_text,
                            job_description
                        )
                    )

                    st.session_state.skill_score = skill_score
                    st.session_state.similarity = similarity
                    st.session_state.matched = matched
                    st.session_state.missing = missing
                    st.session_state.resume_name = uploaded_file.name
                    st.session_state.analysis_done = True

                st.success("Resume analysis completed successfully!")

            except Exception as e:

                st.error(f"Something went wrong: {e}")

    # --------------------------------------------------
    # ANALYSIS RESULTS
    # --------------------------------------------------

    if st.session_state.analysis_done:

        skill_score = st.session_state.skill_score
        similarity = st.session_state.similarity
        matched = st.session_state.matched
        missing = st.session_state.missing

        st.markdown("---")

        st.markdown(
            '<div class="section-heading">📊 Analysis Overview</div>',
            unsafe_allow_html=True
        )

        # Metrics

        metric1, metric2 = st.columns(2)

        with metric1:
            st.metric(
                "Skill Match Score",
                f"{skill_score}%"
            )

            st.progress(
                min(max(float(skill_score) / 100, 0.0), 1.0)
            )

        with metric2:
            st.metric(
                "Text Similarity",
                f"{similarity}%"
            )

            st.progress(
                min(max(float(similarity) / 100, 0.0), 1.0)
            )

        st.write("")

        # Matched and missing skills

        matched_col, missing_col = st.columns(2)

        with matched_col:

            with st.container(border=True):

                st.markdown(
                    "### ✅ Matched Skills"
                )

                if matched:

                    for skill in sorted(matched):
                        st.markdown(
                            f'<span class="skill-tag">{skill}</span>',
                            unsafe_allow_html=True
                        )

                else:
                    st.info("No matching skills found.")

        with missing_col:

            with st.container(border=True):

                st.markdown(
                    "### ❌ Missing Skills"
                )

                if missing:

                    for skill in sorted(missing):
                        st.markdown(
                            f'<span class="skill-tag">{skill}</span>',
                            unsafe_allow_html=True
                        )

                else:
                    st.success("No missing skills detected!")

        st.write("")

        # AI Analysis Summary

        with st.container(border=True):

            st.markdown(
                '<div class="section-heading">💡 AI Analysis Summary</div>',
                unsafe_allow_html=True
            )

            if skill_score >= 75:
                status = "Strong Match!"
                summary = (
                    "Your resume matches most of the required "
                    "skills for this job."
                )

            elif skill_score >= 45:
                status = "Moderate Match"
                summary = (
                    "Your resume has a reasonable match, "
                    "but some important skills need improvement."
                )

            else:
                status = "Needs Improvement"
                summary = (
                    "Your resume currently has a low skill match. "
                    "Consider improving it before applying."
                )

            st.markdown(
                f"""
                <div class="success-box">
                    <div class="success-title">
                        🏆 {status}
                    </div>
                    <p>{summary}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown("### 🎯 Improvement Suggestions")

            suggestions = []

            if missing:

                suggestions.append(
                    "Consider learning and adding these skills: "
                    + ", ".join(sorted(missing))
                )

            if similarity < 40:
                suggestions.append(
                    "Rewrite your resume summary to better match "
                    "the target job description."
                )

            elif similarity < 70:
                suggestions.append(
                    "Improve your resume wording using relevant "
                    "job-related keywords."
                )

            if skill_score < 75:
                suggestions.append(
                    "Highlight relevant projects and practical "
                    "experience that demonstrate your skills."
                )

            suggestions.append(
                "Keep your resume clear, concise, and professionally formatted."
            )

            for suggestion in suggestions:
                st.markdown(f"✓ {suggestion}")

        # --------------------------------------------------
        # DOWNLOAD REPORT
        # --------------------------------------------------

        st.write("")

        with st.container(border=True):

            st.markdown("### 📥 Download Your Report")

            st.caption(
                "Get a detailed copy of your resume analysis."
            )

            report = generate_report(resume_name=st.session_state.resume_name,
    skill_score=skill_score,
    similarity=similarity,
    matched=matched,
    missing=missing,
    status=status,
    summary=summary,
    suggestions=suggestions
)

            st.download_button(
                label="⬇️ Download Analysis Report",
                data=report,
                file_name="Resume_Analysis_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

# --------------------------------------------------
# ABOUT PROJECT PAGE
# --------------------------------------------------

elif page == "About Project":

    st.markdown(
        """
        <h1 class="main-title">
            About <span>Project</span>
        </h1>
        <p class="subtitle">
            Learn more about your AI-powered resume assistant.
        </p>
        """,
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown("## 🤖 AI Resume Analyzer")

        st.write(
            """
            AI Resume Analyzer is an intelligent application that
            evaluates a resume against a target job description.

            It helps job seekers understand their strengths,
            identify missing skills, and improve their resumes.
            """
        )

    st.write("")

    with st.container(border=True):

        st.markdown("### ⚙️ Technologies Used")

        technologies = [
            "Python",
            "Streamlit",
            "Natural Language Processing (spaCy)",
            "Scikit-learn",
            "TF-IDF Vectorization",
            "Cosine Similarity",
            "PyMuPDF"
        ]

        for technology in technologies:
            st.markdown(f"✓ {technology}")

    st.write("")

    with st.container(border=True):

        st.markdown("### ✨ Key Features")

        features = [
            "PDF Resume Text Extraction",
            "Job Description Matching",
            "Skill Identification",
            "Missing Skill Detection",
            "Text Similarity Analysis",
            "AI-Based Improvement Suggestions",
            "Downloadable Analysis Report"
        ]

        for feature in features:
            st.markdown(f"✓ {feature}")

    st.write("")

    st.info(
        "This project demonstrates how AI and NLP can help "
        "make the job application process smarter and easier."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        AI Resume Analyzer | Built with Python & Streamlit
        <br>
        Brown & Black Luxury Edition 🤎
    </div>
    """,
    unsafe_allow_html=True
)
