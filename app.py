from analyzer import analyze_jd
from scraper import scrape_job_url

import json

import streamlit as st

from analyzer import analyze_jd
from scraper import scrape_job_url


st.set_page_config(
    page_title="JobPilot",
    page_icon="💼",
    layout="wide"
)



st.title("💼 JD Parsing ")

st.subheader(
    "AI Job Description Analyzer"
)

st.write(
    "Convert a Job Description from text or URL "
    "into structured JSON."
)

input_type = st.radio(
    "Choose input type:",
    [
        "Job Description Text",
        "Job URL"
    ],
    horizontal=True
)

if input_type == "Job Description Text":

    jd_text = st.text_area(
        "Paste Job Description",
        height=300,
        placeholder=(
            "Paste the complete Job Description here..."
        )
    )

else:

    url = st.text_input(
        "Enter Job Description URL",
        placeholder="https://example.com/job/..."
    )
    
if st.button(
    "🔍 Analyze Job Description",
    type="primary"
):

    try:

        if input_type == "Job Description Text":

            if not jd_text.strip():

                st.warning(
                    "Please paste a Job Description."
                )

                st.stop()

            text = jd_text

        else:

            if not url.strip():

                st.warning(
                    "Please enter a Job URL."
                )

                st.stop()

            with st.spinner(
                "Fetching Job Description..."
            ):

                text = scrape_job_url(url)

        with st.spinner(
            "Analyzing Job Description with AI..."
        ):

            result = analyze_jd(text)

        result_json = result.model_dump()

        st.success(
            "Job Description analyzed successfully!"
        )

        st.subheader(
            "📋 Extracted Information"
        )


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Job Title",
                result.job_title or "Not found"
            )


        with col2:

            st.metric(
                "Company",
                result.company or "Not found"
            )


        with col3:

            experience = (
                str(result.experience.minimum_years)
                if result.experience.minimum_years
                else "Not specified"
            )

            st.metric(
                "Experience",
                experience
            )
        st.subheader(
            "🧠 Structured JSON"
        )

        st.json(result_json)

        st.subheader(
            "📦 Raw JSON"
        )

        st.code(
            json.dumps(
                result_json,
                indent=2,
                ensure_ascii=False
            ),
            language="json"
        )


    except Exception as e:

        st.error(
            f"Something went wrong: {e}"
        )