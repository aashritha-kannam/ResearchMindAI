
import re


from sklearn.feature_extraction.text import TfidfVectorizer


def split_sentences(text):

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text.strip()
    )

    return [
        sentence.strip()
        for sentence in sentences
        if len(sentence.strip()) > 15
    ]


def summarize_text(text, sentence_count=3):

    sentences = split_sentences(text)

    if not sentences:
        return "No abstract available."

    if len(sentences) <= sentence_count:
        return " ".join(sentences)

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        matrix = vectorizer.fit_transform(sentences)

        scores = matrix.sum(axis=1).A1

        ranked = sorted(
            range(len(sentences)),
            key=lambda i: scores[i],
            reverse=True
        )

        selected = sorted(
            ranked[:sentence_count]
        )

        return " ".join(
            sentences[i] for i in selected
        )

    except ValueError:
        return " ".join(sentences[:sentence_count])


def analyse_papers(papers):

    results = []

    for paper in papers:

        summary = summarize_text(
            paper["abstract"],
            sentence_count=3
        )

        results.append({
            **paper,
            "summary": summary
        })

    return results


def identify_research_gaps(papers):

    gaps = []

    if not papers:
        return ["No papers available for analysis."]

    gaps.append(
        "Compare the datasets and evaluation methods "
        "used across the retrieved papers."
    )

    gaps.append(
        "Investigate whether the reported methods "
        "generalise to different real-world conditions."
    )

    gaps.append(
        "Explore limitations and future-work directions "
        "explicitly mentioned by the authors."
    )

    gaps.append(
        "Investigate opportunities to combine approaches "
        "from different research papers."
    )

    return gaps
