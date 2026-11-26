
import streamlit as st
import plotly.express as px

from src.resume_parser import extract_resume_text
from src.skill_extractor import extract_skills
from src.matching_engine import compare_skills
from src.recommendation_engine import generate_recommendations
from src.text_similarity import calculate_text_similarity
from src.semantic_similarity import calculate_semantic_similarity


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Job & Skill Gap Analyzer",
    page_icon="🎯",
    layout="wide"
)


# --------------------------------------------------
# APPLICATION TITLE
# --------------------------------------------------

st.title("🎯 AI-powered Job & Skill Gap Analyzer")

st.write(
    "Analyze your resume, compare it with job requirements "
    "and receive personalized learning recommendations."
)

st.divider()


# --------------------------------------------------
# 1. RESUME UPLOAD
# --------------------------------------------------

st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)

resume_text = ""
resume_skills = []

if uploaded_file is not None:

    try:
        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():
            st.error(
                "No readable text found in the uploaded PDF. "
                "Please upload a text-based resume."
            )
            st.stop()

        st.success("Resume processed successfully!")

        with st.expander("View Extracted Resume Text"):
            st.text(resume_text)

        resume_skills = extract_skills(resume_text)

        st.subheader("Your Detected Skills")

        if resume_skills:

            st.write(", ".join(resume_skills))

            st.caption(
                f"Total detected skills: {len(resume_skills)}"
            )

        else:

            st.warning(
                "No recognized technical skills were found in your resume."
            )

    except Exception as e:

        st.error(f"Error processing resume: {e}")
        st.stop()


# --------------------------------------------------
# 2. JOB DESCRIPTION
# --------------------------------------------------

st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here:",
    height=200,
    placeholder="Paste the complete job description..."
)


# --------------------------------------------------
# 3. ANALYZE SKILL GAP
# --------------------------------------------------

