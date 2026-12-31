
from core.research_engine import search_papers


class ResearchAgent:

    def run(self, topic, limit=10):

        print("[Research Agent] Searching papers...")

        papers = search_papers(topic, limit)

        print(f"[Research Agent] Found {len(papers)} papers.")

        return papers
