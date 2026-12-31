
import streamlit as st
import pandas as pd

from research_engine import search_papers
from summarizer import (
    analyse_papers,
    identify_research_gaps
)
from report_generator import generate_report


# PAGE CONFIGURATION

st.set_page_config(
    page_title="ResearchMind AI",
    page_icon="🔬",
    layout="wide"
)


# SESSION STATE

if "papers" not in st.session_state:
    st.session_state.papers = []

if "gaps" not in st.session_state:
    st.session_state.gaps = []

if "topic" not in st.session_state:
    st.session_state.topic = ""


# CUSTOM CSS

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

h1 {
    color: #183153;
}

h2, h3 {
    color: #24527a;
}

.stButton>button {
    background-color: #2457a7;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

</style>
""", unsafe_allow_html=True)


# HEADER

st.title("🔬 ResearchMind AI")

st.subheader(
    "Autonomous Scientific Researcher"
)

st.write(
    "Discover scientific papers, analyse abstracts, "
    "summarise research and explore potential research directions."
)

st.divider()


# SIDEBAR

st.sidebar.title("Research Control Panel")

st.sidebar.info(
    "Enter a topic and start your scientific research."
)

max_results = st.sidebar.slider(
    "Number of papers",
    min_value=5,
    max_value=30,
    value=10
)


# SEARCH SECTION

st.header("📚 Scientific Paper Search")

topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Artificial Intelligence in Healthcare"
)

search_button = st.button(
    "🚀 Start Research",
    use_container_width=True
)


# RESEARCH EXECUTION

if search_button:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        try:

            with st.spinner(
                "Searching and analysing scientific papers..."
            ):

                raw_papers = search_papers(
                    topic.strip(),
                    max_results
                )

                analysed = analyse_papers(raw_papers)

                gaps = identify_research_gaps(analysed)

                st.session_state.papers = analysed
                st.session_state.gaps = gaps
                st.session_state.topic = topic.strip()

            if not analysed:

                st.warning(
                    "No papers found. Try another research topic."
                )

            else:

                st.success(
                    f"Successfully analysed {len(analysed)} papers!"
                )

        except Exception as error:

            st.error(f"Research error: {error}")


# DISPLAY RESULTS

papers = st.session_state.papers

if papers:

    st.divider()

    st.header("📊 Research Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Papers",
        len(papers)
    )

    col2.metric(
        "Unique Authors",
        len(set(
            name.strip()
            for paper in papers
            for name in paper["authors"].split(",")
            if name.strip()
        ))
    )

    col3.metric(
        "Research Directions",
        len(st.session_state.gaps)
    )

    st.divider()

    # PAPER LIST

    st.header("📄 Research Paper Analysis")

    for index, paper in enumerate(papers, start=1):

        with st.expander(
            f"{index}. {paper['title']}"
        ):

            st.write("**Authors:**", paper["authors"])

            st.write(
                "**Publication Date:**",
                paper["published"]
            )

            st.write("**Abstract:**")

            st.write(paper["abstract"])

            st.success("AI-generated extractive summary")

            st.write(paper["summary"])

            st.markdown(
                f"[Read Original Paper]({paper['link']})"
            )

    # RESEARCH GAP SECTION

    st.divider()

    st.header("🧠 Potential Research Directions")

    st.caption(
        "Preliminary suggestions based on general research "
        "analysis; validate them against the original papers."
    )

    for index, gap in enumerate(
        st.session_state.gaps,
        start=1
    ):

        st.info(f"{index}. {gap}")

    # DATAFRAME

    st.divider()

    st.header("📈 Research Data")

    df = pd.DataFrame([
        {
            "Title": paper["title"],
            "Authors": paper["authors"],
            "Published": paper["published"],
            "Summary": paper["summary"],
            "Link": paper["link"]
        }
        for paper in papers
    ])

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD REPORT

    st.divider()

    st.header("📥 Download Research Report")

    report = generate_report(
        st.session_state.topic,
        papers,
        st.session_state.gaps
    )

    st.download_button(
        label="Download Research Report",
        data=report,
        file_name="ResearchMind_AI_Report.md",
        mime="text/markdown",
        use_container_width=True
    )

    st.download_button(
        label="Download Research Dataset CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="ResearchMind_AI_Data.csv",
        mime="text/csv",
        use_container_width=True
    )

else:

    st.info(
        "Your research results will appear here after searching."
    )


# FOOTER

st.divider()

st.caption(
    "ResearchMind AI | AI-powered Scientific Research Assistant"
)

st.caption(
    "Always verify research claims using the original publications."
)