if st.button("Analyze Skill Gap", type="primary"):

    # VALIDATION 1: RESUME UPLOAD

    if uploaded_file is None:

        st.warning("Please upload your resume first.")

    # VALIDATION 2: JOB DESCRIPTION

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    # VALIDATION 3: RESUME SKILLS

    elif not resume_skills:

        st.warning(
            "No recognized technical skills were found in your resume. "
            "Please upload a resume containing technical skills."
        )

    else:

        try:

            with st.spinner(
                "Analyzing your resume and job description..."
            ):

                # ------------------------------------------
                # 4. EXTRACT JOB SKILLS
                # ------------------------------------------

                job_skills = extract_skills(job_description)

                if not job_skills:

                    st.warning(
                        "No recognized skills were found in the "
                        "job description. Try including more "
                        "technical skills."
                    )

                    st.stop()

                # ------------------------------------------
                # 5. COMPARE SKILLS
                # ------------------------------------------

                results = compare_skills(
                    resume_skills,
                    job_skills
                )

                matching_skills = results["matching_skills"]

                missing_skills = results["missing_skills"]

                extra_skills = results["extra_skills"]

                # ------------------------------------------
                # 6. TF-IDF SIMILARITY
                # ------------------------------------------

                tfidf_score = calculate_text_similarity(
                    resume_text,
                    job_description
                )

                # ------------------------------------------
                # 7. SENTENCE-BERT SIMILARITY
                # ------------------------------------------

                semantic_score = calculate_semantic_similarity(
                    resume_text,
                    job_description
                )

                # ------------------------------------------
                # 8. RECOMMENDATIONS
                # ------------------------------------------

                recommendations = generate_recommendations(
                    missing_skills
                )

            st.success("Analysis completed successfully!")

            st.divider()

            # --------------------------------------------------
            # 9. ANALYSIS OVERVIEW
            # --------------------------------------------------

            st.header("3. Analysis Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Skill Match Score",
                f'{results["match_score"]}%'
            )

            col2.metric(
                "TF-IDF Similarity",
                f"{tfidf_score}%"
            )

            col3.metric(
                "Sentence-BERT Similarity",
                f"{semantic_score:.4f}"
            )

            st.caption(
                "Skill Match Score measures required-skill coverage. "
                "TF-IDF measures word-based document similarity. "
                "Sentence-BERT measures embedding-based semantic similarity. "
                "These scores do not represent hiring probabilities."
            )

            st.divider()

            # --------------------------------------------------
            # 10. SKILL GAP OVERVIEW
            # --------------------------------------------------

            st.header("4. Skill Gap Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Matching Skills",
                len(matching_skills)
            )

            col2.metric(
                "Missing Skills",
                len(missing_skills)
            )

            col3.metric(
                "Additional Skills",
                len(extra_skills)
            )

            # ------------------------------------------
            # DOUGHNUT CHART
            # ------------------------------------------

            st.subheader("Required Skills Coverage")

            chart_data = {
                "Skill Type": [
                    "Matching Skills",
                    "Missing Skills"
                ],

                "Count": [
                    len(matching_skills),
                    len(missing_skills)
                ]
            }

            fig = px.pie(
                chart_data,
                names="Skill Type",
                values="Count",
                hole=0.55,
                title="Matching vs Missing Skills"
            )

            fig.update_traces(
                textposition="inside",
                textinfo="label+value"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # ------------------------------------------
            # BAR CHART
            # ------------------------------------------

            st.subheader("Resume Skill Comparison")

            bar_data = {
                "Skill Category": [
                    "Matching Skills",
                    "Missing Skills",
                    "Additional Skills"
                ],

                "Number of Skills": [
                    len(matching_skills),
                    len(missing_skills),
                    len(extra_skills)
                ]
            }

            bar_fig = px.bar(
                bar_data,
                x="Skill Category",
                y="Number of Skills",
                text="Number of Skills",
                title="Skill Category Comparison"
            )

            bar_fig.update_layout(
                xaxis_title="Skill Category",
                yaxis_title="Number of Skills"
            )

            st.plotly_chart(
                bar_fig,
                use_container_width=True
            )

            st.divider()

            # --------------------------------------------------
            # 11. DETAILED SKILL ANALYSIS
            # --------------------------------------------------

            st.header("5. Detailed Skill Analysis")

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("✅ Matching Skills")

                if matching_skills:

                    for skill in matching_skills:
                        st.write(f"• {skill}")

                else:

                    st.info("No matching skills found.")

                st.subheader("❌ Missing Skills")

                if missing_skills:

                    for skill in missing_skills:
                        st.write(f"• {skill}")

                else:

                    st.success("No missing skills!")

            with col2:

                st.subheader("➕ Additional Skills")

                if extra_skills:

                    for skill in extra_skills:
                        st.write(f"• {skill}")

                else:

                    st.info("No additional skills found.")

            st.divider()

            # --------------------------------------------------
            # 12. LEARNING RECOMMENDATIONS
            # --------------------------------------------------

            st.header("6. Personalized Learning Recommendations")

            if recommendations:

                for skill, details in recommendations.items():

                    with st.expander(
                        f"📚 {skill.title()}"
                    ):

                        st.write(
                            f'**Priority:** {details["priority"]}'
                        )

                        st.write("**Topics to learn:**")

                        for topic in details["topics"]:

                            st.write(f"• {topic}")

                        st.write(
                            f'**Suggested project:** '
                            f'{details["project"]}'
                        )

                        st.markdown(
                            f'**Learning resource:** '
                            f'[{details["resource"]}]'
                            f'({details["link"]})'
                        )

            else:

                st.success(
                    "You have all the recognized skills "
                    "required in this job description!"
                )

            st.divider()

            # --------------------------------------------------
            # 13. ANALYSIS SUMMARY
            # --------------------------------------------------

            st.header("7. Analysis Summary")

            st.write(
                f"Your resume contains **{len(resume_skills)}** "
                f"recognized skills."
            )

            st.write(
                f"The job description contains **{len(job_skills)}** "
                f"recognized required skills."
            )

            st.write(
                f"You match **{len(matching_skills)}** required skills "
                f"and are missing **{len(missing_skills)}** skills."
            )

            st.info(
                "Focus on improving your missing skills, completing "
                "practical projects and updating your resume "
                "as you gain experience."
            )

        except Exception as e:

            st.error(
                f"An error occurred during analysis: {e}"
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Built using Python | Streamlit | NLP | Scikit-learn | "
    "Sentence-BERT | Plotly"
)
