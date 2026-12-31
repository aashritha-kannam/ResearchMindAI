# 🔬 ResearchMind AI – Autonomous Scientific Researcher

An AI-powered research assistance platform designed to simplify scientific literature exploration, paper analysis, summarization, and research discovery.

## 📌 Project Overview

ResearchMind AI helps students, researchers, and technology enthusiasts explore scientific research papers from arXiv.

The platform retrieves relevant research papers based on a user-provided topic, extracts important information, generates concise summaries, and presents research insights through an interactive dashboard.

The project is designed to make scientific literature exploration easier, faster, and more organized.

## 🎯 Objectives

- Simplify scientific research paper discovery.
- Retrieve relevant research papers using keywords.
- Summarize lengthy research abstracts.
- Identify important research keywords.
- Present research information through an interactive dashboard.
- Generate downloadable research reports.
- Support students in exploring new research areas.

## ✨ Features

- **Research Paper Search:** Search scientific papers using a topic or keyword.
- **Paper Analysis:** View paper titles, authors, publication dates, and abstracts.
- **Automatic Summarization:** Generate concise extractive summaries.
- **Research Insights:** Display potential research directions.
- **Interactive Dashboard:** View research information in an organized format.
- **Data Export:** Download research results and reports.
- **arXiv Integration:** Retrieve scientific research papers through the arXiv API.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| arXiv API | Scientific paper retrieval |
| Requests | API communication |
| Pandas | Data handling |
| Scikit-learn | Text processing and TF-IDF |
| Matplotlib | Data visualization |
| WordCloud | Word cloud visualization |

## 📂 Project Structure

```text
Researchmind-AI/
│
├── app.py
├── research_engine.py
├── summarizer.py
├── report_generator.py
├── requirements.txt
│
├── reports/
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Researchmind-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Launch the ResearchMind AI application.
2. Enter a scientific research topic.
3. Select the number of papers to retrieve.
4. Start the research analysis.
5. Explore the retrieved papers and their abstracts.
6. Review the generated summaries and research directions.
7. Download the research report.

## 🔍 Example

**Research Topic:** Artificial Intelligence in Healthcare

The application retrieves related scientific papers and displays:

- Research paper titles
- Authors and publication dates
- Abstracts
- Extractive summaries
- Potential research directions
- Downloadable research information

## 🔮 Future Enhancements

- Multi-agent research workflow.
- Semantic search using sentence-transformer models.
- Research paper comparison.
- Evidence-based research gap identification.
- Interactive research knowledge graph.
- SQLite database for research history.
- Advanced AI-powered literature analysis.
- Improved relevance ranking and source verification.

## ⚠️ Limitations

- Summaries are extractive and may not capture every important detail.
- Research directions are suggestions, not verified scientific discoveries.
- Search results depend on the availability and relevance of arXiv records.
- Abstract-based analysis does not replace reading and verifying full research papers.

## 🎓 Project Information

**Project Name:** ResearchMind AI

**Project Category:** Artificial Intelligence / Research Automation

**Domain:** AI and Machine Learning

**Developed Using:** Python

**Application Type:** Interactive Web Application

## 👩‍💻 Developer

**Developed by:** Kannam Aashritha

B.Tech – Computer Science and Engineering (AI & ML)

Jawaharlal Nehru Technological University of Engineering, Manthani

## ⭐ Support

If you find this project interesting, consider giving the repository a star on GitHub!

---

*ResearchMind AI – Making Scientific Research Exploration Smarter and Simpler.*