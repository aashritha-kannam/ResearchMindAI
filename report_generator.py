
from datetime import datetime


def generate_report(topic, papers, gaps):

    report = []

    report.append("# ResearchMind AI")
    report.append("## Scientific Research Report")

    report.append(f"\n**Research Topic:** {topic}")

    report.append(
        f"\n**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )

    report.append(
        f"\n**Total Papers Analysed:** {len(papers)}"
    )

    report.append("\n---\n")
    report.append("# Literature Review")

    for index, paper in enumerate(papers, start=1):

        report.append(f"\n## {index}. {paper['title']}")

        report.append(
            f"\n**Authors:** {paper['authors']}"
        )

        report.append(
            f"\n**Published:** {paper['published']}"
        )

        report.append(
            f"\n**Summary:** {paper['summary']}"
        )

        report.append(
            f"\n**Original Paper:** {paper['link']}"
        )

    report.append("\n---\n")
    report.append("# Potential Research Directions")

    for index, gap in enumerate(gaps, start=1):

        report.append(f"\n{index}. {gap}")

    report.append(
        "\n---\nGenerated using ResearchMind AI."
    )

    return "\n".join(report)
