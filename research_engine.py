
import requests
import xml.etree.ElementTree as ET
from urllib.parse import quote


def search_papers(topic, max_results=10):

    base_url = "https://export.arxiv.org/api/query"

    params = {
        "search_query": f"all:{topic}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending"
    }

    try:
        response = requests.get(
            base_url,
            params=params,
            timeout=30,
            headers={"User-Agent": "ResearchMindAI/1.0"}
        )

        response.raise_for_status()

        root = ET.fromstring(response.content)

        namespace = {
            "atom": "http://www.w3.org/2005/Atom"
        }

        papers = []

        for entry in root.findall("atom:entry", namespace):

            title = entry.findtext(
                "atom:title", default="No title",
                namespaces=namespace
            ).strip().replace("\n", " ")

            summary = entry.findtext(
                "atom:summary", default="No abstract",
                namespaces=namespace
            ).strip()

            authors = [
                author.findtext(
                    "atom:name", default="Unknown",
                    namespaces=namespace
                )
                for author in entry.findall(
                    "atom:author", namespace
                )
            ]

            published = entry.findtext(
                "atom:published", default="Unknown",
                namespaces=namespace
            )

            paper_id = entry.findtext(
                "atom:id", default="",
                namespaces=namespace
            )

            papers.append({
                "title": title,
                "authors": ", ".join(authors),
                "published": published[:10],
                "abstract": summary,
                "link": paper_id
            })

        return papers

    except requests.RequestException as error:
        raise RuntimeError(
            f"Unable to connect to arXiv: {error}"
        ) from error

    except ET.ParseError as error:
        raise RuntimeError(
            "Could not read the research-paper response."
        ) from error
