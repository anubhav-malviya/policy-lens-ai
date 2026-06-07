import streamlit as st

from services.pdf_service import extract_text
from core.orchestrator import run_pipeline

st.set_page_config(
    page_title="PolicyLens AI",
    layout="wide"
)

st.title(
    "PolicyLens AI"
)

legacy_pdf = st.file_uploader(
    "Legacy Policy",
    type=["pdf"]
)

modern_pdf = st.file_uploader(
    "Modern Policy",
    type=["pdf"]
)

if st.button("Compare Policies"):

    state = {

        "legacy_text":
            extract_text(legacy_pdf),

        "modern_text":
            extract_text(modern_pdf)
    }

    result = run_pipeline(state)

    # tab1, tab2, tab3 = st.tabs(
    #     [
    #         "Summary",
    #         "Semantic",
    #         "Impact"
    #     ]
    # )
    tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive Summary",
    "🔍 Change Analysis",
    "⚠️ Risk Dashboard",
    "📄 Detailed Comparison"
])

    with tab1:
       col1, col2, col3, col4 = st.columns(4)

       col1.metric(
        "Sections Compared",
        len(result["semantic_results"])
       )

       col2.metric(
        "Changes Found",
        1
       )

       col3.metric(
        "High Risk",
        1
       )

       col4.metric(
        "Compliance Score",
        "85/100"
       )

    with tab2:

        for item in result[
            "semantic_results"
        ]:

            st.metric(
                "Similarity",
                round(
                    item["similarity"],
                    2
                )
            )

    with tab3:

        for impact in result[
            "impact_results"
        ]:

            st.markdown(impact)